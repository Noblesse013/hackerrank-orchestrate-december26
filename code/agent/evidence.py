"""Build the cutoff-respecting evidence pack for one request.

The pack is the only thing the planner and the writer see. Every number in it is
traceable to a source id (scope_*, delivery_*, outcome-report_*, secondary-report_*,
ad-limit_*, ab-test_*, video-segment_*).

Cutoff rule: a record is visible only if its `reported_on` (or `effective_on`) is on
or before `as_of`. For each delivery and metric we keep the latest visible snapshot,
because later snapshots (signed reviews, reconciliations) replace earlier ones.
"""
from __future__ import annotations

from collections import defaultdict

from . import data


def _visible(rec: dict, as_of: str, key: str = "reported_on") -> bool:
    return (rec.get(key) or "9999") <= as_of


_NON_DECISION = ("operational dashboard export", "dashboard placeholder", "planning deck", "provisional browser-session")


def _decision_grade(r: dict) -> bool:
    d = (r.get("measurement_definition") or "").lower()
    return not any(x in d for x in _NON_DECISION)


def _latest(recs: list[dict], as_of: str) -> tuple[dict | None, list[dict]]:
    vis = [r for r in recs if _visible(r, as_of)]
    if any(_decision_grade(r) for r in vis):
        vis = [r for r in vis if _decision_grade(r)]  # dashboards never replace a signed count
    future = [r for r in recs if not _visible(r, as_of)]
    vis.sort(key=lambda r: (r["reported_on"], r.get("report_id", "")))
    return (vis[-1] if vis else None), future


def _pct(num, den):
    if num is None or not den:
        return None
    return round(100.0 * num / den, 2)


def meets(value, op: str, limit) -> bool | None:
    if value is None or limit is None:
        return None
    return value <= limit + 1e-9 if op == "<=" else value >= limit - 1e-9


def delivery_evidence(d: dict, req: dict) -> dict:
    as_of = req["as_of"]
    ev = {"delivery": d, "primary": None, "funnel": {}, "secondary": None,
          "future_reports": [], "ab": [], "segments": []}
    by_event: dict = defaultdict(list)
    for r in data.outcome_reports(d["delivery_id"]):
        by_event[(r["event"], r["stage"])].append(r)
    for (event, stage), recs in by_event.items():
        latest, future = _latest(recs, as_of)
        for f in future:
            ev["future_reports"].append({"source_id": f["report_id"], "event": event,
                                         "reported_on": f["reported_on"], "count": f["count"]})
        if event == req["success_event"] and stage == "outcome":
            if latest is None:
                ev["primary"] = {"status": "unavailable", "count": None, "source_id": None}
            elif latest["count"] is None:
                ev["primary"] = {"status": "pending", "count": None, "source_id": latest["report_id"],
                                 "settles_on": latest["settles_on"],
                                 "definition": latest["measurement_definition"]}
            else:
                ev["primary"] = {"status": "confirmed", "count": latest["count"],
                                 "source_id": latest["report_id"], "reported_on": latest["reported_on"],
                                 "definition": latest["measurement_definition"],
                                 "snapshots": len([r for r in recs if _visible(r, as_of)])}
        elif latest is not None:
            ev["funnel"][event] = {"stage": stage, "count": latest["count"], "source_id": latest["report_id"],
                                   "definition": latest["measurement_definition"],
                                   "settles_on": latest["settles_on"]}
    if ev["primary"] is None:
        ev["primary"] = {"status": "unavailable", "count": None, "source_id": None}

    secs = [r for r in data.secondary_reports(d["delivery_id"]) if r["metric"] == req["secondary_metric"]]
    latest, future = _latest(secs, as_of)
    for f in future:
        ev["future_reports"].append({"source_id": f["report_id"], "event": f["metric"],
                                     "reported_on": f["reported_on"], "numerator": f["numerator"],
                                     "denominator": f["denominator"]})
    if latest is None:
        ev["secondary"] = {"status": "unavailable", "value": None, "source_id": None}
    elif latest["numerator"] is None:
        ev["secondary"] = {"status": "pending", "value": None, "source_id": latest["report_id"],
                           "denominator": latest["denominator"], "settles_on": latest["settles_on"],
                           "window_days": latest["window_days"]}
    elif not latest["denominator"]:
        ev["secondary"] = {"status": "unavailable", "value": None, "source_id": latest["report_id"],
                           "numerator": latest["numerator"], "denominator": latest["denominator"]}
    else:
        ev["secondary"] = {"status": "confirmed", "value": _pct(latest["numerator"], latest["denominator"]),
                           "numerator": latest["numerator"], "denominator": latest["denominator"],
                           "window_days": latest["window_days"], "source_id": latest["report_id"],
                           "reported_on": latest["reported_on"]}
    ev["ab"] = [r for r in data.ab_rows_for_delivery(d["delivery_id"]) if _visible(r, as_of)]
    ev["segments"] = [s for s in data.video_segments(d["delivery_id"]) if _visible(s, as_of)]
    return ev


def ad_limits_visible(scope_id: str, as_of: str) -> dict:
    """Latest visible ad-specific limit per ad in a scope."""
    out: dict = {}
    for l in data.ad_limits_for_scope(scope_id):
        if not (_visible(l, as_of) and _visible(l, as_of, "effective_on")):
            continue
        cur = out.get(l["ad_id"])
        if cur is None or (l["effective_on"], l["reported_on"], l["limit_id"]) > (
                cur["effective_on"], cur["reported_on"], cur["limit_id"]):
            out[l["ad_id"]] = l
    return out


def build_pack(req: dict) -> dict:
    """Tool: retrieve everything relevant to a request, filtered at its cutoff."""
    as_of = req["as_of"]
    pack = {"request": req, "brief": data.get_brief(req["campaign_id"]), "scopes": [],
            "ads": {}, "comparisons": {}, "hidden_ad_limits": []}
    for s in sorted(data.scopes_for_case(req["case_id"]), key=lambda s: s["scope_id"]):
        sc = {"scope": s, "deliveries": [], "ad_limits": ad_limits_visible(s["scope_id"], as_of),
              "ad_limits_all": [l for l in data.ad_limits_for_scope(s["scope_id"])
                                if _visible(l, as_of) and _visible(l, as_of, "effective_on")]}
        for l in data.ad_limits_for_scope(s["scope_id"]):
            if not (_visible(l, as_of) and _visible(l, as_of, "effective_on")):
                pack["hidden_ad_limits"].append(l["limit_id"])
        for d in sorted(data.deliveries_for_scope(s["scope_id"]), key=lambda d: d["delivery_id"]):
            de = delivery_evidence(d, req)
            sc["deliveries"].append(de)
            if d["ad_id"] not in pack["ads"]:
                pack["ads"][d["ad_id"]] = data.get_ad(d["ad_id"])
            for r in de["ab"]:
                pack["comparisons"].setdefault(r["comparison_id"], None)
        pack["scopes"].append(sc)
    # reference / peer evidence: deliveries named in the request + the campaign's peer ads
    import re as _re
    ref_ids = set(_re.findall(r"delivery_\d+", req.get("question") or ""))
    peer_ads = {a["ad_id"] for a in data.ads_for_campaign(req["campaign_id"]) if a["ad_source"] == "peer"}
    in_pack = {de["delivery"]["delivery_id"] for sc in pack["scopes"] for de in sc["deliveries"]}
    pack["references"] = []
    for d in data.table("delivery_report"):
        if d["delivery_id"] in in_pack:
            continue
        if d["delivery_id"] in ref_ids or (d["ad_id"] in peer_ads and d["delivery_date"] <= as_of):
            scope = data.get_scope(d["scope_id"]) or {}
            if d["delivery_id"] not in ref_ids and scope.get("case_id") not in (None, req["case_id"]):
                continue
            reports = []
            for r in data.outcome_reports(d["delivery_id"]):
                if _visible(r, as_of):
                    reports.append({k: r[k] for k in ("report_id", "event", "stage", "count", "reported_on", "measurement_definition")})
            secs = [{k: r[k] for k in ("report_id", "metric", "numerator", "denominator", "window_days", "reported_on")}
                    for r in data.secondary_reports(d["delivery_id"]) if _visible(r, as_of)]
            ad = data.get_ad(d["ad_id"]) or {}
            pack["ads"].setdefault(d["ad_id"], ad)
            pack["references"].append({
                "delivery": d, "named_in_request": d["delivery_id"] in ref_ids,
                "scope": {k: scope.get(k) for k in ("scope_id", "case_id", "country", "region", "audience", "platform",
                                                    "os", "language", "age_band", "eligible")},
                "ad_source": ad.get("ad_source"), "brand": ad.get("brand"),
                "same_success_event": any(r["event"] == req["success_event"] for r in reports),
                "reports": reports, "secondary": secs})
    for cid in list(pack["comparisons"]):
        rows = [r for r in data.ab_comparison(cid) if _visible(r, as_of)]
        pack["comparisons"][cid] = rows
    return pack


def pair_metrics(pack: dict) -> list[dict]:
    """Aggregate deliveries into (ad, scope) rows with primary/secondary metrics."""
    req = pack["request"]
    op, limit = req["secondary_operator"], req["secondary_limit_pct"]
    rows = []
    for sc in pack["scopes"]:
        groups: dict = defaultdict(list)
        for de in sc["deliveries"]:
            groups[de["delivery"]["ad_id"]].append(de)
        for ad_id, des in groups.items():
            spend = round(sum(de["delivery"]["spend_usd"] for de in des), 2)
            pstat = [de["primary"]["status"] for de in des]
            sstat = [de["secondary"]["status"] for de in des]
            outcomes = sum(de["primary"]["count"] or 0 for de in des) if all(s == "confirmed" for s in pstat) else None
            p_status = "confirmed" if all(s == "confirmed" for s in pstat) else (
                "pending" if "pending" in pstat else "unavailable")
            if all(s == "confirmed" for s in sstat):
                num = sum(de["secondary"]["numerator"] for de in des)
                den = sum(de["secondary"]["denominator"] for de in des)
                s_val, s_status = _pct(num, den), "confirmed"
            else:
                num = den = None
                s_val = None
                s_status = "pending" if "pending" in sstat else "unavailable"
            ad = pack["ads"].get(ad_id) or {}
            rows.append({
                "ad_id": ad_id, "scope_id": sc["scope"]["scope_id"], "scope": sc["scope"],
                "ad_source": ad.get("ad_source"),
                "delivery_ids": [de["delivery"]["delivery_id"] for de in des],
                "spend_usd": spend, "outcomes": outcomes, "primary_status": p_status,
                "cpa": round(spend / outcomes, 2) if outcomes else None,
                "secondary_value": s_val, "secondary_status": s_status,
                "secondary_num": num, "secondary_den": den,
                "meets_limit": meets(s_val, op, limit) if s_status == "confirmed" else None,
                "primary_sources": [de["primary"]["source_id"] for de in des],
                "secondary_sources": [de["secondary"]["source_id"] for de in des],
                "secondary_settles_on": max((de["secondary"].get("settles_on") or "" for de in des), default="") or None,
                "primary_settles_on": max((de["primary"].get("settles_on") or "" for de in des), default="") or None,
                "ad_limit": sc["ad_limits"].get(ad_id),
                "visible_limits": [l for l in sc["ad_limits_all"] if l["ad_id"] == ad_id],
                "clicks": sum(de["delivery"]["clicks"] for de in des),
                "impressions": sum(de["delivery"]["impressions"] for de in des),
                "funnel": {k: v for de in des for k, v in de["funnel"].items()},
            })
    return rows
