"""Read A/B test slot quotes from signed ad-limit notes and check cost, inventory and timing.

Notes give prices ("$22 for each arm", "setup is $6 once", "Standard costs $28 total"), sample needs
("needs 24 ... per arm"), inventory ("30 available per arm"), daily pace ("delivers 12 per arm per day"),
a start date and review days. Result date = start + ceil(needed / pace) delivery days + review days.
"""
import math
import re
from datetime import date, timedelta

MONTHS = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november december".split())}
WORDN = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}


def _date(text: str, year: int) -> date | None:
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
    if m:
        return date(*map(int, m.groups()))
    m = re.search(r"\b(" + "|".join(MONTHS) + r")\s+(\d{1,2})\b", text, re.I)
    if m:
        return date(year, MONTHS[m.group(1).lower()], int(m.group(2)))
    return None


def _num(pat: str, text: str):
    m = re.search(pat, text, re.I)
    return float(m.group(1)) if m else None


def _slot(text: str) -> dict | None:
    total = _num(r"costs?\s+\$(\d+(?:\.\d+)?)\s+total", text)
    per_arm = _num(r"\$(\d+(?:\.\d+)?)\s+(?:for each|per|each)\s+arm", text) or _num(r"\$(\d+(?:\.\d+)?)\s+and\s+\d+\s+available per arm", text)
    setup = _num(r"setup(?: fee)?(?: is| of)?\s+\$(\d+(?:\.\d+)?)", text) or 0
    need = _num(r"(?:needs|book|takes)\s+(\d+)\s+(?:distinct |unique |assigned |eligible )*(?:\w+\s+)?(?:per arm|recipients|people|users)", text) \
        or _num(r"needs\s+(\d+)\s+per arm", text)
    avail = _num(r"(\d+)\s+(?:approved unique users |available )per arm", text) or _num(r"with\s+(\d+)\s+available per arm", text)
    pace = _num(r"(\d+)\s+(?:assigned )?per arm (?:per|each) day", text) or _num(r"assign\s+(\d+)\s+per arm each day", text)
    if total is None and per_arm is None:
        return None
    cost = total if total is not None else per_arm * 2 + setup
    return {"estimated_cost_usd": cost, "per_arm_usd": per_arm, "setup_fee_usd": setup,
            "needed_per_arm": need, "available_per_arm": avail, "per_arm_per_day": pace}


def read_slots(notes: list[dict], year: int) -> list[dict]:
    """notes: visible, governing-order ad-limit rows for the test ad. Provisional quotes are skipped."""
    slots = []
    for n in notes:
        t = n.get("reason") or ""
        if re.search(r"provisional|too late to use|not (?:yet )?approved", t, re.I):
            continue
        if not re.search(r"\barm\b", t):
            continue
        start_m = re.search(r"(?:test slot is|clearance for the new \w+ begins|Start)\s+([^.]+)", t)
        start = _date(start_m.group(1), year) if start_m else None
        rv = re.search(r"allow (\w+) (?:more )?days? after delivery", t, re.I)
        review = None
        if rv:
            review = int(rv.group(1)) if rv.group(1).isdigit() else WORDN.get(rv.group(1).lower())
        named = re.findall(r"\b([A-Z][a-z]+) costs? \$", t)
        parts = [(nm, m.group(0)) for nm in named for m in [re.search(nm + r" costs? \$[^.]*\.", t)] if m] or [("signed slot", t)]
        for name, txt in parts:
            s = _slot(txt)
            if s:
                s.update({"slot": name, "source_id": n["limit_id"], "start_date": start, "review_days": review})
                slots.append(s)
    return slots


def evaluate(slots: list[dict], unallocated: float, deadline: date | None) -> list[dict]:
    out = []
    for s in slots:
        e = {k: v for k, v in s.items() if v is not None}
        if s["start_date"]:
            e["start_date"] = s["start_date"].isoformat()
        e["fits_budget"] = s["estimated_cost_usd"] <= unallocated + 1e-9
        if s["needed_per_arm"] and s["available_per_arm"] is not None:
            e["fits_inventory"] = s["needed_per_arm"] <= s["available_per_arm"]
        if s["start_date"] and s["needed_per_arm"] and s["per_arm_per_day"] and s["review_days"] is not None:
            days = math.ceil(s["needed_per_arm"] / s["per_arm_per_day"])
            res = s["start_date"] + timedelta(days=days + s["review_days"])
            e["delivery_days"] = days
            e["expected_result_date"] = res.isoformat()
            if deadline:
                e["fits_deadline"] = res <= deadline
        e["feasible"] = all(e.get(k, True) for k in ("fits_budget", "fits_inventory", "fits_deadline"))
        out.append(e)
    return out


def deadline_from(question: str, year: int, cons: dict) -> date | None:
    if cons.get("test_result_needed_by"):
        try:
            return date.fromisoformat(cons["test_result_needed_by"])
        except ValueError:
            pass
    mon = "(" + "|".join(MONTHS) + r")\s+(\d{1,2})\b"
    m = re.search(r"(?:\bby|review is on|readout|deadline)[^.]*?\b" + mon, question, re.I) \
        or re.search(r"\b" + mon + r"\s+(?:result |readout |review )?(?:deadline|readout|review)", question, re.I)
    return date(year, MONTHS[m.group(1).lower()], int(m.group(2))) if m else None
