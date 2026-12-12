"""Read-only access to the kickoff dataset.

Every function here is a "tool" the agent can call. They return plain dicts so the
results can be logged into the per-case trace and shown to a model verbatim.
Nothing in this module knows about any particular case: all filtering is driven by
the request row (case_id, campaign_id, as_of, metric names).
"""
from __future__ import annotations

import csv
import functools
import os
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATASET = Path(os.environ.get("CAMPAIGN_DATASET_DIR", ROOT / "dataset"))


def _db(name: str) -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{DATASET / name}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


@functools.lru_cache(maxsize=None)
def _table(name: str) -> tuple:
    db = f"{name}.sqlite"
    with _db(db) as con:
        return tuple(dict(r) for r in con.execute(f"SELECT * FROM {name}"))


def table(name: str) -> list[dict]:
    return [dict(r) for r in _table(name)]


# ---------------------------------------------------------------- requests
def load_requests(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _num(v):
    if v is None or v == "":
        return None
    f = float(v)
    return int(f) if f.is_integer() else f


def normalize_request(r: dict) -> dict:
    out = dict(r)
    for k in ("budget_usd", "outcome_value_usd", "incentive_cost_usd", "secondary_limit_pct"):
        out[k] = _num(r.get(k))
    return out


# ---------------------------------------------------------------- briefs
@functools.lru_cache(maxsize=None)
def _briefs() -> dict:
    out = {}
    for p in sorted((DATASET / "campaign_briefs").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        m = re.search(r"campaign_\d+", text)
        if m:
            out[m.group(0)] = {"path": f"campaign_briefs/{p.name}", "text": text}
    return out


def get_brief(campaign_id: str) -> dict | None:
    """Tool: the campaign brief (goal, audience, qualifying outcome, budget)."""
    return _briefs().get(campaign_id)


# ---------------------------------------------------------------- catalog
@functools.lru_cache(maxsize=None)
def _ads() -> dict:
    return {a["ad_id"]: a for a in _table("ads")}


def get_ad(ad_id: str) -> dict | None:
    """Tool: ad copy, CTA, media path, source (campaign or peer) and brand."""
    a = _ads().get(ad_id)
    return dict(a) if a else None


def ads_for_campaign(campaign_id: str) -> list[dict]:
    return [dict(a) for a in _ads().values() if a["campaign_id"] == campaign_id]


# ---------------------------------------------------------------- scopes
@functools.lru_cache(maxsize=None)
def _scopes() -> dict:
    return {s["scope_id"]: s for s in _table("case_scopes")}


def get_scope(scope_id: str) -> dict | None:
    s = _scopes().get(scope_id)
    return dict(s) if s else None


def scopes_for_case(case_id: str) -> list[dict]:
    """Tool: client scopes (markets/audiences/placements) attached to the case."""
    return [dict(s) for s in _scopes().values() if s["case_id"] == case_id]


# ---------------------------------------------------------------- deliveries
@functools.lru_cache(maxsize=None)
def _deliveries_by_scope() -> dict:
    out: dict = {}
    for d in _table("delivery_report"):
        out.setdefault(d["scope_id"], []).append(d)
    return out


@functools.lru_cache(maxsize=None)
def _deliveries_by_id() -> dict:
    return {d["delivery_id"]: d for d in _table("delivery_report")}


def deliveries_for_scope(scope_id: str) -> list[dict]:
    return [dict(d) for d in _deliveries_by_scope().get(scope_id, [])]


def get_delivery(delivery_id: str) -> dict | None:
    d = _deliveries_by_id().get(delivery_id)
    return dict(d) if d else None


# ---------------------------------------------------------------- reports
def _index(name: str, key: str) -> dict:
    out: dict = {}
    for r in _table(name):
        out.setdefault(r[key], []).append(r)
    return out


@functools.lru_cache(maxsize=None)
def _outcomes() -> dict:
    return _index("outcome_reports", "delivery_id")


@functools.lru_cache(maxsize=None)
def _secondaries() -> dict:
    return _index("secondary_reports", "delivery_id")


@functools.lru_cache(maxsize=None)
def _segments() -> dict:
    return _index("video_segment_metrics", "delivery_id")


def outcome_reports(delivery_id: str) -> list[dict]:
    return [dict(r) for r in _outcomes().get(delivery_id, [])]


def secondary_reports(delivery_id: str) -> list[dict]:
    return [dict(r) for r in _secondaries().get(delivery_id, [])]


def video_segments(delivery_id: str) -> list[dict]:
    return sorted((dict(r) for r in _segments().get(delivery_id, [])),
                  key=lambda r: r["segment_start_ms"])


@functools.lru_cache(maxsize=None)
def _limits_by_scope() -> dict:
    return _index("ad_limits", "scope_id")


def ad_limits_for_scope(scope_id: str) -> list[dict]:
    return [dict(r) for r in _limits_by_scope().get(scope_id, [])]


@functools.lru_cache(maxsize=None)
def _ab_by_delivery() -> dict:
    return _index("ab_tests", "delivery_id")


@functools.lru_cache(maxsize=None)
def _ab_by_comparison() -> dict:
    return _index("ab_tests", "comparison_id")


def ab_rows_for_delivery(delivery_id: str) -> list[dict]:
    return [dict(r) for r in _ab_by_delivery().get(delivery_id, [])]


def ab_comparison(comparison_id: str) -> list[dict]:
    return [dict(r) for r in _ab_by_comparison().get(comparison_id, [])]


def media_abspath(media_path: str) -> Path | None:
    if not media_path:
        return None
    media_path = media_path.strip().splitlines()[0].strip()  # carousel: first card
    p = DATASET / media_path
    return p if p.exists() else None
