"""Narrative fields: rationale, creative recommendations, comparison findings/designs.

The model drafts these from the *computed* facts (allocation, metrics, arm readouts,
segment engagement, creative descriptions, test feasibility). Validation keeps the
draft honest: ids must exist in the evidence, the comparison_ids of analyzed tests
come from the dataset, cost/feasibility fields are always the deterministic ones, and
anything that fails validation is replaced by a template built from the same facts.
"""
from __future__ import annotations

import json
import re

from . import llm, media

WRITE_PROMPT = """You are the analyst at a marketing agency writing the budget plan for each request.
The allocation and every number are already computed (see "facts"); do not change them and do not
invent numbers. Your job is to explain the decision and design creative work.

For each case return:
- "rationale": 2-4 plain sentences for the client: which ads/markets get money and why (primary
  metric), how the secondary limit was checked, what was left unallocated and why, and directly
  answer each explicit question in the request (e.g. cushion to the limit, per-$100 figures,
  what a pending report could change). Use the numbers from facts.
- "creative_recommendations": [] or items {"ad_variant_id": "ad_.." or null, "element": "...",
  "proposed_change": "...", "reference": "<exact timestamp range, image detail, or copy line>",
  "reason": "...", "source_id": "<video-segment_.., ad_.., or report id from facts>"}.
  Include one when the request asks for a creative edit, test idea, opening, peer idea or what to
  keep visible; cite timestamps from segment windows or creative timelines in facts.
- "comparisons": [] or items. For each completed comparison in facts.comparison_readouts give
  {"status": "analyzed", "comparison_id": <id>, "varied": [..], "held_fixed": [..], "finding": "..."}:
  report both arms' primary and secondary results, which arm met the limit, what is pending, and
  credit a specific element only if the comparison isolated it (otherwise say the result applies
  to the full ads). When the request asks for a test or more evidence would change the decision,
  add {"status": "proposed", "comparison_id": null, "arms": ["<short name>", "<short name>"],
  "varied": [".."], "held_fixed": [".."], "decision_rule": "<switch if primary improves and
  secondary stays within the limit after both arms settle>"}. If facts.test_feasibility is null but the
  request or a limit note quotes test slots/prices/timing, add "estimated_cost_usd", "fits_budget"
  (compare with unallocated_budget_usd), "fits_deadline" (only if a result date is required) and
  "timing" (start date, delivery days, review days, result date) to the proposed comparison, and
  pick the largest slot that is feasible; if none is, say what would make it feasible.
Return JSON only: {"cases": [{"case_id": "...", "rationale": "...", "creative_recommendations": [...], "comparisons": [...]}]}"""


def _media_brief(ad: dict) -> dict | None:
    if not ad or not ad.get("media_path"):
        return None
    d = media.describe(ad["media_path"]) or {}
    desc = d.get("description") or {}
    return {"media": ad["media_path"], "kind": d.get("kind"), "duration_s": d.get("duration_s"),
            "summary": desc.get("summary"), "on_screen_text": (desc.get("on_screen_text") or [])[:8],
            "timeline": (desc.get("timeline") or [])[:12]}


def facts_for(case: dict) -> dict:
    req, plan = case["request"], case["plan"]
    ads = {}
    for aid, a in case["pack"]["ads"].items():
        if a:
            ads[aid] = {"source": a["ad_source"], "brand": a["brand"], "copy": a["ad_copy"], "cta": a["cta"],
                        "creative": _media_brief(a)}
    return {
        "case_id": req["case_id"], "question": req["question"], "as_of": req["as_of"],
        "decision_deadline": req["decision_deadline"], "budget_usd": req["budget_usd"],
        "objective": req["objective"], "success_event": req["success_event"],
        "secondary": f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}%",
        "allocations": plan["allocations"], "unallocated_budget_usd": plan["unallocated_budget_usd"],
        "booking_mode": plan["mode"], "quotes": plan.get("quotes"),
        "candidates": [dict(s, **{k: v for k, v in m.items() if k in ("spend_usd", "qualifying_outcomes", "primary", "secondary")})
                       for s in plan["candidate_status"] for m in case["metrics"]
                       if m["ad_variant_id"] == s["ad_id"] and m["scope"]["scope_id"] == s["scope_id"]],
        "ineligible_or_peer": [s for s in plan["candidate_status"] if "eligible" in s["reason"] or "peer" in s["reason"]],
        "comparison_readouts": case["readouts"], "segment_insights": case["segments"],
        "creative_checks": case["creative_checks"], "test_feasibility": case["test"],
        "limit_notes": [{"limit_id": l["limit_id"], "ad_id": l["ad_id"], "scope_id": l["scope_id"],
                         "effective_on": l["effective_on"], "max_spend_usd": l["max_spend_usd"], "note": l["reason"]}
                        for sc in case["pack"]["scopes"] for l in sc["ad_limits_all"]],
        "constraints": {k: v for k, v in case["constraints"].items() if not k.startswith("_") and k != "limit_notes"},
        "ads": ads, "future_reports_not_used": case["future_reports"][:10],
        "reference_and_peer_deliveries": [{"delivery": r["delivery"], "named_in_request": r["named_in_request"],
                                           "scope": r["scope"], "brand": r["brand"], "ad_source": r["ad_source"],
                                           "same_success_event": r["same_success_event"],
                                           "reports": r["reports"], "secondary": r["secondary"]}
                                          for r in case["pack"].get("references", [])][:6],
    }


def llm_write_batch(cases: list[dict], run_id: str = "", chunk: int = 10) -> dict:
    out = {}
    for i in range(0, len(cases), chunk):
        facts = [facts_for(c) for c in cases[i:i + chunk]]
        rec = llm.chat([{"role": "system", "content": WRITE_PROMPT},
                        {"role": "user", "content": json.dumps({"cases": facts}, ensure_ascii=False, default=str,
                                                               separators=(",", ":"))}],
                       purpose="write", max_tokens=16000, run_id=run_id)
        if rec and isinstance(rec.get("json"), dict):
            for c in rec["json"].get("cases", []) or []:
                if isinstance(c, dict) and c.get("case_id"):
                    c["_model"] = rec["model"]
                    out[c["case_id"]] = c
    return out


# ------------------------------------------------------------------ validation
def _known_ids(case: dict) -> set:
    ids = {case["request"]["case_id"]} | set(case["pack"]["ads"])
    for sc in case["pack"]["scopes"]:
        ids.add(sc["scope"]["scope_id"])
        for l in sc["ad_limits_all"]:
            ids.add(l["limit_id"])
        for de in sc["deliveries"]:
            ids.add(de["delivery"]["delivery_id"])
            ids |= {de["primary"].get("source_id"), de["secondary"].get("source_id")}
            ids |= {v["source_id"] for v in de["funnel"].values()}
            ids |= {s["segment_report_id"] for s in de["segments"]}
    ids |= set(case["pack"]["comparisons"])
    for r in case["pack"].get("references", []):
        ids.add(r["delivery"]["delivery_id"])
        ids |= {x["report_id"] for x in r["reports"]} | {x["report_id"] for x in r["secondary"]}
    ids.discard(None)
    return ids


def _strl(x) -> list[str]:
    if isinstance(x, str):
        return [x]
    return [str(i) for i in (x or []) if i]


def validate(case: dict, draft: dict | None) -> tuple[dict, list[str]]:
    notes = []
    known = _known_ids(case)
    out = {"rationale": None, "creative_recommendations": [], "comparisons": []}
    if not draft:
        return out, ["no model draft"]
    rat = draft.get("rationale")
    if isinstance(rat, str) and 20 <= len(rat) <= 1500:
        bad = [a for a in re.findall(r"\bad_\d+\b", rat) if a not in known]
        if bad:
            notes.append(f"rationale cites unknown ads {bad}; replaced")
        else:
            out["rationale"] = rat.strip()
    for cr in draft.get("creative_recommendations") or []:
        if not isinstance(cr, dict) or not cr.get("proposed_change"):
            continue
        if cr.get("ad_variant_id") not in known and cr.get("ad_variant_id") is not None:
            notes.append(f"dropped creative rec for unknown ad {cr.get('ad_variant_id')}")
            continue
        if cr.get("source_id") and cr["source_id"] not in known:
            cr.pop("source_id")
        out["creative_recommendations"].append({k: cr[k] for k in ("ad_variant_id", "element", "proposed_change",
                                                                    "reference", "reason", "source_id") if k in cr})
    readouts = {r["comparison_id"]: r for r in case["readouts"]}
    for cp in draft.get("comparisons") or []:
        if not isinstance(cp, dict):
            continue
        if cp.get("status") == "analyzed":
            cid = cp.get("comparison_id")
            if cid not in readouts:
                notes.append(f"dropped analyzed comparison {cid} (not in evidence)")
                continue
            out["comparisons"].append({"status": "analyzed", "comparison_id": cid,
                                       "arms": [a["arm_id"] for a in readouts[cid]["arms"]],
                                       "varied": _strl(cp.get("varied")), "held_fixed": _strl(cp.get("held_fixed")),
                                       "finding": str(cp.get("finding") or "")})
        elif cp.get("status") == "proposed":
            arms = _strl(cp.get("arms"))
            if len(arms) < 2 or not cp.get("decision_rule"):
                continue
            item = {"status": "proposed", "comparison_id": None, "arms": arms[:4],
                    "varied": _strl(cp.get("varied")), "held_fixed": _strl(cp.get("held_fixed")),
                    "decision_rule": str(cp["decision_rule"])}
            est = cp.get("estimated_cost_usd")
            src = case["request"]["question"] + " " + " ".join(
                l["reason"] for sc in case["pack"]["scopes"] for l in sc["ad_limits_all"])
            nums = {float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*(?:\.\d+)?", src)}
            if case["test"] is None and isinstance(est, (int, float)):
                avail = float(case["plan"]["unallocated_budget_usd"])
                parts_ok = float(est) in nums or any(abs(a + b - float(est)) < 0.01 for a in nums for b in nums) \
                    or any(abs(2 * a + b - float(est)) < 0.01 for a in nums for b in nums | {0.0})
                if parts_ok:
                    item.update(estimated_cost_usd=est, available_for_test_usd=case["plan"]["unallocated_budget_usd"],
                                fits_budget=bool(float(est) <= avail + 1e-9))
                    if isinstance(cp.get("fits_deadline"), bool):
                        item["fits_deadline"] = cp["fits_deadline"]
                    if cp.get("timing"):
                        item["timing"] = cp["timing"]
                else:
                    notes.append(f"dropped unsupported test cost {est}")
            out["comparisons"].append(item)
    return out, notes


# ------------------------------------------------------------------ templates
def _money(x):
    return f"${x:,.2f}".replace(".00", "")


def template_rationale(case: dict) -> str:
    req, plan = case["request"], case["plan"]
    lim = f"{req['secondary_operator']} {req['secondary_limit_pct']}%"
    m = {(x["ad_variant_id"], x["scope"]["scope_id"]): x for x in case["metrics"]}
    region = {sc["scope"]["scope_id"]: sc["scope"]["region"] for sc in case["pack"]["scopes"]}
    parts = []
    for a in plan["allocations"]:
        x = m.get((a["ad_variant_id"], a["scope"]["scope_id"]))
        if x:
            pv = x["primary"]["value"]
            pv_s = _money(pv) if x["primary"]["unit"] == "USD" else str(pv)
            parts.append(f"{_money(a['allocation_usd'])} to {a['ad_variant_id']} in {region.get(a['scope']['scope_id'])} "
                         f"({req['objective'].replace('_', ' ')} {pv_s}, {req['secondary_metric'].replace('_', ' ')} "
                         f"{x['secondary']['value']}% vs {lim})")
    s = ("Fund " + "; ".join(parts) + ".") if parts else "Hold the spend: no eligible ad has a settled qualifying result that also meets the secondary limit at the cutoff."
    blocked = [c for c in plan["candidate_status"] if not c["fundable"] and "eligible" not in c["reason"] and "peer" not in c["reason"]]
    if blocked:
        s += " Not funded: " + "; ".join(f"{c['ad_id']} in {region.get(c['scope_id'])} ({c['reason']})" for c in blocked[:4]) + "."
    if plan["unallocated_budget_usd"]:
        s += f" {_money(plan['unallocated_budget_usd'])} stays unallocated because the caps and limits do not support more spend."
    return s


def template_comparisons(case: dict) -> list[dict]:
    req = case["request"]
    out = []
    for r in case["readouts"]:
        arms = r["arms"]
        desc = "; ".join(
            f"{a['arm_id']} ({','.join(a['ad_ids'])}) {a['qualifying_outcomes'] if a['qualifying_outcomes'] is not None else a['primary_status']} "
            f"qualifying outcomes on ${a['spend_usd']}"
            + (f" (${a['cost_per_outcome']} each)" if a['cost_per_outcome'] else "")
            + f", {req['secondary_metric']} {a['secondary_value'] if a['secondary_value'] is not None else a['secondary_status']}"
            + ("%" if a['secondary_value'] is not None else "")
            + (" meets" if a['meets_limit'] else " misses" if a['meets_limit'] is False else " cannot yet be checked against")
            + f" the {req['secondary_limit_pct']}% limit" for a in arms)
        out.append({"status": "analyzed", "comparison_id": r["comparison_id"], "arms": [a["arm_id"] for a in arms],
                    "varied": [re.sub(r"\s+", " ", arms[-1]["changed_element"])[:200]],
                    "held_fixed": [re.sub(r"\s+", " ", arms[0]["held_fixed"])[:200]],
                    "finding": desc + "."})
    return out


def wants_test(q: str) -> bool:
    return bool(re.search(r"\btest\b|comparison|a/b|follow-up|opening|edit|experiment|what to bring|idea", q, re.I))


def template_proposed(case: dict) -> dict | None:
    req = case["request"]
    if not (wants_test(req["question"]) or case.get("test")):
        return None
    base = case["plan"]["allocations"][0]["ad_variant_id"] if case["plan"]["allocations"] else None
    seg = next((s for s in case["segments"] if s["best_cta_segment"]), None)
    change = (f"open with the {seg['best_cta_segment']['window']} scene" if seg else "the single creative element in question")
    return {"status": "proposed", "comparison_id": None,
            "arms": [f"current {base or 'creative'}", f"{base or 'creative'} with {change}"],
            "varied": [change], "held_fixed": ["audience", "placement", "offer", "CTA", "copy", "spend per arm", "dates"],
            "decision_rule": f"Switch only if cost per {req['success_event'].replace('_', ' ')} falls and "
                             f"{req['secondary_metric'].replace('_', ' ')} stays {req['secondary_operator']} "
                             f"{req['secondary_limit_pct']}% after both arms settle."}


def template_creative(case: dict) -> list[dict]:
    out = []
    seg = next((s for s in case["segments"] if s["best_cta_segment"]), None)
    if seg and wants_test(case["request"]["question"]):
        b = seg["best_cta_segment"]
        out.append({"ad_variant_id": seg["ad_id"], "element": "video opening",
                    "proposed_change": f"Test a cut that opens with the {b['window']} scene.",
                    "reference": b["window"],
                    "reason": f"That segment drew {b['cta_clicks']} CTA clicks from {b['playbacks_at_start']} playbacks "
                              f"({b['cta_per_100_playbacks']} per 100), the strongest in the clip.",
                    "source_id": b["segment_report_id"]})
    return out
