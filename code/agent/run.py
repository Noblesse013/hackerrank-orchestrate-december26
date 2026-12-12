"""Agent orchestration: batched phases over many requests, one trace per case.

  1. retrieve   – evidence pack at the cutoff (brief, scopes, deliveries, reports,
                  limits, comparisons, segments, creatives)               [tools]
  2. interpret  – rule reading + batched model reading of the request and limit notes
  3. inspect    – creative requirement checks on the played window (batched vision)
  4. plan       – constraint solver
  5. analyze    – metrics, arm readouts, segment engagement, test feasibility
  6. write      – batched model drafting of rationale / creative ideas / test designs,
                  validated against the evidence, templates as fallback
  7. assemble   – output row + trace (code/traces/<case_id>.json)
"""
from __future__ import annotations

import json
import time
from pathlib import Path

from . import analysis, creative, data, evidence, interpret, llm, planner, writer

CODE = Path(__file__).resolve().parents[1]
TRACES = CODE / "traces"
COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
           "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]


def _limit_items(pack):
    return [{"limit_id": l["limit_id"], "ad_id": l["ad_id"], "scope_id": l["scope_id"],
             "effective_on": l["effective_on"], "max_spend_usd": l["max_spend_usd"],
             "remaining_capacity": l["remaining_capacity"], "reason": l["reason"]}
            for sc in pack["scopes"] for l in sc["ad_limits_all"]]


def retrieve(req: dict) -> dict:
    t0 = time.time()
    pack = evidence.build_pack(req)
    rows = evidence.pair_metrics(pack)
    steps = [{"step": "retrieve", "tool": "build_pack",
              "brief": (pack["brief"] or {}).get("path"),
              "scopes": [sc["scope"]["scope_id"] for sc in pack["scopes"]],
              "eligible_scopes": [sc["scope"]["scope_id"] for sc in pack["scopes"] if sc["scope"]["eligible"]],
              "deliveries": sum(len(sc["deliveries"]) for sc in pack["scopes"]),
              "visible_limits": [l["limit_id"] for l in _limit_items(pack)],
              "hidden_after_cutoff": pack["hidden_ad_limits"],
              "comparisons": list(pack["comparisons"]), "ms": int(1000 * (time.time() - t0))}]
    future = [f for sc in pack["scopes"] for de in sc["deliveries"] for f in de["future_reports"]]
    return {"request": req, "pack": pack, "rows": rows, "steps": steps, "future_reports": future,
            "rule_constraints": interpret.rule_read_question(req["question"], req["as_of"])}


def _slot_test(c, req):
    """Price a test from signed slot quotes in the ad-limit notes when the request itself gives no price."""
    from . import test_slots
    if not (test_slots.re.search(r"\btest|experiment|trial|A/B|have a result", req["question"], test_slots.re.I)
            or writer.wants_test(req["question"])):
        return None
    year = int(req["as_of"][:4])
    notes = []
    for sc in c["pack"]["scopes"]:
        notes += sc.get("ad_limits_all") or []
    notes = sorted({n["limit_id"]: n for n in notes}.values(), key=lambda n: (n.get("effective_on") or "", n["limit_id"]))
    slots = test_slots.evaluate(test_slots.read_slots(notes, year), c["plan"]["unallocated_budget_usd"],
                                test_slots.deadline_from(req["question"], year, c["constraints"]))
    if not slots:
        return None
    feas = [s for s in slots if s["feasible"]]
    pick = max(feas, key=lambda s: s.get("needed_per_arm") or 0) if feas else slots[-1]
    out = {"estimated_cost_usd": round(pick["estimated_cost_usd"], 2),
           "available_for_test_usd": round(c["plan"]["unallocated_budget_usd"], 2),
           "fits_budget": pick["fits_budget"], "slot": pick["slot"], "slot_source_id": pick["source_id"],
           "feasible": pick["feasible"]}
    for k in ("fits_inventory", "fits_deadline", "expected_result_date", "start_date", "needed_per_arm",
              "available_per_arm", "per_arm_per_day", "delivery_days", "review_days"):
        if k in pick:
            out[k] = pick[k]
    if not out["fits_budget"]:
        out["shortfall_usd"] = round(pick["estimated_cost_usd"] - c["plan"]["unallocated_budget_usd"], 2)
    if len(slots) > 1:
        out["slots_considered"] = [{k: s.get(k) for k in ("slot", "estimated_cost_usd", "feasible", "fits_inventory",
                                                           "fits_deadline", "expected_result_date")} for s in slots]
    return out


def run_batch(reqs: list[dict], run_id: str, use_model: bool = True, use_writer: bool = True) -> list[dict]:
    cases = [retrieve(r) for r in reqs]
    # ---- 2. interpret (one model call for the batch)
    items = [{"case_id": c["request"]["case_id"], "as_of": c["request"]["as_of"],
              "question": c["request"]["question"], "ad_ids": sorted(c["pack"]["ads"]),
              "limits": _limit_items(c["pack"])} for c in cases]
    model_read = interpret.llm_read_batch(items, run_id=run_id) if use_model else {}
    for c in cases:
        cid = c["request"]["case_id"]
        cons, notes = interpret.merge(c["request"]["question"], c["request"]["as_of"], c["rule_constraints"],
                                      model_read.get(cid), set(c["pack"]["ads"]), _limit_items(c["pack"]))
        c["constraints"] = cons
        c["steps"].append({"step": "interpret", "source": cons.get("_source"),
                           "model": (model_read.get(cid) or {}).get("_model"),
                           "constraints": {k: v for k, v in cons.items() if k != "limit_notes"},
                           "limit_kinds": {k: v.get("kind_model") or v.get("kind") for k, v in cons["limit_notes"].items()},
                           "notes": notes})
        for r in c["rows"]:
            r["governing_limit"] = planner.governing_limit(r, cons)
    # ---- 3. inspect creatives (one vision call for the batch)
    all_items = []
    for c in cases:
        recs, its = creative.prepare(c["pack"], c["rows"], c["constraints"])
        c["creative_checks"] = recs
        all_items += its
    if all_items:
        creative.judge(all_items, run_id=run_id)  # falls back to lexical matching without a model
    for c in cases:
        if c["creative_checks"]:
            c["steps"].append({"step": "inspect_creative", "checks": c["creative_checks"]})
    # ---- 4/5. plan + analyze
    for c in cases:
        req = c["request"]
        c["plan"] = planner.allocate(c["rows"], req, c["constraints"])
        c["metrics"] = analysis.decision_metrics(c["rows"], req, c["constraints"])
        c["readouts"] = analysis.comparison_readouts(c["pack"], c["rows"], req)
        c["segments"] = analysis.segment_insights(c["pack"])
        c["test"] = analysis.test_feasibility(c["constraints"], c["plan"]["unallocated_budget_usd"], req)
        if c["test"] is None:
            c["test"] = _slot_test(c, req)
        c["steps"].append({"step": "plan", "mode": c["plan"]["mode"], "ranked": c["plan"]["ranked"],
                           "allocations": c["plan"]["allocations"],
                           "unallocated_budget_usd": c["plan"]["unallocated_budget_usd"],
                           "candidate_status": c["plan"]["candidate_status"], "quotes": c["plan"]["quotes"]})
        c["steps"].append({"step": "analyze", "comparisons": [r["comparison_id"] for r in c["readouts"]],
                           "segment_deliveries": [s["delivery_id"] for s in c["segments"]], "test": c["test"]})
    # ---- 6. write (one model call for the batch)
    drafts = writer.llm_write_batch(cases, run_id=run_id) if (use_model and use_writer) else {}
    out = []
    for c in cases:
        out.append(assemble(c, drafts.get(c["request"]["case_id"])))
    return out


def assemble(c: dict, draft: dict | None) -> dict:
    req, plan = c["request"], c["plan"]
    val, notes = writer.validate(c, draft)
    rationale = val["rationale"] or writer.template_rationale(c)
    creative_recs = val["creative_recommendations"] or writer.template_creative(c)
    comps = val["comparisons"]
    have = {x["comparison_id"] for x in comps if x["status"] == "analyzed"}
    for t in writer.template_comparisons(c):
        if t["comparison_id"] not in have:
            comps.insert(0, t)
    # attach deterministic arm results to analyzed comparisons
    ro = {r["comparison_id"]: r for r in c["readouts"]}
    for x in comps:
        if x["status"] == "analyzed" and x["comparison_id"] in ro:
            x["arm_results"] = [{k: a[k] for k in ("arm_id", "ad_ids", "delivery_ids", "spend_usd", "qualifying_outcomes",
                                                   "cost_per_outcome", "secondary_value", "secondary_counts",
                                                   "secondary_status", "meets_limit")} for a in ro[x["comparison_id"]]["arms"]]
    proposed = [x for x in comps if x["status"] == "proposed"]
    if not proposed and (c["test"] or writer.wants_test(req["question"])):
        t = writer.template_proposed(c)
        if t:
            comps.append(t)
            proposed = [t]
    # conditional test rule from the request ("only if the current cohort has a settled count of zero")
    ct = c["constraints"].get("conditional_test")
    if ct:
        zero = any(r["ad_id"] == ct["ad_id"] and r["primary_status"] == "confirmed" and r["outcomes"] == 0
                   for r in c["rows"] if r["scope"]["eligible"])
        if not zero:
            comps = [x for x in comps if x["status"] != "proposed"]
            creative_recs = [x for x in creative_recs if x.get("ad_variant_id") != ct["ad_id"]]
            notes.append(f"conditional test for {ct['ad_id']} not triggered (settled count is not zero)")
        else:
            comps = [x for x in comps if x["status"] != "proposed" or ct["ad_id"] in " ".join(x.get("arms") or [])]
        if zero and not [x for x in comps if x["status"] == "proposed"]:
            t = {"status": "proposed", "comparison_id": None,
                                                "arms": [f"current {ct['ad_id']}", f"revised {ct['ad_id']}"],
                                                "varied": ["creative message"], "held_fixed": ["audience", "placement", "offer", "spend per arm"],
                                                "decision_rule": "Switch only if the revision produces settled qualifying outcomes at a lower cost and the secondary metric stays within the limit."}
            comps.append(t)
    if c["test"]:
        for x in comps:
            if x["status"] == "proposed":
                x.update(c["test"])
                break
    refs = analysis.evidence_refs(req, c["pack"], c["rows"], plan, c["readouts"], c["segments"])
    known = {r["source_id"] for r in refs}
    for cr in creative_recs:
        sid = cr.get("source_id")
        if sid and sid not in known:
            refs.append({"source_id": sid, "detail": f"Creative evidence for {cr.get('element')}: {cr.get('reference') or ''}".strip()})
            known.add(sid)
    for chk in c["creative_checks"]:
        if chk["ad_id"] not in known:
            refs.append({"source_id": chk["ad_id"], "detail": f"Creative check vs '{chk['requirement'][:90]}': "
                                                              f"{'met' if chk['satisfied'] else 'not met' if chk['satisfied'] is False else 'unverified'} "
                                                              f"({chk['method']}). {chk.get('evidence') or chk['reason']}"[:300]})
            known.add(chk["ad_id"])
    metrics = c["metrics"] + analysis.projected_metrics(plan, req)
    row = {"case_id": req["case_id"], "allocations": plan["allocations"],
           "unallocated_budget_usd": plan["unallocated_budget_usd"], "decision_metrics": metrics,
           "creative_recommendations": creative_recs, "comparisons": comps, "evidence_refs": refs,
           "rationale": rationale}
    c["steps"].append({"step": "write", "draft_model": (draft or {}).get("_model"),
                       "used_model_rationale": bool(val["rationale"]),
                       "used_model_creative": bool(val["creative_recommendations"]),
                       "validation_notes": notes})
    trace = {"case_id": req["case_id"], "request": {k: v for k, v in req.items()}, "steps": c["steps"],
             "output": row}
    TRACES.mkdir(parents=True, exist_ok=True)
    (TRACES / f"{req['case_id']}.json").write_text(json.dumps(trace, ensure_ascii=False, indent=1, default=str),
                                                   encoding="utf-8")
    return row


def to_csv_row(row: dict) -> dict:
    j = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    return {"case_id": row["case_id"], "allocations_json": j(row["allocations"]),
            "unallocated_budget_usd": row["unallocated_budget_usd"],
            "decision_metrics_json": j(row["decision_metrics"]),
            "creative_recommendations_json": j(row["creative_recommendations"]),
            "comparisons_json": j(row["comparisons"]), "evidence_refs_json": j(row["evidence_refs"]),
            "rationale": row["rationale"].replace("\r", " ").replace("\n", " ")}
