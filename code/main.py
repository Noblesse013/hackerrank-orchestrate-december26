"""Campaign budget agent: generate output.csv for a requests file.

Usage (from the repository root):
  python code/index_media.py                    # once: describe creatives (cached)
  python code/main.py                           # scored run -> ./output.csv
  python code/main.py --requests dataset/sample_marketing_requests.csv --out code/cache/sample_output.csv
Options: --batch N (requests per model call), --no-model (deterministic fallback only),
         --cases case_01,case_02 (subset)
"""
import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent import data  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", default=str(ROOT / "dataset" / "marketing_requests.csv"))
    ap.add_argument("--out", default=str(ROOT / "output.csv"))
    ap.add_argument("--batch", type=int, default=int(os.environ.get("AGENT_BATCH", "20")))
    ap.add_argument("--no-model", action="store_true")
    ap.add_argument("--no-writer", action="store_true",
                    help="pass 1: spend model calls only on interpretation and creative checks")
    ap.add_argument("--cases", default="")
    ap.add_argument("--run-id", default=time.strftime("run-%Y%m%dT%H%M%S"))
    args = ap.parse_args()
    if args.no_model:
        os.environ["LLM_DISABLED"] = "1"
    from agent import llm, run  # import after env is set

    reqs = [data.normalize_request(r) for r in data.load_requests(args.requests)]
    if args.cases:
        keep = set(args.cases.split(","))
        reqs = [r for r in reqs if r["case_id"] in keep]
    order = {r["case_id"]: i for i, r in enumerate(reqs)}
    # campaign order keeps related requests together; chunks may span campaigns to save calls
    ordered = sorted(reqs, key=lambda r: (int(r["campaign_id"].split("_")[1]), order[r["case_id"]]))
    batches = [ordered[i:i + args.batch] for i in range(0, len(ordered), args.batch)]
    print(f"{len(reqs)} requests in {len(batches)} batches (model {'off' if not llm.enabled() else 'on'})", flush=True)
    rows = {}
    meta = {"run_id": args.run_id, "requests_file": str(args.requests), "n_requests": len(reqs),
            "batches": len(batches), "started": time.time()}
    for i, b in enumerate(batches):
        for row in run.run_batch(b, run_id=args.run_id, use_writer=not args.no_writer):
            rows[row["case_id"]] = row
        st = llm.session_stats()
        print(f"batch {i + 1}/{len(batches)} {b[0]['campaign_id']} n={len(b)} | live={st['live_calls']} "
              f"cached={st['cache_hits']} fail={st['failures']} quota_out={st['quota_exhausted']}", flush=True)
    out = sorted(rows.values(), key=lambda r: order[r["case_id"]])
    with open(args.out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=run.COLUMNS, lineterminator="\n")
        w.writeheader()
        for r in out:
            w.writerow(run.to_csv_row(r))
    meta.update(finished=time.time(), llm=llm.session_stats())
    (Path(__file__).resolve().parent / "cache").mkdir(exist_ok=True)
    (Path(__file__).resolve().parent / "cache" / f"{args.run_id}.json").write_text(json.dumps(meta, indent=1))
    print(f"wrote {len(out)} rows to {args.out}; {llm.session_stats()}")


if __name__ == "__main__":
    main()
