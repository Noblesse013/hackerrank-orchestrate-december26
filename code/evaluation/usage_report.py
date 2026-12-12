"""Build evaluation/usage_report.md from the model-call ledger (code/cache/usage.jsonl).

Usage: python code/evaluation/usage_report.py --runs media_index,run-XXXX [--requests 500]

Every live call made through agent/llm.py is logged with model, purpose, prompt/completion
(and hidden reasoning) tokens and the provider-reported cost. Cached replays are logged with
cached=true; they cost nothing and are reported separately so the totals reflect the real
spend of producing the submitted output.csv.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
LEDGER = CODE / "cache" / "usage.jsonl"

# Free OpenRouter models are billed at $0; list price is shown for reference only.
PRICE_NOTE = "All models used are OpenRouter `:free` variants (provider-reported cost $0.00)."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", required=True, help="comma-separated run ids that produced the submission")
    ap.add_argument("--requests", type=int, default=500)
    ap.add_argument("--note", action="append", default=[], help="extra note line about this run (repeatable)")
    ap.add_argument("--out", default=str(CODE / "evaluation" / "usage_report.md"))
    args = ap.parse_args()
    runs = set(args.runs.split(","))
    rows = [json.loads(l) for l in LEDGER.read_text(encoding="utf-8").splitlines() if l.strip()]
    rows = [r for r in rows if r.get("run_id") in runs]
    live = [r for r in rows if not r.get("cached")]
    cached = [r for r in rows if r.get("cached")]
    agg = defaultdict(lambda: defaultdict(float))
    for r in live:
        for key in (("model", r["model"]), ("purpose", r["purpose"].split(":")[0])):
            a = agg[key]
            a["calls"] += 1
            a["failed"] += 1 if r.get("error") else 0
            a["prompt"] += r.get("prompt_tokens", 0) or 0
            a["completion"] += r.get("completion_tokens", 0) or 0
            a["reasoning"] += r.get("reasoning_tokens", 0) or 0
            a["cost"] += float(r.get("cost") or 0)
    tot_p = sum(r.get("prompt_tokens", 0) or 0 for r in live)
    tot_c = sum(r.get("completion_tokens", 0) or 0 for r in live)
    tot_cost = sum(float(r.get("cost") or 0) for r in live)
    n = max(1, args.requests)
    L = ["# Token usage and cost report", "",
         f"Runs included: {', '.join(sorted(runs))} (every logged model call for this submission).",
         f"Requests in the run: {args.requests}.", "",
         "## Providers and models", "",
         "| Provider | Model | Live calls | Failed/unparsed | Input tokens | Output tokens | of which hidden reasoning | Cost (USD) |",
         "|---|---|---:|---:|---:|---:|---:|---:|"]
    for (k, name), a in sorted(agg.items()):
        if k != "model":
            continue
        L.append(f"| OpenRouter | `{name}` | {int(a['calls'])} | {int(a['failed'])} | {int(a['prompt']):,} | {int(a['completion']):,} | {int(a['reasoning']):,} | {a['cost']:.4f} |")
    L += ["", "## By pipeline step", "",
          "| Step | Live calls | Input tokens | Output tokens | Cost (USD) |", "|---|---:|---:|---:|---:|"]
    for (k, name), a in sorted(agg.items()):
        if k != "purpose":
            continue
        L.append(f"| {name} | {int(a['calls'])} | {int(a['prompt']):,} | {int(a['completion']):,} | {a['cost']:.4f} |")
    L += ["", "## Totals", "",
          f"- Model calls (live): {len(live)}; cached replays: {len(cached)} (no tokens billed)",
          f"- Input tokens: {tot_p:,}; output tokens: {tot_c:,}; total tokens: {tot_p + tot_c:,}",
          f"- Average tokens per request: {(tot_p + tot_c) / n:,.1f} (input {tot_p / n:,.1f}, output {tot_c / n:,.1f})",
          f"- Estimated total cost: ${tot_cost:.4f}; estimated cost per request: ${tot_cost / n:.6f}",
          f"- {PRICE_NOTE}", "",
          "## Notes", "",
          "- Calls are batched: one interpretation call and one writing call cover up to 20 requests, one vision call "
          "covers the creative checks of a batch, and creatives are described once and cached.",
          "- Numbers (metrics, allocations, test costs) are computed deterministically; the model reads text, "
          "inspects creatives and writes narrative, so re-running with the cache reproduces the CSV exactly.",
          "- Free models can rate-limit; failed or unparseable calls are listed above and the affected fields fall "
          "back to evidence-based templates (recorded per case in the traces)."] + [f"- {x}" for x in args.note]
    Path(args.out).write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L[:20]))


if __name__ == "__main__":
    main()
