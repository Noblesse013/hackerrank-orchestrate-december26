"""Evaluator for the campaign budget agent.

Reads the agent's output CSV and per-case traces, re-derives the facts *independently*
from the raw sqlite tables (no agent code is imported for metrics), and writes one
verdict per case to evaluation/evaluation.md.

Checks
  Format    header, one row per request, JSON arrays of objects, compact single-line JSON.
  Evidence  trace retrieved the brief and the case's scopes; every cited source id exists
            and was visible at as_of; metrics cover every eligible client (ad, scope) pair.
  Reasoning reported spend/outcomes/primary/secondary match an independent recomputation;
            analyzed comparisons use recorded comparison + arm ids with correct arm numbers;
            proposed tests carry cost/fit fields when the request prices a test, and the
            arithmetic is right; creative recommendations cite a reference when asked.
  Decision  allocations reconcile to the budget; every funded pair is a client ad in an
            eligible scope, within scope cap, ad-specific note and shared caps, with a
            confirmed qualifying result and a confirmed secondary that meets the limit.
  Gold      for sample requests, exact match against the worked plan's allocation.
  Judge     optional batched LLM review of rationale grounding / question coverage.

Usage: python code/evaluation/main.py [--output output.csv] [--requests dataset/marketing_requests.csv]
                                      [--judge N]  (N = cases per judge call, 0 = off)
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
DS = ROOT / "dataset"
HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]


def q(db, sql, args=()):
    con = sqlite3.connect(f"file:{DS / db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in con.execute(sql, args)]
    finally:
        con.close()


class Truth:
    """Independent re-derivation of the facts for a request."""

    def __init__(self):
        self.scopes = {r["scope_id"]: r for r in q("case_scopes.sqlite", "select * from case_scopes")}
        self.dels = {r["delivery_id"]: r for r in q("delivery_report.sqlite", "select * from delivery_report")}
        self.ads = {r["ad_id"]: r for r in q("ads.sqlite", "select * from ads")}
        self.out = defaultdict(list)
        for r in q("outcome_reports.sqlite", "select * from outcome_reports"):
            self.out[r["delivery_id"]].append(r)
        self.sec = defaultdict(list)
        for r in q("secondary_reports.sqlite", "select * from secondary_reports"):
            self.sec[r["delivery_id"]].append(r)
        self.limits = defaultdict(list)
        for r in q("ad_limits.sqlite", "select * from ad_limits"):
            self.limits[(r["scope_id"], r["ad_id"])].append(r)
        self.ab = defaultdict(list)
        for r in q("ab_tests.sqlite", "select * from ab_tests"):
            self.ab[r["comparison_id"]].append(r)
        self.segs = {r["segment_report_id"]: r for r in q("video_segment_metrics.sqlite", "select * from video_segment_metrics")}
        self.source_date = {}
        for d in (self.out, self.sec):
            for lst in d.values():
                for r in lst:
                    self.source_date[r["report_id"]] = r["reported_on"]
        for lst in self.limits.values():
            for r in lst:
                self.source_date[r["limit_id"]] = max(r["reported_on"], r["effective_on"])
        for cid, lst in self.ab.items():
            self.source_date[cid] = max(r["reported_on"] for r in lst)
        for sid, r in self.segs.items():
            self.source_date[sid] = r["reported_on"]
        self.static_ids = set(self.scopes) | set(self.dels) | set(self.ads)

    def latest(self, recs, as_of):
        vis = sorted((r for r in recs if r["reported_on"] <= as_of), key=lambda r: (r["reported_on"], r["report_id"]))
        # an operational/dashboard export never replaces a signed (decision-grade) snapshot
        grade = [r for r in vis if not re.search(r"operational dashboard export|dashboard placeholder|planning deck|"
                                                   r"provisional browser-session", r.get("measurement_definition") or "", re.I)]
        vis = grade or vis
        return vis[-1] if vis else None

    def pair(self, req, scope_id, ad_id):
        ds = [d for d in self.dels.values() if d["scope_id"] == scope_id and d["ad_id"] == ad_id]
        spend = sum(d["spend_usd"] for d in ds)
        outc, num, den, p_ok, s_ok = 0, 0, 0, True, True
        for d in ds:
            o = self.latest([r for r in self.out[d["delivery_id"]] if r["event"] == req["success_event"] and r["stage"] == "outcome"], req["as_of"])
            if o is None or o["count"] is None:
                p_ok = False
            else:
                outc += o["count"]
            s = self.latest([r for r in self.sec[d["delivery_id"]] if r["metric"] == req["secondary_metric"]], req["as_of"])
            if s is None or s["numerator"] is None or not s["denominator"]:
                s_ok = False
            else:
                num += s["numerator"]; den += s["denominator"]
        rate = round(100 * num / den, 2) if s_ok and den else None
        lim = float(req["secondary_limit_pct"])
        meets = None if rate is None else (rate <= lim + 1e-9 if req["secondary_operator"] == "<=" else rate >= lim - 1e-9)
        return {"spend": round(spend, 2), "outcomes": outc if p_ok else None, "rate": rate, "meets": meets,
                "cpa": round(spend / outc, 2) if p_ok and outc else None, "n_deliveries": len(ds)}

    def active_limit(self, scope_id, ad_id, as_of):
        vis = [l for l in self.limits.get((scope_id, ad_id), []) if l["reported_on"] <= as_of and l["effective_on"] <= as_of]
        bad = re.compile(r"supersede|provisional|preliminary|earlier|unsigned|not approved|too late|next booking proposal|initial (order|request)|first quote|working draft|mock-up initially", re.I)
        good = [l for l in vis if not bad.search(l["reason"])]
        lst = sorted(good or vis, key=lambda l: (l["effective_on"], l["reported_on"], l["limit_id"]))
        return lst[-1] if lst else None


def shared_caps(question: str, as_of: str):
    m = re.search(r"shared cap covers ((?:ad_\d+(?:,\s*| and |, and )?)+)\s*together", question, re.I)
    if not m:
        return None
    caps = sorted((d, float(v.replace(",", ""))) for d, v in re.findall(
        r"effective on (\d{4}-\d\d-\d\d) (?:was|is) \$([\d,.]+)", question) if d <= as_of)
    return (re.findall(r"ad_\d+", m.group(1)), caps[-1][1]) if caps else None


def check_case(req, row, trace, T: Truth, gold=None):
    issues, warns, passes = [], [], []
    as_of = req["as_of"]
    try:
        J = {k: json.loads(row[k]) for k in HEADER if k.endswith("_json")}
    except Exception as e:  # noqa: BLE001
        return "FAIL", [f"format: unparseable JSON ({e})"], [], [], {}
    for k, v in J.items():
        if not isinstance(v, list) or any(not isinstance(x, dict) for x in v):
            issues.append(f"format: {k} is not an array of objects")
        if "\n" in row[k]:
            issues.append(f"format: {k} is not single-line")
    budget = float(req["budget_usd"])
    allocs = J["allocations_json"]
    total = sum(float(a.get("allocation_usd") or 0) for a in allocs)
    try:
        un = float(row["unallocated_budget_usd"])
    except ValueError:
        un = None
        issues.append("decision: unallocated_budget_usd is not numeric")
    if un is not None and abs(total + un - budget) > 0.011:
        issues.append(f"decision: allocations {total} + unallocated {un} != budget {budget}")
    elif un is not None:
        passes.append(f"budget reconciles (${total:g} + ${un:g} = ${budget:g})")
    if total > budget + 0.01:
        issues.append("decision: allocations exceed budget")
    # ---- decision checks per allocation
    per_scope = Counter()
    sc_rule = shared_caps(req["question"], as_of)
    shared_total = 0.0
    for a in allocs:
        ad, sid, amt = a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), float(a.get("allocation_usd") or 0)
        s = T.scopes.get(sid)
        if not s or s["case_id"] != req["case_id"]:
            issues.append(f"decision: {sid} is not a scope of {req['case_id']}")
            continue
        if not s["eligible"]:
            issues.append(f"decision: {ad} funded in ineligible scope {sid}")
        if T.ads.get(ad, {}).get("ad_source") != "campaign":
            issues.append(f"decision: {ad} is not a client campaign ad")
        per_scope[sid] += amt
        p = T.pair(req, sid, ad)
        if p["n_deliveries"] == 0:
            issues.append(f"decision: {ad} has no delivery history in {sid}")
        if p["outcomes"] is None or not p["outcomes"]:
            issues.append(f"decision: {ad}@{sid} funded without a confirmed qualifying result")
        if p["meets"] is not True:
            issues.append(f"decision: {ad}@{sid} funded but secondary is {p['rate']} (meets={p['meets']})")
        lim = T.active_limit(sid, ad, as_of)
        if lim and lim["max_spend_usd"] is not None and amt > lim["max_spend_usd"] + 0.01:
            issues.append(f"decision: {ad}@{sid} ${amt:g} exceeds {lim['limit_id']} ${lim['max_spend_usd']:g}")
        if sc_rule and ad in sc_rule[0]:
            shared_total += amt
    for sid, amt in per_scope.items():
        cap = T.scopes[sid]["max_spend_usd"]
        if cap is not None and amt > cap + 0.01:
            issues.append(f"decision: scope {sid} gets ${amt:g} over its ${cap:g} cap")
    if sc_rule and shared_total > sc_rule[1] + 0.01:
        issues.append(f"decision: shared cap ${sc_rule[1]:g} for {sc_rule[0]} exceeded (${shared_total:g})")
    if allocs and not issues:
        passes.append("every funded pair is eligible, within caps, settled and inside the secondary limit")
    # under-spend: money left while a settled, passing, eligible pair still has room
    single = re.search(r"at most one complete block|full-budget alternatives|use at most one", req["question"], re.I)
    if un is not None and un >= 1 and not single:
        funded = Counter()
        for a in allocs:
            funded[(a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"))] += float(a.get("allocation_usd") or 0)
        room = []
        for sid in [s for s, x in T.scopes.items() if x["case_id"] == req["case_id"] and x["eligible"]]:
            cap = T.scopes[sid]["max_spend_usd"]
            left = (cap if cap is not None else 1e9) - per_scope[sid]
            if left < 1:
                continue
            for ad in {d["ad_id"] for d in T.dels.values() if d["scope_id"] == sid}:
                if T.ads.get(ad, {}).get("ad_source") != "campaign":
                    continue
                p = T.pair(req, sid, ad)
                if not p["outcomes"] or p["meets"] is not True:
                    continue
                lim = T.active_limit(sid, ad, as_of)
                lim_left = (lim["max_spend_usd"] if lim and lim["max_spend_usd"] is not None else 1e9) - funded[(ad, sid)]
                if lim and lim.get("remaining_capacity") == 0:
                    continue
                if min(left, lim_left) >= 1:
                    room.append(f"{ad}@{sid} (${min(left, lim_left, un):g})")
        if room:
            warns.append("decision: unallocated budget while settled passing pairs have room: " + ", ".join(room[:3])
                         + " (acceptable only if a creative requirement, minimum count or shared cap blocks them)")
    # ---- evidence
    steps = {s["step"]: s for s in (trace or {}).get("steps", [])}
    case_scopes = {sid for sid, s in T.scopes.items() if s["case_id"] == req["case_id"]}
    if not trace:
        issues.append("evidence: no trace for this case")
    else:
        r = steps.get("retrieve", {})
        if not r.get("brief"):
            warns.append("evidence: brief not retrieved")
        if set(r.get("scopes", [])) != case_scopes:
            issues.append("evidence: retrieved scopes differ from the case's scopes")
        else:
            passes.append(f"retrieved brief and all {len(case_scopes)} case scopes")
    refs = J["evidence_refs_json"]
    late, unknown = [], []
    for e in refs:
        sid = e.get("source_id")
        if not sid or sid == req["case_id"] or str(sid).startswith("campaign_briefs/"):
            continue
        if sid in T.source_date:
            if T.source_date[sid] > as_of:
                late.append(sid)
        elif sid not in T.static_ids:
            unknown.append(sid)
    if late:
        issues.append(f"evidence: cites records published after the cutoff: {late[:5]}")
    if unknown:
        issues.append(f"evidence: cites unknown source ids: {unknown[:5]}")
    if refs and not late and not unknown:
        passes.append(f"{len(refs)} citations, all known and visible at {as_of}")
    # coverage of eligible client pairs
    elig_pairs = {(d["ad_id"], d["scope_id"]) for d in T.dels.values()
                  if d["scope_id"] in case_scopes and T.scopes[d["scope_id"]]["eligible"]
                  and T.ads.get(d["ad_id"], {}).get("ad_source") == "campaign"}
    dm = J["decision_metrics_json"]
    reported = {(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")): m for m in dm if "secondary" in m}
    missing = elig_pairs - set(reported)
    if missing:
        warns.append(f"evidence: decision metrics omit eligible pairs {sorted(missing)[:4]}")
    # ---- reasoning: metric recomputation
    bad = []
    for (ad, sid), m in reported.items():
        if sid not in case_scopes:
            continue
        p = T.pair(req, sid, ad)
        sec = m.get("secondary") or {}
        if p["rate"] is not None and (sec.get("value") is None or abs(float(sec["value"]) - p["rate"]) > 0.02):
            bad.append(f"{ad}@{sid} secondary {sec.get('value')} vs {p['rate']}")
        if p["rate"] is None and sec.get("status") == "confirmed":
            bad.append(f"{ad}@{sid} secondary marked confirmed but not settled at cutoff")
        if sec.get("meets_limit") is not None and p["meets"] is not None and sec["meets_limit"] != p["meets"]:
            bad.append(f"{ad}@{sid} meets_limit {sec['meets_limit']} vs {p['meets']}")
        if m.get("qualifying_outcomes") is not None and p["outcomes"] is not None and m["qualifying_outcomes"] != p["outcomes"]:
            bad.append(f"{ad}@{sid} outcomes {m['qualifying_outcomes']} vs {p['outcomes']}")
        if req["objective"] == "cost_per_outcome" and p["cpa"] is not None:
            v = (m.get("primary") or {}).get("value")
            if v is None or abs(float(v) - p["cpa"]) > 0.02:
                bad.append(f"{ad}@{sid} cost/outcome {v} vs {p['cpa']}")
    if bad:
        issues.append("reasoning: metric mismatch " + "; ".join(bad[:4]))
    elif reported:
        passes.append(f"{len(reported)} metric rows match independent recomputation")
    # comparisons
    comps = J["comparisons_json"]
    visible_ab = {cid for cid, rows in T.ab.items()
                  if any(T.dels.get(r["delivery_id"], {}).get("scope_id") in case_scopes for r in rows)
                  and max(r["reported_on"] for r in rows) <= as_of}
    analyzed = {c.get("comparison_id") for c in comps if c.get("status") == "analyzed"}
    for c in comps:
        if c.get("status") == "analyzed":
            cid = c.get("comparison_id")
            if cid not in T.ab:
                issues.append(f"reasoning: analyzed comparison {cid} does not exist")
                continue
            arms = sorted({r["arm_id"] for r in T.ab[cid]})
            if sorted(c.get("arms") or []) != arms:
                issues.append(f"reasoning: {cid} arms {c.get('arms')} != recorded {arms}")
            if not c.get("finding"):
                issues.append(f"reasoning: {cid} has no finding")
            if not c.get("varied") or not c.get("held_fixed"):
                warns.append(f"reasoning: {cid} missing varied/held_fixed")
        elif c.get("status") == "proposed":
            if not c.get("decision_rule") or len(c.get("arms") or []) < 2:
                issues.append("reasoning: proposed test lacks arms or decision rule")
    if visible_ab - analyzed:
        warns.append(f"reasoning: completed comparisons not analyzed: {sorted(visible_ab - analyzed)}")
    elif visible_ab:
        passes.append(f"analyzed completed comparison(s) {sorted(visible_ab)}")
    # priced test arithmetic
    m = re.search(r"at least \$([\d.]+) of media per arm(?: plus a one-time \$([\d.]+) setup fee)?", req["question"]) \
        or re.search(r"\$([\d.]+) of media for each arm()", req["question"])
    if m:
        est = 2 * float(m.group(1)) + float(m.group(2) or 0)
        prop = [c for c in comps if c.get("status") == "proposed"]
        if not prop:
            issues.append("reasoning: request prices a test but no proposed comparison")
        else:
            p0 = next((c for c in prop if "estimated_cost_usd" in c), None)
            if not p0:
                issues.append("reasoning: proposed test missing estimated_cost_usd/fits_budget")
            else:
                if abs(float(p0["estimated_cost_usd"]) - est) > 0.01:
                    issues.append(f"reasoning: test cost {p0['estimated_cost_usd']} != {est}")
                if un is not None and abs(float(p0.get("available_for_test_usd", -1)) - un) > 0.01:
                    issues.append("reasoning: available_for_test_usd != unallocated budget")
                if un is not None and p0.get("fits_budget") != (est <= un + 1e-9):
                    issues.append("reasoning: fits_budget is wrong")
                else:
                    passes.append(f"test costed at ${est:g} vs ${un:g} available")
    if re.search(r"timestamp|image detail|line of copy|cite the detail", req["question"], re.I):
        crs = J["creative_recommendations_json"]
        if not any(c.get("reference") for c in crs):
            warns.append("reasoning: request asks for a cited creative detail but no reference given")
    # ---- gold (samples only)
    gold_res = {}
    if gold:
        g = sorted((a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"])) for a in json.loads(gold["allocations_json"]))
        mine = sorted((a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), float(a.get("allocation_usd") or 0)) for a in allocs)
        gold_res = {"allocation_match": g == mine,
                    "unallocated_match": un is not None and abs(un - float(gold["unallocated_budget_usd"])) < 0.01}
        (passes if g == mine else issues).append("gold: allocation " + ("matches" if g == mine else f"differs: mine {mine} gold {g}"))
    verdict = "FAIL" if issues else ("WARN" if warns else "PASS")
    return verdict, issues, warns, passes, gold_res


JUDGE_PROMPT = """You review campaign budget plans written by an agent. For each case you get the client
request, the agent's allocation, key metrics, comparisons, creative recommendations and rationale.
Score 1-5 each: "grounded" (claims follow from the cited numbers; no invented facts),
"answers_question" (every explicit sub-question in the request is addressed),
"creative_and_tests" (creative ideas / tests are specific, cite a timestamp/image/copy when asked,
and a proposed test states what changes, what stays fixed and the switching rule; 5 if none needed).
Return JSON only: {"reviews": [{"case_id": "...", "grounded": n, "answers_question": n,
"creative_and_tests": n, "comment": "<one sentence on the main weakness>"}]}"""


def judge(cases, batch, run_id):
    sys.path.insert(0, str(CODE))
    from agent import llm
    out = {}
    for i in range(0, len(cases), batch):
        items = cases[i:i + batch]
        payload = [{"case_id": c["req"]["case_id"], "question": c["req"]["question"],
                    "secondary": f"{c['req']['secondary_metric']} {c['req']['secondary_operator']} {c['req']['secondary_limit_pct']}",
                    "allocations": json.loads(c["row"]["allocations_json"]),
                    "unallocated": c["row"]["unallocated_budget_usd"],
                    "metrics": [{k: m.get(k) for k in ("ad_variant_id", "scope", "qualifying_outcomes", "primary", "secondary")}
                                for m in json.loads(c["row"]["decision_metrics_json"])][:10],
                    "comparisons": json.loads(c["row"]["comparisons_json"]),
                    "creative_recommendations": json.loads(c["row"]["creative_recommendations_json"]),
                    "rationale": c["row"]["rationale"]} for c in items]
        rec = llm.chat([{"role": "system", "content": JUDGE_PROMPT},
                        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)}],
                       purpose="judge", max_tokens=12000, run_id=run_id)
        if rec and isinstance(rec.get("json"), dict):
            for r in rec["json"].get("reviews", []) or []:
                if isinstance(r, dict) and r.get("case_id"):
                    r["_model"] = rec["model"]
                    out[r["case_id"]] = r
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default=str(ROOT / "output.csv"))
    ap.add_argument("--requests", default=str(DS / "marketing_requests.csv"))
    ap.add_argument("--gold", default="")
    ap.add_argument("--report", default=str(CODE / "evaluation" / "evaluation.md"))
    ap.add_argument("--judge", type=int, default=0, help="cases per LLM judge call (0 = off)")
    ap.add_argument("--run-id", default="evaluation")
    args = ap.parse_args()
    raw = open(args.output, "rb").read()
    fmt = []
    if b"\r\n" in raw:
        fmt.append("output uses CRLF line endings")
    with open(args.output, encoding="utf-8", newline="") as fh:
        rd = csv.reader(fh)
        header = next(rd)
        rows = [dict(zip(header, r)) for r in rd]
    if header != HEADER:
        fmt.append(f"header mismatch: {header}")
    reqs = {r["case_id"]: r for r in csv.DictReader(open(args.requests, encoding="utf-8"))}
    got = {r["case_id"]: r for r in rows}
    if len(rows) != len(reqs):
        fmt.append(f"{len(rows)} rows for {len(reqs)} requests")
    if set(got) != set(reqs):
        fmt.append(f"case id mismatch: missing {sorted(set(reqs) - set(got))[:5]} extra {sorted(set(got) - set(reqs))[:5]}")
    golds = {}
    if args.gold:
        golds = {r["case_id"]: r for r in csv.DictReader(open(args.gold, encoding="utf-8"))}
    T = Truth()
    results = []
    for cid, req in reqs.items():
        row = got.get(cid)
        tp = CODE / "traces" / f"{cid}.json"
        trace = json.loads(tp.read_text(encoding="utf-8")) if tp.exists() else None
        if row is None:
            results.append({"req": req, "row": None, "verdict": "FAIL", "issues": ["missing output row"], "warns": [], "passes": [], "gold": {}, "trace": None})
            continue
        v, iss, wr, ps, gr = check_case(req, row, trace, T, golds.get(cid))
        results.append({"req": req, "row": row, "verdict": v, "issues": iss, "warns": wr, "passes": ps, "gold": gr, "trace": trace})
    reviews = judge([r for r in results if r["row"]], args.judge, args.run_id) if args.judge else {}
    write_report(args, results, fmt, reviews)


def _steps_summary(trace):
    if not trace:
        return "no trace"
    st = {s["step"]: s for s in trace["steps"]}
    parts = []
    r = st.get("retrieve", {})
    parts.append(f"retrieve: {len(r.get('eligible_scopes', []))}/{len(r.get('scopes', []))} eligible scopes, {r.get('deliveries')} deliveries, "
                 f"{len(r.get('visible_limits', []))} visible limits ({len(r.get('hidden_after_cutoff', []))} hidden after cutoff)")
    i = st.get("interpret", {})
    cons = {k: v for k, v in (i.get("constraints") or {}).items() if k in ("min_confirmed_outcomes", "shared_caps", "booking_mode", "test_pricing", "creative_requirement", "value_per_outcome_by_ad", "conditional_test")}
    parts.append(f"interpret ({i.get('source')}): {json.dumps(cons, ensure_ascii=False)[:220]}")
    if "inspect_creative" in st:
        ch = st["inspect_creative"]["checks"]
        parts.append("inspect: " + "; ".join(f"{c['ad_id']} {'met' if c['satisfied'] else 'not met' if c['satisfied'] is False else '?'} via {c['method']}" for c in ch[:4]))
    p = st.get("plan", {})
    parts.append(f"plan ({p.get('mode')}): ranked {p.get('ranked')[:3] if p.get('ranked') else []}")
    w = st.get("write", {})
    parts.append(f"write: model rationale={w.get('used_model_rationale')} creative={w.get('used_model_creative')}")
    return " | ".join(parts)


def write_report(args, results, fmt, reviews):
    cnt = Counter(r["verdict"] for r in results)
    gold = [r["gold"] for r in results if r["gold"]]
    L = ["# Evaluation report", "",
         f"Output: `{Path(args.output).name}` · Requests: `{Path(args.requests).name}` · Cases: {len(results)}", "",
         "## Summary", "",
         f"- Verdicts: PASS {cnt['PASS']} · WARN {cnt['WARN']} · FAIL {cnt['FAIL']}",
         f"- Format: {'OK' if not fmt else '; '.join(fmt)}"]
    if gold:
        L.append(f"- Gold allocation match (samples): {sum(g['allocation_match'] for g in gold)}/{len(gold)}; "
                 f"unallocated match {sum(g['unallocated_match'] for g in gold)}/{len(gold)}")
    if reviews:
        def avg(k):
            v = [r[k] for r in reviews.values() if isinstance(r.get(k), (int, float))]
            return round(sum(v) / len(v), 2) if v else None
        L.append(f"- LLM judge ({len(reviews)} cases): grounded {avg('grounded')}, answers_question {avg('answers_question')}, "
                 f"creative_and_tests {avg('creative_and_tests')} (1-5)")
    issue_kinds = Counter(i.split(":")[0] for r in results for i in r["issues"])
    warn_kinds = Counter(re.sub(r"[\[(].*", "", w)[:70] for r in results for w in r["warns"])
    if issue_kinds:
        L.append(f"- Failure classes: {dict(issue_kinds)}")
    if warn_kinds:
        L.append("- Most common warnings: " + "; ".join(f"{k.strip()} ({n})" for k, n in warn_kinds.most_common(6)))
    L += ["", "Checks per case: **Evidence** (brief/scopes retrieved, citations exist and are visible at `as_of`, eligible pairs covered), "
          "**Reasoning** (metrics recomputed independently from the raw tables, comparison ids/arms, priced-test arithmetic, cited creative detail), "
          "**Decision** (budget reconciliation, eligibility, scope cap, governing ad note, shared caps, confirmed outcome and secondary limit).", "",
          "## Verdicts", ""]
    for r in results:
        cid = r["req"]["case_id"]
        L.append(f"### {cid} — {r['verdict']}")
        alloc = r["row"]["allocations_json"] if r["row"] else "n/a"
        L.append(f"- Decision: {alloc} · unallocated {r['row']['unallocated_budget_usd'] if r['row'] else 'n/a'}")
        if r["issues"]:
            L.append("- Issues: " + "; ".join(r["issues"]))
        if r["warns"]:
            L.append("- Warnings: " + "; ".join(r["warns"]))
        L.append("- Verified: " + ("; ".join(r["passes"]) if r["passes"] else "nothing"))
        rv = reviews.get(cid)
        if rv:
            L.append(f"- Judge: grounded {rv.get('grounded')}, answers {rv.get('answers_question')}, creative/tests {rv.get('creative_and_tests')} — {rv.get('comment')}")
        L.append(f"- Steps: {_steps_summary(r['trace'])}")
        L.append("")
    Path(args.report).write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(f"PASS {cnt['PASS']} WARN {cnt['WARN']} FAIL {cnt['FAIL']} | format: {fmt or 'OK'}")
    if gold:
        print(f"gold allocation match {sum(g['allocation_match'] for g in gold)}/{len(gold)}")
    print(f"report -> {args.report}")


if __name__ == "__main__":
    main()
