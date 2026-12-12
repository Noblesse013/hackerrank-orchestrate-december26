"""Step 1 of the pipeline: describe every creative once with the vision model (cached).

Usage: python code/index_media.py [--max-calls N]
Folders are packed into shared calls (<= ~9 images per call) to respect free-tier quotas.
"""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent import data, media, llm


def n_parts(mp: str) -> int:
    p = data.media_abspath(mp)
    if p is None:
        return 0
    info = media.probe(p)
    return 1 if info["kind"] == "image" else -(-int(info["duration_s"] + 1) // media.MAX_TILES_PER_SHEET)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-calls", type=int, default=999)
    args = ap.parse_args()
    groups, cur, size = [], [], 0
    for folder, paths in sorted(media.all_campaign_media().items()):
        todo = [m for m in paths if (media.describe(m) or {}).get("description") is None]
        if not todo:
            continue
        k = sum(n_parts(m) for m in todo)
        if cur and size + k > 5:
            groups.append(cur); cur, size = [], 0
        cur += todo; size += k
    if cur:
        groups.append(cur)
    print(f"{len(groups)} vision calls needed")
    for i, g in enumerate(groups[:args.max_calls]):
        res = media.index_folder(f"group{i}", g, run_id="media_index")
        ok = sum(1 for v in res.values() if v.get("description"))
        print(f"group {i}: {ok}/{len(g)} described", flush=True)
        if llm.session_stats()["quota_exhausted"]:
            print("free-model daily quota exhausted; rerun later to resume"); break
    print(llm.session_stats())


if __name__ == "__main__":
    main()
