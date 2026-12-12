"""Constraint-respecting budget allocation.

Inputs: (ad, scope) metric rows from evidence.pair_metrics, the request, and the
structured constraints produced by interpret.merge (+ creative requirement verdicts).

Funding rules (each is re-checked by the evaluator):
  * only client ads (ad_source == campaign) in eligible scopes with a positive cap;
  * the qualifying outcome must be confirmed at the cutoff (and >= any minimum count);
  * the secondary metric must be confirmed and meet the limit (pending/unavailable
    cannot establish meets_limit, so it is not funded);
  * the governing ad-specific note (latest visible, not superseded / not approved)
    caps spend; a $0 or zero-capacity note blocks the pair;
  * creative requirements (from the request or the governing note) must be met by the
    creative as served; a played window longer than a sold N-second slot fails;
  * spend per scope <= scope cap, per (ad, scope) <= ad note, per shared-cap group
    <= shared cap, total <= budget;
  * standard mode fills candidates greedily in order of the client's objective;
    single_block / single_reservation book at most one full quote.
"""
from __future__ import annotations

import math

INACTIVE = ("superseded", "not_approved")


def scope_cap(scope: dict) -> float:
    """Eligible scope spend cap; NULL means the scope sets no cap of its own."""
    v = scope.get("max_spend_usd")
    return math.inf if v is None else float(v)


def governing_limit(row: dict, cons: dict) -> dict | None:
    lims = row.get("visible_limits") or ([row["ad_limit"]] if row.get("ad_limit") else [])
    if not lims:
        return None
    notes = cons.get("limit_notes") or {}

    def kind(l):
        n = notes.get(l["limit_id"]) or {}
        rule_kind = n.get("kind") or "spend_cap"
        model_kind = n.get("kind_model")
        # lifecycle classes have explicit textual markers: the pattern reader is authoritative;
        # the model may only re-label a plain cap as a creative requirement (or back)
        if rule_kind in ("superseded", "not_approved", "block_quote", "contribution_terms"):
            return rule_kind
        if model_kind in ("spend_cap", "creative_requirement"):
            if model_kind == "creative_requirement" and not n.get("creative_requirement"):
                n["creative_requirement"] = l.get("reason")
            return model_kind
        return rule_kind

    lims = sorted(lims, key=lambda l: (l["effective_on"], l["reported_on"], l["limit_id"]))
    active = [l for l in lims if kind(l) not in INACTIVE]
    g = dict((active or lims)[-1])
    g["kind"] = kind(g)
    g["note"] = notes.get(g["limit_id"]) or {}
    return g


def value_per_outcome(row: dict, req: dict, cons: dict) -> float | None:
    per_ad = (cons.get("value_per_outcome_by_ad") or {}).get(row["ad_id"])
    inc = float(req.get("incentive_cost_usd") or 0)
    if per_ad is not None:
        return float(per_ad) - inc
    g = row.get("governing_limit") or {}
    c = (g.get("note") or {}).get("contribution_per_outcome_usd")
    if c is not None and g.get("kind") == "contribution_terms":
        return float(c) - inc
    if req.get("outcome_value_usd") is not None:
        return float(req["outcome_value_usd"]) - inc
    return None


def net_value(row: dict, req: dict, cons: dict) -> float | None:
    v = value_per_outcome(row, req, cons)
    if v is None or row["outcomes"] is None:
        return None
    return round(v * row["outcomes"] - row["spend_usd"], 2)


def projected_outcomes(row: dict, price: float) -> int | None:
    if not row["spend_usd"] or row["outcomes"] is None:
        return None
    return math.floor(price * row["outcomes"] / row["spend_usd"] + 1e-9)


def rank_key(row: dict, req: dict, cons: dict):
    """Smaller is better."""
    obj = req["objective"]
    if obj == "net_value":
        nv = net_value(row, req, cons)
        if nv is not None and row["spend_usd"]:
            return (-nv / row["spend_usd"], row["cpa"] or math.inf, row["scope_id"], row["ad_id"])
    if obj == "max_confirmed_outcomes" and row["spend_usd"]:
        return (-(row["outcomes"] or 0) / row["spend_usd"], row["scope_id"], row["ad_id"])
    cpa = row["cpa"] if row["cpa"] is not None else math.inf
    return (cpa, row["scope_id"], row["ad_id"])


def requirement_status(row: dict, cons: dict) -> tuple[bool | None, str]:
    """Combine the creative checks attached to the row (None = no requirement)."""
    checks = row.get("requirement_checks") or []
    if not checks:
        return None, ""
    failed = [c for c in checks if c.get("satisfied") is False]
    if failed:
        return False, "; ".join(c.get("reason", "creative requirement not met") for c in failed)
    unknown = [c for c in checks if c.get("satisfied") is None]
    if unknown:
        return None, "; ".join(c.get("reason", "requirement could not be verified") for c in unknown)
    return True, "; ".join(c.get("reason", "") for c in checks)


def fundable(row: dict, req: dict, cons: dict) -> tuple[bool, str]:
    s = row["scope"]
    if row["ad_source"] != "campaign":
        return False, "peer ad (benchmark only)"
    if not s["eligible"]:
        return False, "scope not eligible for this client"
    if not scope_cap(s) > 0:
        return False, "scope has no spend room ($0 cap)"
    g = row.get("governing_limit")
    if g is not None:
        if g.get("max_spend_usd") is not None and g["max_spend_usd"] <= 0:
            return False, f"{g['limit_id']} allows $0 for this ad"
        if g.get("remaining_capacity") == 0:
            return False, f"{g['limit_id']} has no remaining capacity"
    if row["primary_status"] != "confirmed":
        return False, f"qualifying outcome {row['primary_status']} at cutoff"
    if not row["outcomes"]:
        return False, "zero confirmed qualifying outcomes"
    mo = cons.get("min_confirmed_outcomes")
    if mo and row["outcomes"] < mo:
        return False, f"only {row['outcomes']} confirmed outcomes (< {mo} required)"
    if row["secondary_status"] != "confirmed":
        return False, f"secondary metric {row['secondary_status']} at cutoff"
    if not row["meets_limit"]:
        return False, (f"secondary {row['secondary_value']}% misses the "
                       f"{req['secondary_operator']} {req['secondary_limit_pct']}% limit")
    ok, why = requirement_status(row, cons)
    if ok is False:
        return False, f"creative requirement not met: {why}"
    if ok is None and why:
        return False, f"creative requirement unverified: {why}"
    if req["objective"] == "net_value":
        nv = net_value(row, req, cons)
        if nv is not None and nv <= 0:
            return False, "non-positive historical net value"
    return True, "fundable"


def _pair_cap(row: dict) -> float:
    cap = scope_cap(row["scope"])
    g = row.get("governing_limit")
    if g is not None and g.get("max_spend_usd") is not None:
        cap = min(cap, float(g["max_spend_usd"]))
    return cap


def _int(x: float):
    x = round(x, 2)
    return int(x) if float(x).is_integer() else x


def allocate(rows: list[dict], req: dict, cons: dict) -> dict:
    budget = float(req["budget_usd"] or 0)
    for r in rows:
        r["governing_limit"] = governing_limit(r, cons)
    status, cands = [], []
    for r in rows:
        ok, why = fundable(r, req, cons)
        status.append({"ad_id": r["ad_id"], "scope_id": r["scope_id"], "fundable": ok, "reason": why})
        if ok:
            cands.append(r)
    mode = cons.get("booking_mode") or "standard"
    allocs, quotes = [], []
    if mode == "fixed_options":
        return _fixed_options(rows, req, cons, status, budget)
    if mode in ("single_block", "single_reservation"):
        for r in cands:
            g = r.get("governing_limit") or {}
            price = g.get("max_spend_usd")
            if mode == "single_block" and g.get("kind") != "block_quote":
                continue
            if price is None or price <= 0 or price > budget + 1e-9 or price > scope_cap(r["scope"]) + 1e-9:
                quotes.append({"ad_id": r["ad_id"], "scope_id": r["scope_id"], "price": price, "eligible": False})
                continue
            proj = projected_outcomes(r, price)
            q = {"ad_id": r["ad_id"], "scope_id": r["scope_id"], "price": price, "projected_outcomes": proj,
                 "limit_id": g.get("limit_id"), "eligible": True}
            vpo = value_per_outcome(r, req, cons)
            if vpo is not None:
                q["value_per_outcome_net_of_incentive"] = round(vpo, 2)
                q["projected_net_value"] = round(proj * vpo - price, 2)
            quotes.append(q)
        ok_q = [q for q in quotes if q.get("eligible")]
        if req["objective"] == "net_value" or mode == "single_reservation":
            ok_q = [q for q in ok_q if (q.get("projected_net_value") or 0) > 0]
            ok_q.sort(key=lambda q: (-(q.get("projected_net_value") or 0), q["price"]))
        elif req["objective"] == "max_confirmed_outcomes":
            ok_q.sort(key=lambda q: (-(q["projected_outcomes"] or 0), q["price"]))
        else:
            ok_q.sort(key=lambda q: ((q["price"] / q["projected_outcomes"]) if q["projected_outcomes"] else math.inf, q["price"]))
        if ok_q:
            b = ok_q[0]
            allocs.append({"ad_variant_id": b["ad_id"], "scope": {"scope_id": b["scope_id"]},
                           "allocation_usd": _int(b["price"])})
        ranked = [(q["ad_id"], q["scope_id"]) for q in ok_q]
    else:
        cands.sort(key=lambda r: rank_key(r, req, cons))
        scope_left = {r["scope_id"]: scope_cap(r["scope"]) for r in cands}
        group_left = {}
        for i, sc in enumerate(cons.get("shared_caps") or []):
            group_left[i] = float(sc["cap_usd"])
        remaining = budget
        for r in cands:
            if remaining <= 0:
                break
            cap = min(scope_left[r["scope_id"]], _pair_cap(r), remaining)
            for i, sc in enumerate(cons.get("shared_caps") or []):
                if r["ad_id"] in sc["ad_ids"]:
                    cap = min(cap, group_left[i])
            amt = math.floor(cap + 1e-9)
            if amt <= 0:
                continue
            allocs.append({"ad_variant_id": r["ad_id"], "scope": {"scope_id": r["scope_id"]},
                           "allocation_usd": amt})
            scope_left[r["scope_id"]] -= amt
            remaining -= amt
            for i, sc in enumerate(cons.get("shared_caps") or []):
                if r["ad_id"] in sc["ad_ids"]:
                    group_left[i] -= amt
        ranked = [(r["ad_id"], r["scope_id"]) for r in cands]
    total = sum(a["allocation_usd"] for a in allocs)
    return {"mode": mode, "allocations": allocs,
            "unallocated_budget_usd": _int(float(req["budget_usd"] or 0) - total),
            "candidate_status": status, "ranked": ranked, "quotes": quotes}


def _fixed_options(rows, req, cons, status, budget):
    """Enumerate combinations of fixed (non-proratable) booking options."""
    import itertools
    opts = cons["fixed_options"]
    overl = {frozenset(x) for x in cons.get("option_overlaps") or []}
    lim, op = float(req["secondary_limit_pct"]), req["secondary_operator"]
    pm = cons.get("per_market_secondary_limit_pct")
    by_pair = {}
    for r in rows:
        if r["ad_source"] == "campaign" and r["scope"]["eligible"]:
            by_pair.setdefault(r["ad_id"], []).append(r)

    def scope_for(line):
        cands = by_pair.get(line["ad_id"], [])
        reg = (line.get("region") or "").lower()
        m = [r for r in cands if reg and (reg in (r["scope"]["region"] or "").lower()
                                         or (r["scope"]["region"] or "").lower() in reg)]
        return (m or cands or [None])[0]

    def ok_rate(ev, den):
        if not den:
            return True
        v = 100 * ev / den
        return v <= lim + 1e-9 if op == "<=" else v >= lim - 1e-9

    evals = []
    for k in range(1, len(opts) + 1):
        for combo in itertools.combinations(range(len(opts)), k):
            names = [opts[i]["option"] for i in combo]
            if any(frozenset((a, b)) in overl for a, b in itertools.combinations(names, 2)):
                continue
            lines = [l for i in combo for l in opts[i]["lines"]]
            spend = sum(float(l["usd"]) for l in lines)
            pair_spend, why = {}, []
            for l in lines:
                r = scope_for(l)
                if r is None:
                    why.append(f"{l['ad_id']} has no eligible scope")
                    continue
                key = (l["ad_id"], r["scope_id"])
                pair_spend[key] = pair_spend.get(key, 0) + float(l["usd"])
            scope_sp = {}
            for (ad, sid), v in pair_spend.items():
                r = next(x for x in by_pair[ad] if x["scope_id"] == sid)
                if v > _pair_cap(r) + 1e-9:
                    why.append(f"{ad}@{sid} ${v:g} exceeds its cap ${_pair_cap(r):g}")
                scope_sp[sid] = scope_sp.get(sid, 0) + v
                if scope_sp[sid] > scope_cap(r["scope"]) + 1e-9:
                    why.append(f"{sid} over scope cap")
            ev = sum(float(l.get("events") or 0) for l in lines)
            den = sum(float(l.get("denominator") or 0) for l in lines)
            if not ok_rate(ev, den):
                why.append(f"combined secondary {100 * ev / den:.2f}% misses the limit")
            if pm is not None:
                lim_save = lim
                for l in lines:
                    if l.get("denominator") and 100 * float(l.get("events") or 0) / float(l["denominator"]) > float(pm) + 1e-9:
                        why.append(f"{l['ad_id']} in {l.get('region')} misses the per-market {pm}% limit")
                lim = lim_save
            if spend > budget + 1e-9:
                why.append("over budget")
            outc = sum(float(l["outcomes"]) for l in lines)
            evals.append({"options": names, "spend": spend, "outcomes": outc,
                          "secondary_pct": round(100 * ev / den, 2) if den else None,
                          "feasible": not why, "why_not": why, "pairs": pair_spend})
    feas = sorted([e for e in evals if e["feasible"]], key=lambda e: (-e["outcomes"], e["spend"]))
    allocs = []
    if feas:
        for (ad, sid), v in feas[0]["pairs"].items():
            allocs.append({"ad_variant_id": ad, "scope": {"scope_id": sid}, "allocation_usd": _int(v)})
    total = sum(a["allocation_usd"] for a in allocs)
    return {"mode": "fixed_options", "allocations": allocs,
            "unallocated_budget_usd": _int(float(req["budget_usd"] or 0) - total),
            "candidate_status": status, "ranked": [e["options"] for e in feas],
            "quotes": [{k: v for k, v in e.items() if k != "pairs"} for e in evals]}
