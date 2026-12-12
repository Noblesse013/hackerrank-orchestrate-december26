"""Creative inspection: turn images and videos into cited, timestamped descriptions.

Videos are sampled at a fixed rate and tiled into contact sheets with the timestamp
burned into each tile, so one vision call can return a second-by-second timeline.
Images are downscaled and sent as-is. Results are cached per media file in
code/cache/media/<name>.json and reused by every case that cites the creative.

Without a model the index still records objective facts (duration, frame size,
per-second dominant colours / text-heavy frames are *not* guessed) and the case
writer says the visual detail was not inspected.
"""
from __future__ import annotations

import json
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from . import data, llm

CODE = Path(__file__).resolve().parents[1]
MEDIA_CACHE = CODE / "cache" / "media"
SHEETS = CODE / "cache" / "sheets"
STEP_S = 1.0          # one frame per second
TILE_W = 200          # tile width in the contact sheet
COLS = 5
MAX_TILES_PER_SHEET = 20


def probe(path: Path) -> dict:
    if path.suffix.lower() != ".mp4":
        with Image.open(path) as im:
            return {"kind": "image", "width": im.width, "height": im.height}
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 0
    frames = cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0
    w, h = cap.get(3), cap.get(4)
    cap.release()
    return {"kind": "video", "duration_s": round(frames / fps, 2) if fps else None,
            "fps": round(fps, 2), "width": int(w), "height": int(h)}


def _frame_at(cap, t: float):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, fr = cap.read()
    if not ok:
        return None
    return Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))


def contact_sheets(path: Path) -> list[dict]:
    """Return [{"path", "start_s", "end_s"}] sheets covering the whole video."""
    info = probe(path)
    dur = info["duration_s"] or 0
    times = []
    t = 0.0
    while t < dur - 0.05:
        times.append(round(t, 2))
        t += STEP_S
    if dur and (not times or dur - times[-1] > 0.6):
        times.append(round(max(dur - 0.1, 0), 2))
    cap = cv2.VideoCapture(str(path))
    SHEETS.mkdir(parents=True, exist_ok=True)
    out = []
    for i in range(0, len(times), MAX_TILES_PER_SHEET):
        chunk = times[i:i + MAX_TILES_PER_SHEET]
        tiles = []
        for t in chunk:
            im = _frame_at(cap, t)
            if im is None:
                continue
            im = im.resize((TILE_W, int(TILE_W * im.height / im.width)))
            d = ImageDraw.Draw(im)
            label = f"{int(t // 60):02d}:{t % 60:04.1f}"
            d.rectangle([0, 0, 62, 16], fill=(0, 0, 0))
            d.text((3, 2), label, fill=(255, 255, 0))
            tiles.append(im)
        if not tiles:
            continue
        th = max(t.height for t in tiles)
        rows = (len(tiles) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * TILE_W, rows * th), (40, 40, 40))
        for k, tile in enumerate(tiles):
            sheet.paste(tile, ((k % COLS) * TILE_W, (k // COLS) * th))
        sp = SHEETS / f"{path.stem}-{i // MAX_TILES_PER_SHEET}.jpg"
        sheet.save(sp, quality=80)
        out.append({"path": sp, "start_s": chunk[0], "end_s": chunk[-1]})
    cap.release()
    return out


def _small_image(path: Path) -> Path:
    SHEETS.mkdir(parents=True, exist_ok=True)
    sp = SHEETS / f"{path.stem}-img.jpg"
    with Image.open(path) as im:
        im = im.convert("RGB")
        im.thumbnail((768, 768))
        im.save(sp, quality=85)
    return sp


VISION_PROMPT = """You are inspecting advertising creatives for a media buyer.
For each creative below, describe only what is visible. Read on-screen text exactly.
Videos are given as contact sheets: each tile is labelled with its timestamp (MM:SS.s)
from the start of the original video, one tile per second.

Return JSON only:
{"creatives": [
  {"media_id": "<id given below>",
   "summary": "<2 sentences: subject, setting, product, message>",
   "people": "<who appears, framing such as side profile / forward-facing / close-up>",
   "product_shots": "<what product or UI is shown and how>",
   "on_screen_text": ["<exact text lines, in order>"],
   "timeline": [ {"t_start": <seconds>, "t_end": <seconds>, "scene": "<what is shown>", "text": "<on-screen text or empty>"} ]
  }
]}
For still images use a single timeline entry with t_start 0 and t_end 0.
Group consecutive tiles with the same scene into one timeline entry."""


def media_id(media_path: str) -> str:
    return Path(media_path).stem


def index_folder(folder: str, media_paths: list[str], run_id: str = "") -> dict:
    """Describe all creatives of one brand folder in one vision call (cached)."""
    MEDIA_CACHE.mkdir(parents=True, exist_ok=True)
    todo = [m for m in media_paths if not (MEDIA_CACHE / f"{media_id(m)}.json").exists()]
    results = {}
    if todo:
        content = [{"type": "text", "text": VISION_PROMPT}]
        meta = {}
        for m in todo:
            p = data.media_abspath(m)
            if p is None:
                continue
            info = probe(p)
            meta[media_id(m)] = {"media_path": m, **info}
            if info["kind"] == "video":
                sheets = contact_sheets(p)
                content.append({"type": "text", "text": f"media_id={media_id(m)} (video, {info['duration_s']}s, {len(sheets)} contact sheet(s))"})
                for sh in sheets:
                    content.append(llm.image_part(sh["path"]))
            else:
                content.append({"type": "text", "text": f"media_id={media_id(m)} (still image)"})
                content.append(llm.image_part(_small_image(p)))
        rec = llm.chat([{"role": "user", "content": content}], purpose=f"media_index:{folder}",
                       vision=True, max_tokens=14000, run_id=run_id, think=True) if meta else None
        got = {}
        if rec and isinstance(rec.get("json"), dict):
            for c in rec["json"].get("creatives", []) or []:
                if isinstance(c, dict) and c.get("media_id") in meta:
                    got[c["media_id"]] = c
        for mid, info in meta.items():
            entry = {"media_id": mid, **info, "model": rec["model"] if rec and mid in got else None,
                     "description": got.get(mid)}
            if mid in got:  # only cache successful descriptions so failures are retried
                (MEDIA_CACHE / f"{mid}.json").write_text(json.dumps(entry, ensure_ascii=False, indent=1),
                                                         encoding="utf-8")
            results[mid] = entry
    for m in media_paths:
        mid = media_id(m)
        f = MEDIA_CACHE / f"{mid}.json"
        if f.exists():
            results[mid] = json.loads(f.read_text(encoding="utf-8"))
        elif mid not in results:
            p = data.media_abspath(m)
            results[mid] = {"media_id": mid, "media_path": m, **(probe(p) if p else {}), "description": None}
    return results


def describe(media_path: str) -> dict | None:
    """Tool: cached description of one creative (None if never indexed).

    Carousels (several card files) are combined: one timeline entry per card."""
    if not media_path:
        return None
    parts = split_paths(media_path)
    if len(parts) > 1:
        cards = [describe(p) for p in parts]
        tl, texts, summ = [], [], []
        for i, c in enumerate(cards, 1):
            d = (c or {}).get("description") or {}
            tl.append({"t_start": 0, "t_end": 0, "card": i, "file": parts[i - 1],
                       "scene": d.get("summary") or "not described", "text": " / ".join(d.get("on_screen_text") or [])})
            texts += d.get("on_screen_text") or []
            if d.get("summary"):
                summ.append(f"card {i}: {d['summary']}")
        return {"media_id": media_id(parts[0]), "media_path": media_path, "kind": "carousel", "cards": len(parts),
                "description": {"summary": " ".join(summ)[:1200] or None, "on_screen_text": texts,
                                "timeline": tl} if summ else None}
    f = MEDIA_CACHE / f"{media_id(media_path)}.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    p = data.media_abspath(media_path)
    return {"media_id": media_id(media_path), "media_path": media_path,
            **(probe(p) if p else {}), "description": None}


def window_view(media_path: str, start_ms: int | None, end_ms: int | None) -> dict | None:
    """Tool: what the viewer could see inside a played window [start, end] of a video."""
    d = describe(media_path)
    if d is None:
        return None
    desc = d.get("description") or {}
    tl = desc.get("timeline") or []
    if start_ms is None or end_ms is None:
        return {"media_id": d["media_id"], "window": None, "scenes": tl, "summary": desc.get("summary")}
    s, e = start_ms / 1000, end_ms / 1000
    scenes = []
    for x in tl:
        try:
            a, b = float(x.get("t_start", 0)), float(x.get("t_end", x.get("t_start", 0)))
        except (TypeError, ValueError):
            continue
        if b + 0.5 >= s and a <= e:
            scenes.append(x)
    return {"media_id": d["media_id"], "window": [s, e], "scenes": scenes, "summary": desc.get("summary")}


def split_paths(media_path: str) -> list[str]:
    """A catalog media_path may list several carousel cards, one per line."""
    return [p.strip() for p in (media_path or "").splitlines() if p.strip()]


def all_campaign_media() -> dict:
    """{folder: [single media file,...]} for every creative in the ad catalog."""
    out: dict = {}
    for a in data.table("ads"):
        for mp in split_paths(a["media_path"]):
            folder = Path(mp).parent.name
            out.setdefault(folder, [])
            if mp not in out[folder]:
                out[folder].append(mp)
    return out
