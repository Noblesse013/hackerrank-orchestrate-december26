"""Turn free text (request question, ad-limit notes) into structured constraints.

Two independent readers:
  * `rule_read_*`  – a conservative pattern reader for the account phrasing we have
    seen (shared caps, minimum outcomes, contribution terms, block quotes, test prices).
  * `llm_read_batch` – the model reads several requests at once and returns the same
    schema, plus anything the patterns miss (creative requirements, closures, etc.).

`merge` validates the model's answer against the evidence (ad ids must exist in the
case, every dollar figure must literally occur in the source text) and falls back to
the pattern reader per field. Disagreements are recorded in the trace and surfaced by
the evaluator.
"""
from __future__ import annotations

import json
import re

from . import llm

MONEY = r"\$\s?([\d,]+(?:\.\d+)?)"


def _f(x: str) -> float:
    v = float(x.replace(",", ""))
    return int(v) if v.is_integer() else v


# ------------------------------------------------------------------ rule reader
def rule_read_question(q: str, as_of: str) -> dict:
    c: dict = {}
    m = re.search(r"at least (\d+) confirmed outcomes", q, re.I)
    if m:
        c["min_confirmed_outcomes"] = int(m.group(1))
    m = re.search(r"shared cap covers ((?:ad_\d+(?:,\s*| and |, and )?)+)\s*together", q, re.I)
    if m:
        ads = re.findall(r"ad_\d+", m.group(1))
        caps = re.findall(r"shared cap published and effective on (\d{4}-\d\d-\d\d) (?:was|is) " + MONEY, q, re.I)
        vis = sorted((d, _f(v)) for d, v in caps if d <= as_of)
        if vis:
            c["shared_caps"] = [{"ad_ids": ads, "cap_usd": vis[-1][1], "effective_on": vis[-1][0]}]
    m = re.search(r"contribution terms published and effective on (\d{4}-\d\d-\d\d) are " + MONEY +
                  r" per qualifying \w+ for (ad_\d+) and " + MONEY + r" for (ad_\d+)", q, re.I)
    if m and m.group(1) <= as_of:
        c["value_per_outcome_by_ad"] = {m.group(3): _f(m.group(2)), m.group(5): _f(m.group(4))}
    if re.search(r"at most one complete block|no partial blocks", q, re.I):
        c["booking_mode"] = "single_block"
    if re.search(r"full-budget alternatives|use at most one", q, re.I):
        c["booking_mode"] = "single_reservation"
    if re.search(r"round(?:ing)? (?:the projected count )?down", q, re.I):
        c["projection"] = "floor(price * historical outcomes / historical spend)"
    m = re.search(r"at least " + MONEY + r" of media per arm", q, re.I)
    if m:
        t = {"per_arm_usd": _f(m.group(1)), "arms": 2, "setup_fee_usd": 0}
        m2 = re.search(r"one-time " + MONEY + r" setup fee", q, re.I)
        if m2:
            t["setup_fee_usd"] = _f(m2.group(1))
        c["test_pricing"] = t
    m = re.search(MONEY + r" of media for each arm", q, re.I) or re.search(MONEY + r"[- ]per[- ]arm", q, re.I)
    if m and "test_pricing" not in c:
        c["test_pricing"] = {"per_arm_usd": _f(m.group(1)), "arms": 2, "setup_fee_usd": 0}
    m = re.search(r"placement approval requires the shipped creative to use ([^.]+)\.", q, re.I)
    if m:
        c["creative_requirement"] = m.group(1).strip()
    m = re.search(r"follow-up creative test for (ad_\d+) only if the current cohort has a settled count of zero", q, re.I)
    if m:
        c["conditional_test"] = {"ad_id": m.group(1), "condition": "settled qualifying count is zero"}
    refs = re.findall(r"delivery_\d+", q)
    if refs:
        c["reference_delivery_ids"] = refs
    m = re.search(r"assess a separate test slot in ([^.]+?) using the balance", q, re.I)
    if m:
        c["test_market"] = m.group(1).strip()
    return c


LIMIT_RULES = [
    ("not_approved", r"not approved|too late to use|after this report becomes visible|next booking proposal"),
    ("superseded", r"supersede|provisional|preliminary|earlier|unsigned|initial (?:order|request)|first quote|working draft|mock-up initially"),
    ("block_quote", r"indivisible booking|full block price|no partial placement"),
    ("contribution_terms", r"contribution is \$"),
    ("creative_requirement", r"requires?|must|needs|only if viewers|cleared only if|keep the app|show a working|reserve only"),
]


_VISUAL_CR = re.compile(r"on[- ]screen|visible|legible|readable|footage|caption|opening (?:frame|shot|scene|seconds?)|"
                        r"title card|frame|shot\b|artwork|render|button|swatch|presenter|talent|logo|overlay|"
                        r"supers?\b|show(?:s|ing)? (?:the|a)|display", re.I)
_COUNTING = re.compile(r"^\s*(?:count|credit|judge|only (?:confirmed|eligible)|one \w+ per|each eligible)", re.I)


def is_creative_requirement(text: str) -> bool:
    """A requirement on what the shipped creative shows, not the outcome-counting rule."""
    return bool(_VISUAL_CR.search(text)) and not _COUNTING.search(text)


def rule_read_limit(reason: str) -> dict:
    r = reason or ""
    out = {"kind": "spend_cap"}
    for kind, pat in LIMIT_RULES:
        if re.search(pat, r, re.I):
            out["kind"] = kind
            break
    m = re.search(r"contribution is " + MONEY, r, re.I)
    if m:
        out["contribution_per_outcome_usd"] = _f(m.group(1))
        if out["kind"] not in ("not_approved", "superseded"):
            out["kind"] = "contribution_terms"
    if re.search(r"indivisible|no partial", r, re.I) and out["kind"] not in ("not_approved", "superseded"):
        out["kind"] = "block_quote"
    visual = re.search(r"visible|on screen|legible|readable|footage|video|image|photo|caption|opening|"
                       r"introduc|shown|show a|showing|frame|shot|render|artwork|cut\b|title card|profile|view|"
                       r"wording|button|copy\b|graphic|sign\b|card|gallery|silent|talent|presenter|swatch|still", r, re.I)
    demand = re.search(r"requires?|must|only if|needs?\b|reserve only|\bkeep\b|\bshow\b|\buse the\b|start on|"
                       r"cleared (?:o|f)|signed off|reserved for|cleared render|trafficking handoff|cross-check|"
                       r"inventory confirmed|inventory is signed|is cleared", r, re.I)
    if visual and demand and out["kind"] not in ("not_approved", "superseded"):
        out["creative_requirement"] = r
        if out["kind"] == "spend_cap":
            out["kind"] = "creative_requirement"
    elif out["kind"] == "creative_requirement":
        out["kind"] = "spend_cap"
    m = re.search(r"maximum (\d+)-second video slot", r, re.I)
    if m:
        out["max_video_seconds"] = int(m.group(1))
    return out


# ------------------------------------------------------------------ model reader
SCHEMA = """{"cases": [{"case_id": "...", "intent": "<max 15 words>",
  ...only the keys below that apply, omit every key that is null/empty...
  "min_confirmed_outcomes": <int>,
  "shared_caps": [{"ad_ids": ["ad_.."], "cap_usd": <number>, "effective_on": "YYYY-MM-DD"}],
  "value_per_outcome_by_ad": {"ad_..": <usd>},
  "booking_mode": "single_block" | "single_reservation",
  "test_pricing": {"per_arm_usd": <n>, "arms": 2, "setup_fee_usd": <n>},
  "test_market": "<market>", "test_result_needed_by": "YYYY-MM-DD",
  "creative_requirement": "<what the shipped creative must show/say>",
  "conditional_test": {"ad_id": "ad_..", "condition": "..."},
  "limit_kinds": {"<limit_id>": "spend_cap|creative_requirement"},
  "fixed_options": [{"option": "<short name>", "lines": [{"ad_id": "ad_..", "region": "<market>",
      "usd": <spend>, "outcomes": <projected qualifying outcomes>, "denominator": <installs/orders reviewed>,
      "events": <projected secondary events>}]}],
  "option_overlaps": [["<option>", "<option>"]],
  "per_market_secondary_limit_pct": <number>
}]}"""

PROMPT = """You extract booking constraints for a media-buying agent. Read each request and the
ad-limit notes listed with it (all visible at its cutoff, as_of). Use only facts stated in the text.
- A shared cap or contribution term counts only if effective on or before as_of; if several, the latest.
- "Book at most one complete block ... No partial blocks" => booking_mode single_block;
  "full-budget alternatives ... use at most one" => single_reservation; otherwise omit booking_mode.
- creative_requirement: only when the request says what the shipped creative must visibly use/show
  (e.g. "placement approval requires the creative to show X"). NEVER the outcome counting rule
  ("Count each ...", "Credit one ...").
- limit_kinds: for each listed note, "creative_requirement" if it demands something visible or written
  in the creative (a shot, text on screen, caption, CTA, cut), else "spend_cap".
- fixed_options: only when the request offers fixed booking options that cannot be prorated; one
  entry per option with one line per ad/market it buys; list pairs that overlap (cannot both be bought).
  per_market_secondary_limit_pct only if the request sets a limit for every funded market separately.
- Never invent numbers. Omit keys that do not apply. Keep it short.
Return JSON only, matching:
""" + SCHEMA


def llm_read_batch(items: list[dict], run_id: str = "") -> dict:
    """items: [{case_id, as_of, question, limits:[{limit_id, ad_id, effective_on, max_spend_usd, reason}]}]"""
    if not items:
        return {}
    # only notes the pattern reader cannot settle; identical note texts are sent once
    seen = set()
    slim = []
    for it in items:
        lim = []
        for l in it["limits"]:
            if rule_read_limit(l["reason"])["kind"] in ("spend_cap", "creative_requirement") and l["reason"] not in seen:
                seen.add(l["reason"])
                lim.append({"limit_id": l["limit_id"], "note": l["reason"]})
        slim.append({"case_id": it["case_id"], "as_of": it["as_of"], "question": it["question"], "notes": lim})
    payload = json.dumps(slim, ensure_ascii=False, separators=(",", ":"))
    rec = llm.chat([{"role": "system", "content": PROMPT},
                    {"role": "user", "content": "Requests:\n" + payload}],
                   purpose="interpret", max_tokens=12000, run_id=run_id)
    out = {}
    if rec and isinstance(rec.get("json"), dict):
        for c in rec["json"].get("cases", []) or []:
            if isinstance(c, dict) and c.get("case_id"):
                out[c["case_id"]] = c
        for k in out:
            out[k]["_model"] = rec["model"]
            out[k]["_cached"] = rec["cached"]
        # propagate each note label to every note with the same text (notes were sent once)
        id2text = {l["limit_id"]: l["reason"] for it in items for l in it["limits"]}
        text2kind = {}
        for c in out.values():
            for lid, k in (c.get("limit_kinds") or {}).items():
                if lid in id2text and isinstance(k, str):
                    text2kind[id2text[lid]] = k
        for it in items:
            c = out.get(it["case_id"])
            if c is not None:
                lk = dict(c.get("limit_kinds") or {})
                for l in it["limits"]:
                    if l["reason"] in text2kind:
                        lk.setdefault(l["limit_id"], text2kind[l["reason"]])
                c["limit_kinds"] = lk
    return out


# ------------------------------------------------------------------ merge + validation
def _numbers_in(text: str) -> set:
    return {_f(x) for x in re.findall(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)", text or "")}


def merge(question: str, as_of: str, rule: dict, model: dict | None, case_ads: set,
          limits: list[dict]) -> tuple[dict, list[str]]:
    """Return (constraints, notes). Model fields are kept only if they validate."""
    notes = []
    cons = dict(rule)
    if not model:
        notes.append("model reading unavailable; using pattern reading only")
        cons["limit_notes"] = {l["limit_id"]: rule_read_limit(l["reason"]) for l in limits}
        cons["_source"] = "rules"
        return cons, notes
    qnums = _numbers_in(question)

    def ok_num(v):
        return isinstance(v, (int, float)) and _f(str(v)) in qnums

    # minimum outcomes
    v = model.get("min_confirmed_outcomes")
    if isinstance(v, int) and v in qnums:
        if rule.get("min_confirmed_outcomes") not in (None, v):
            notes.append(f"min outcomes disagreement rule={rule.get('min_confirmed_outcomes')} model={v}; rule kept")
        else:
            cons["min_confirmed_outcomes"] = v
    elif v is not None:
        notes.append(f"rejected model min_confirmed_outcomes={v} (not in text)")
    # shared caps
    sc = []
    for s in model.get("shared_caps") or []:
        ads = [a for a in (s.get("ad_ids") or []) if a in case_ads]
        if len(ads) >= 2 and ok_num(s.get("cap_usd")) and (s.get("effective_on") or "") <= as_of:
            sc.append({"ad_ids": ads, "cap_usd": s["cap_usd"], "effective_on": s.get("effective_on")})
        elif s:
            notes.append(f"rejected model shared cap {s}")
    if sc:
        if rule.get("shared_caps") and rule["shared_caps"][0]["cap_usd"] != sc[-1]["cap_usd"]:
            notes.append(f"shared cap disagreement rule={rule['shared_caps']} model={sc}")
        cons["shared_caps"] = [sorted(sc, key=lambda x: x.get("effective_on") or "")[-1]]
    # per-ad values from the question
    vals = {a: v for a, v in (model.get("value_per_outcome_by_ad") or {}).items()
            if a in case_ads and ok_num(v)}
    if vals and not rule.get("value_per_outcome_by_ad"):
        cons["value_per_outcome_by_ad"] = vals
    # booking mode
    bm = model.get("booking_mode")
    if bm in ("single_block", "single_reservation") and not rule.get("booking_mode"):
        notes.append(f"model booking_mode={bm} not confirmed by text; ignored")
    # test pricing
    tp = model.get("test_pricing")
    if isinstance(tp, dict) and ok_num(tp.get("per_arm_usd")) and "test_pricing" not in rule:
        cons["test_pricing"] = {"per_arm_usd": tp["per_arm_usd"], "arms": int(tp.get("arms") or 2),
                                "setup_fee_usd": tp.get("setup_fee_usd") if ok_num(tp.get("setup_fee_usd")) else 0}
    for k in ("test_market", "intent", "questions_to_answer", "excluded_regions"):
        if model.get(k) and not cons.get(k):
            cons[k] = model[k]
    cr = model.get("creative_requirement")
    if cr and not cons.get("creative_requirement"):
        if is_creative_requirement(str(cr)):
            cons["creative_requirement"] = cr
        else:
            notes.append(f"model creative_requirement rejected (counting rule or not a visible demand): {str(cr)[:80]}")
    fo = []
    for o in model.get("fixed_options") or []:
        if not isinstance(o, dict) or not o.get("lines"):
            continue
        lines = []
        for l in o["lines"]:
            if not isinstance(l, dict) or l.get("ad_id") not in case_ads:
                break
            if not all(ok_num(l.get(k)) for k in ("usd", "outcomes")):
                break
            if l.get("denominator") is not None and not ok_num(l.get("denominator")):
                break
            if l.get("events") is not None and not ok_num(l.get("events")):
                break
            lines.append({k: l.get(k) for k in ("ad_id", "region", "usd", "outcomes", "denominator", "events")})
        else:
            fo.append({"option": str(o.get("option") or f"option {len(fo) + 1}"), "lines": lines})
            continue
        notes.append(f"rejected fixed option {o.get('option')} (ids/numbers not in text)")
    if fo:
        cons["fixed_options"] = fo
        cons["option_overlaps"] = [list(map(str, x)) for x in (model.get("option_overlaps") or [])
                                   if isinstance(x, list) and len(x) == 2]
        pm = model.get("per_market_secondary_limit_pct")
        if ok_num(pm):
            cons["per_market_secondary_limit_pct"] = pm
        cons["booking_mode"] = "fixed_options"
    d = model.get("test_result_needed_by")
    if isinstance(d, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", d) and d in question:
        cons["test_result_needed_by"] = d
    ct = model.get("conditional_test")
    if isinstance(ct, dict) and ct.get("ad_id") in case_ads and not cons.get("conditional_test"):
        cons["conditional_test"] = ct
    # limit notes: model kind wins when it parses; numbers validated against the note text
    ln = {}
    by_id = {l["limit_id"]: l for l in limits}
    mnotes = {n.get("limit_id"): n for n in (model.get("limit_notes") or []) if isinstance(n, dict)}
    for lid, k in (model.get("limit_kinds") or {}).items():
        if isinstance(k, str):
            mnotes.setdefault(lid, {"limit_id": lid, "kind": k})
    for lid, l in by_id.items():
        r = rule_read_limit(l["reason"])
        m = mnotes.get(lid)
        if m and m.get("kind") in ("spend_cap", "block_quote", "contribution_terms", "creative_requirement",
                                   "superseded", "not_approved"):
            if m["kind"] != r["kind"]:
                notes.append(f"{lid}: kind rule={r['kind']} model={m['kind']}")
            r["kind_model"] = m["kind"]
            c = m.get("contribution_per_outcome_usd")
            if isinstance(c, (int, float)) and _f(str(c)) in _numbers_in(l["reason"]):
                r["contribution_per_outcome_usd"] = c
            if m.get("creative_requirement") and not r.get("creative_requirement"):
                r["creative_requirement"] = m["creative_requirement"]
        ln[lid] = r
    cons["limit_notes"] = ln
    cons["_source"] = "model+rules"
    return cons, notes
