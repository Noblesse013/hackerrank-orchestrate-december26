"""Check creative requirements against what viewers actually saw.

Requirement sources:
  * the request ("Placement approval requires the shipped creative to use ...");
  * the governing ad-specific note (signed clearance / trafficking handoff).

For every fundable-looking (ad, scope) pair with a requirement we
  1. compute the played window from the delivery's video-segment report
     (segment timestamps are measured from the start of the original video);
  2. apply deterministic checks (window length vs a sold N-second slot, video demanded
     but the ad has no video);
  3. ask the vision model to judge the requirement on a contact sheet of the played
     window plus the exact copy/CTA, returning a cited verdict;
  4. without a model, fall back to a lexical match between the requirement and the
     copy, CTA, media name and cached media description (method recorded).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image, ImageDraw
import cv2

from . import data, llm, media

SHEETS = media.SHEETS


def played_window(row: dict, pack: dict) -> tuple[int, int] | None:
    segs = []
    for sc in pack["scopes"]:
        for de in sc["deliveries"]:
            if de["delivery"]["delivery_id"] in row["delivery_ids"]:
                segs += de["segments"]
    if not segs:
        return None
    return (min(s["segment_start_ms"] for s in segs), max(s["segment_end_ms"] for s in segs))


def fmt_ts(ms: float) -> str:
    s = ms / 1000
    return f"{int(s // 60):02d}:{s % 60:04.1f}"


def window_sheet(media_path: str, start_ms: int, end_ms: int) -> Path | None:
    p = data.media_abspath(media_path)
    if p is None or p.suffix.lower() != ".mp4":
        return None
    SHEETS.mkdir(parents=True, exist_ok=True)
    out = SHEETS / f"{p.stem}-w{start_ms}-{end_ms}.jpg"
    if out.exists():
        return out
    n = max(2, min(8, int((end_ms - start_ms) / 500) + 1))
    times = [start_ms + i * (end_ms - start_ms - 50) / (n - 1) for i in range(n)]
    cap = cv2.VideoCapture(str(p))
    tiles = []
    for t in times:
        cap.set(cv2.CAP_PROP_POS_MSEC, t)
        ok, fr = cap.read()
        if not ok:
            continue
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
        im = im.resize((240, int(240 * im.height / im.width)))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 70, 16], fill=(0, 0, 0))
        d.text((3, 2), fmt_ts(t), fill=(255, 255, 0))
        tiles.append(im)
    cap.release()
    if not tiles:
        return None
    cols = 4
    th = max(t.height for t in tiles)
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 240, rows * th), (40, 40, 40))
    for k, t in enumerate(tiles):
        sheet.paste(t, ((k % cols) * 240, (k // cols) * th))
    sheet.save(out, quality=80)
    return out


def requirements_for(row: dict, cons: dict) -> list[dict]:
    out = []
    if cons.get("creative_requirement"):
        out.append({"source": "request", "text": cons["creative_requirement"]})
    g = row.get("governing_limit") or {}
    note = g.get("note") or {}
    if note.get("creative_requirement") and g.get("kind") == "creative_requirement":
        out.append({"source": g["limit_id"], "text": g.get("reason") or note["creative_requirement"],
                    "max_video_seconds": note.get("max_video_seconds")})
    return out


_STOP = set("the a an and or of to in on for with is are be must only if this that it its as at by from "
            "use used shows show visible viewers see can cannot not any all both placement slot creative "
            "requires require required approval approved current next shipped".split())


def _tokens(s: str) -> set:
    return {w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if w not in _STOP and len(w) > 2}


def lexical_score(req_text: str, ad: dict, desc: dict | None, window: dict | None) -> float:
    blob = " ".join([ad.get("ad_copy") or "", ad.get("cta") or "", Path(ad.get("media_path") or "").stem.replace("-", " ")])
    if window:
        blob += " " + json.dumps(window.get("scenes") or [])
    elif desc and desc.get("description"):
        blob += " " + json.dumps(desc["description"])
    rt = _tokens(req_text)
    return len(rt & _tokens(blob)) / max(1, len(rt))


CHECK_PROMPT = """You verify whether ad creatives meet a placement requirement, using only what is
shown. Each item lists the requirement, the ad copy and CTA, the media type, and (for video)
the window that actually played, measured from the start of the original video, with a contact
sheet of frames from that window (timestamps burned in). Judge the creative as served.
Return JSON only:
{"checks": [{"item_id": "<id>", "satisfied": true|false|null,
  "evidence": "<the exact timestamp range, image detail, or copy line that decides it>",
  "reason": "<one sentence>"}]}
Use null only if the evidence shown cannot decide it."""


def prepare(pack: dict, rows: list[dict], cons: dict) -> tuple[list[dict], list[tuple]]:
    """Attach `requirement_checks` to rows; return (records, items needing a model verdict)."""
    items, records = [], []
    for row in rows:
        if row["ad_source"] != "campaign" or not row["scope"]["eligible"]:
            continue
        reqs = requirements_for(row, cons)
        if not reqs:
            continue
        ad = pack["ads"].get(row["ad_id"]) or {}
        win = played_window(row, pack)
        desc = media.describe(ad.get("media_path") or "") if ad.get("media_path") else None
        is_video = (ad.get("media_path") or "").strip().endswith(".mp4")
        wview = media.window_view(ad["media_path"], *(win or (None, None))) if desc else None
        row["requirement_checks"] = []
        for k, rq in enumerate(reqs):
            rec = {"item_id": f"{row['ad_id']}@{row['scope_id']}#{k}", "ad_id": row["ad_id"],
                   "scope_id": row["scope_id"], "requirement": rq["text"], "source": rq["source"],
                   "played_window": [fmt_ts(win[0]), fmt_ts(win[1])] if win else None,
                   "satisfied": None, "method": None, "reason": ""}
            mvs = rq.get("max_video_seconds")
            if mvs and win and (win[1] - win[0]) > mvs * 1000 + 1e-6:
                rec.update(satisfied=False, method="deterministic",
                           reason=f"played window {fmt_ts(win[0])}–{fmt_ts(win[1])} lasts "
                                  f"{(win[1]-win[0])/1000:.1f}s, longer than the sold {mvs}-second slot")
            elif re.search(r"\bvideo\b|motion|footage|in the video itself", rq["text"], re.I) and not is_video \
                    and not re.search(r"caption-only|text placement|motion inventory is paused", rq["text"], re.I):
                rec.update(satisfied=False, method="deterministic",
                           reason="requirement concerns video footage but this ad has no video attached")
            records.append(rec)
            row["requirement_checks"].append(rec)
            if rec["satisfied"] is None:
                items.append((rec, row, ad, win, wview, desc, is_video))
    return records, items


def judge(items: list[tuple], run_id: str = "") -> None:
    """One vision call for all undecided items (possibly from several cases), then fallback."""
    if not items:
        return
    content = [{"type": "text", "text": CHECK_PROMPT}]
    for rec, row, ad, win, wview, desc, is_video in items:
        lines = {"item_id": rec["item_id"], "requirement": rec["requirement"],
                 "ad_copy": ad.get("ad_copy"), "cta": ad.get("cta"),
                 "media": ("video" if is_video else "image" if ad.get("media_path") else "text only"),
                 "played_window": rec["played_window"],
                 "cached_scene_notes": (wview or {}).get("scenes") if wview else None}
        content.append({"type": "text", "text": json.dumps(lines, ensure_ascii=False)})
        if is_video and win:
            sp = window_sheet(ad["media_path"], *win)
            if sp:
                content.append(llm.image_part(sp))
        elif ad.get("media_path") and not is_video:
            for mp in media.split_paths(ad["media_path"])[:4]:  # carousel: first cards in order
                p = data.media_abspath(mp)
                if p:
                    content.append(llm.image_part(media._small_image(p)))
    res = llm.chat([{"role": "user", "content": content}], purpose="creative_check", vision=True,
                   max_tokens=12000, run_id=run_id, think=True)
    verdicts = {}
    if res and isinstance(res.get("json"), dict):
        for v in res["json"].get("checks", []) or []:
            if isinstance(v, dict) and v.get("item_id"):
                verdicts[v["item_id"]] = v
    for rec, row, ad, win, wview, desc, is_video in items:
        v = verdicts.get(rec["item_id"])
        if v and v.get("satisfied") in (True, False):
            rec.update(satisfied=v["satisfied"], method=f"vision:{res['model']}",
                       reason=v.get("reason") or "", evidence=v.get("evidence"))
    # lexical fallback for anything still undecided: best-matching ad(s) per requirement pass
    pending = [(rec, ad, desc, wview) for rec, row, ad, win, wview, desc, is_video in items if rec["satisfied"] is None]
    by_req: dict = {}
    for rec, ad, desc, wview in pending:
        by_req.setdefault((rec["item_id"].split("@")[1].split("#")[0], rec["requirement"]), []).append((rec, lexical_score(rec["requirement"], ad, desc, wview)))
    for req_text, lst in by_req.items():
        best = max(s for _, s in lst)
        for rec, s in lst:
            ok = best > 0 and s >= best - 1e-9 and (len(lst) == 1 or s > min(x for _, x in lst) or best >= 0.5)
            rec.update(satisfied=bool(ok), method="lexical",
                       reason=f"lexical match {s:.2f} with the requirement (best {best:.2f}); model verdict unavailable")
