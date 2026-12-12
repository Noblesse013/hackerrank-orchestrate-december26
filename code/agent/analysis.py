"""Deterministic facts for the output columns (numbers never come from the model)."""
from __future__ import annotations

from datetime import date

from . import creative, planner

UNIT = {"cost_per_outcome": "USD", "net_value": "USD", "max_confirmed_outcomes": "count"}


def _r(x, n=2):
    if x is None:
        return None
    x = round(float(x), n)
    return int(x) if x.is_integer() else x


def decision_metrics(rows: list[dict], req: dict, cons: dict) -> list[dict]:
    out = []
    obj = req["objective"]
    for r in rows:
        if r["ad_source"] != "campaign" or not r["scope"]["eligible"]:
            continue
        if obj == "net_value":
            pv = planner.net_value(r, req, cons)
        elif obj == "max_confirmed_outcomes":
            pv = r["outcomes"]
        else:
            pv = r["cpa"]
        pstat = r["primary_status"] if not (r["primary_status"] == "confirmed" and pv is None) else "unavailable"
        sec = {"name": req["secondary_metric"], "value": _r(r["secondary_value"]), "unit": "percent",
               "status": r["secondary_status"], "operator": req["secondary_operator"],
               "limit": _r(req["secondary_limit_pct"]), "meets_limit": r["meets_limit"]}
        if r["secondary_status"] == "confirmed":
            sec["numerator"], sec["denominator"] = r["secondary_num"], r["secondary_den"]
        elif r["secondary_settles_on"]:
            sec["expected_on"] = r["secondary_settles_on"]
        out.append({"ad_variant_id": r["ad_id"], "scope": {"scope_id": r["scope_id"]},
                    "spend_usd": _r(r["spend_usd"]), "qualifying_outcomes": r["outcomes"],
                    "primary": {"name": obj, "value": _r(pv) if pstat == "confirmed" else None,
                                "unit": UNIT.get(obj, "USD"), "status": pstat},
                    "secondary": sec})
    return out


def projected_metrics(plan: dict, req: dict) -> list[dict]:
    out = []
    for q in plan.get("quotes") or []:
        if not q.get("eligible"):
            continue
        m = {"ad_variant_id": q["ad_id"], "scope": {"scope_id": q["scope_id"]}, "quote_usd": _r(q["price"]),
             "primary": {"name": "projected_qualifying_outcomes", "value": q["projected_outcomes"],
                         "unit": "count", "status": "projected"}}
        if "projected_net_value" in q:
            m["projected_net_value"] = {"name": "projected_net_value", "value": q["projected_net_value"],
                                        "unit": "USD", "status": "projected"}
        out.append(m)
    return out


def comparison_readouts(pack: dict, rows: list[dict], req: dict) -> list[dict]:
    """Per completed comparison: both arms with their own primary/secondary numbers."""
    by_del = {}
    for sc in pack["scopes"]:
        for de in sc["deliveries"]:
            by_del[de["delivery"]["delivery_id"]] = (de, sc["scope"])
    out = []
    for cid, arms in pack["comparisons"].items():
        if not arms:
            continue
        rec = {"comparison_id": cid, "arms": [], "reported_on": max(a["reported_on"] for a in arms)}
        for arm_id in sorted({a["arm_id"] for a in arms}):
            ds = [a for a in arms if a["arm_id"] == arm_id]
            spend = outc = num = den = 0
            pst, sst, ads, scopes, dels = [], [], set(), set(), []
            for a in ds:
                if a["delivery_id"] not in by_del:
                    continue
                de, scope = by_del[a["delivery_id"]]
                dels.append(a["delivery_id"])
                ads.add(de["delivery"]["ad_id"])
                scopes.add(scope["scope_id"])
                spend += de["delivery"]["spend_usd"]
                pst.append(de["primary"]["status"])
                sst.append(de["secondary"]["status"])
                outc += de["primary"]["count"] or 0
                if de["secondary"]["status"] == "confirmed":
                    num += de["secondary"]["numerator"]
                    den += de["secondary"]["denominator"]
            p_ok = pst and all(s == "confirmed" for s in pst)
            s_ok = sst and all(s == "confirmed" for s in sst)
            sec_val = _r(100 * num / den) if s_ok and den else None
            rec["arms"].append({
                "arm_id": arm_id, "delivery_ids": dels, "ad_ids": sorted(ads), "scope_ids": sorted(scopes),
                "spend_usd": _r(spend), "qualifying_outcomes": outc if p_ok else None,
                "primary_status": "confirmed" if p_ok else ("pending" if "pending" in pst else "unavailable"),
                "cost_per_outcome": _r(spend / outc) if p_ok and outc else None,
                "secondary_value": sec_val, "secondary_counts": f"{num}/{den}" if s_ok else None,
                "secondary_status": "confirmed" if s_ok else ("pending" if "pending" in sst else "unavailable"),
                "meets_limit": (sec_val <= req["secondary_limit_pct"] if req["secondary_operator"] == "<="
                                else sec_val >= req["secondary_limit_pct"]) if sec_val is not None else None,
                "changed_element": ds[0]["changed_element"], "held_fixed": ds[0]["held_fixed"],
                "assignment": ds[0]["assignment_method"]})
        out.append(rec)
    return out


def segment_insights(pack: dict) -> list[dict]:
    out = []
    for sc in pack["scopes"]:
        for de in sc["deliveries"]:
            segs = de["segments"]
            if not segs:
                continue
            ad = pack["ads"].get(de["delivery"]["ad_id"]) or {}
            rows = []
            for s in segs:
                p = s["playbacks_at_start"]
                rows.append({"segment_report_id": s["segment_report_id"],
                             "window": f"{creative.fmt_ts(s['segment_start_ms'])}–{creative.fmt_ts(s['segment_end_ms'])}",
                             "start_ms": s["segment_start_ms"], "end_ms": s["segment_end_ms"],
                             "playbacks_at_start": p, "playbacks_at_end": s["playbacks_at_end"],
                             "retention_pct": _r(100 * s["playbacks_at_end"] / p) if p else None,
                             "cta_clicks": s["cta_clicks"],
                             "cta_per_100_playbacks": _r(100 * s["cta_clicks"] / p) if p and s["cta_clicks"] is not None else None})
            best = max((r for r in rows if r["cta_per_100_playbacks"] is not None),
                       key=lambda r: r["cta_per_100_playbacks"], default=None)
            out.append({"delivery_id": de["delivery"]["delivery_id"], "ad_id": de["delivery"]["ad_id"],
                        "scope_id": sc["scope"]["scope_id"], "media_path": ad.get("media_path"),
                        "segments": rows, "best_cta_segment": best})
    return out


def days_between(a: str, b: str) -> int:
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def test_feasibility(cons: dict, unallocated: float, req: dict) -> dict | None:
    tp = cons.get("test_pricing")
    if not tp:
        return None
    est = tp["per_arm_usd"] * tp.get("arms", 2) + (tp.get("setup_fee_usd") or 0)
    out = {"estimated_cost_usd": _r(est), "available_for_test_usd": _r(unallocated),
           "fits_budget": bool(est <= unallocated + 1e-9)}
    if not out["fits_budget"]:
        out["shortfall_usd"] = _r(est - unallocated)
        out["per_arm_affordable_usd"] = _r(max(0, unallocated - (tp.get("setup_fee_usd") or 0)) / tp.get("arms", 2))
    if cons.get("test_result_needed_by"):
        out["result_needed_by"] = cons["test_result_needed_by"]
    return out


def evidence_refs(req: dict, pack: dict, rows: list[dict], plan: dict, readouts: list[dict],
                  seg: list[dict]) -> list[dict]:
    refs = [{"source_id": req["case_id"],
             "detail": f"Budget ${_r(req['budget_usd'])}, objective {req['objective']} on {req['success_event']}, "
                       f"{req['secondary_metric']} {req['secondary_operator']} {_r(req['secondary_limit_pct'])}%, cutoff {req['as_of']}."}]
    if pack.get("brief"):
        refs.append({"source_id": pack["brief"]["path"], "detail": "Campaign brief: goal, qualifying outcome and budget."})
    seen = set()

    def add(sid, detail):
        if sid and sid not in seen:
            seen.add(sid)
            refs.append({"source_id": sid, "detail": detail})

    for sc in pack["scopes"]:
        s = sc["scope"]
        if s["eligible"]:
            add(s["scope_id"], f"Eligible {s['region']} placement ({s['audience']}, {s['platform']} {s['os']}). " + (f"Spend cap ${_r(s['max_spend_usd'])}." if s['max_spend_usd'] is not None else "No scope-level spend cap; the budget and ad notes bound spend."))
    allocated = {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in plan["allocations"]}
    for r in rows:
        if r["ad_source"] != "campaign":
            continue
        reg = r["scope"]["region"]
        if not r["scope"]["eligible"]:
            if any(r["delivery_ids"][0] in (req.get("question") or "") for _ in [0]) or r["outcomes"]:
                add(r["scope_id"], f"{reg} {r['scope']['audience']} ({r['scope']['os']}, age {r['scope']['age_band']}) is not an eligible scope for this request.")
            continue
        for sid in r["primary_sources"]:
            add(sid, f"{reg} {r['ad_id']}: {r['outcomes'] if r['outcomes'] is not None else r['primary_status']} qualifying outcomes on ${_r(r['spend_usd'])} spend.")
        for sid in r["secondary_sources"]:
            if r["secondary_status"] == "confirmed":
                add(sid, f"{reg} {r['ad_id']}: {req['secondary_metric']} {r['secondary_num']} of {r['secondary_den']} ({_r(r['secondary_value'])}%).")
            elif sid:
                add(sid, f"{reg} {r['ad_id']}: {req['secondary_metric']} {r['secondary_status']} at cutoff"
                         + (f", expected {r['secondary_settles_on']}." if r['secondary_settles_on'] else "."))
        g = r.get("governing_limit")
        if g:
            add(g["limit_id"], f"{r['ad_id']} in {reg}: {g['reason'][:160]} (max ${_r(g['max_spend_usd']) if g['max_spend_usd'] is not None else 'n/a'}).")
        if (r["ad_id"], r["scope_id"]) in allocated:
            for did in r["delivery_ids"]:
                add(did, f"{r['ad_id']} ran in {reg}: ${_r(r['spend_usd'])} spend, {r['impressions']:,} impressions, {r['clicks']:,} clicks.")
    for ro in readouts:
        add(ro["comparison_id"], "Completed comparison: " + "; ".join(
            f"{a['arm_id']} {','.join(a['ad_ids'])} {a['qualifying_outcomes']} outcomes on ${a['spend_usd']}, secondary {a['secondary_counts'] or a['secondary_status']}"
            for a in ro["arms"]))
    for ref in pack.get("references") or []:
        d = ref["delivery"]
        if not ref["named_in_request"] and ref["ad_source"] != "peer":
            continue
        outs = [r for r in ref["reports"] if r["stage"] == "outcome"]
        o = outs[-1] if outs else None
        why = []
        if ref["ad_source"] == "peer":
            why.append(f"peer brand {ref['brand']}")
        if not ref["same_success_event"]:
            why.append(f"measures {o['event'] if o else 'no qualifying outcome'} instead of {req['success_event']}")
        if ref["scope"].get("case_id") is None or not ref["scope"].get("eligible"):
            why.append("not a bookable scope for this client")
        add(d["delivery_id"], f"Reference {d['ad_id']} ({ref['brand']}) in {ref['scope'].get('region')} on {d['delivery_date']}: "
                              f"${_r(d['spend_usd'])} spend, {d['clicks']:,} clicks"
                              + (f", {o['count']} {o['event']}" if o else "") + ". Not a usable benchmark: " + "; ".join(why or ["different conditions"]) + ".")
        for r in ref["reports"][-2:]:
            add(r["report_id"], f"{d['delivery_id']} {r['event']} = {r['count']}" + (f" ({r['measurement_definition'][:120]})" if r.get("measurement_definition") else ""))
    for s in seg:
        b = s["best_cta_segment"]
        if b:
            add(b["segment_report_id"], f"{s['ad_id']} {b['window']}: {b['cta_clicks']} CTA clicks from {b['playbacks_at_start']} playbacks ({b['cta_per_100_playbacks']} per 100).")
    return refs
