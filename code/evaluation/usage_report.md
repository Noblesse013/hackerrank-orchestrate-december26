# Token usage and cost report

Runs included: dev, dev-samples, final, media_index (every logged model call for this submission).
Requests in the run: 500.

## Providers and models

| Provider | Model | Live calls | Failed/unparsed | Input tokens | Output tokens | of which hidden reasoning | Cost (USD) |
|---|---|---:|---:|---:|---:|---:|---:|
| OpenRouter | `google/gemma-4-31b-it:free` | 1 | 0 | 2,227 | 2,510 | 0 | 0.0000 |
| OpenRouter | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | 0 | 65,398 | 4,386 | 0 | 0.0000 |
| OpenRouter | `nvidia/nemotron-3.5-super-vl:free` | 31 | 7 | 328,695 | 130,347 | 43,216 | 0.0000 |

## By pipeline step

| Step | Live calls | Input tokens | Output tokens | Cost (USD) |
|---|---:|---:|---:|---:|
| interpret | 5 | 15,033 | 18,243 | 0.0000 |
| media_index | 23 | 92,804 | 99,921 | 0.0000 |
| write | 5 | 288,483 | 19,079 | 0.0000 |

## Totals

- Model calls (live): 33; cached replays: 0 (no tokens billed)
- Input tokens: 396,320; output tokens: 137,243; total tokens: 533,563
- Average tokens per request: 1,067.1 (input 792.6, output 274.5)
- Estimated total cost: $0.0000; estimated cost per request: $0.000000
- All models used are OpenRouter `:free` variants (provider-reported cost $0.00).

## Notes

- Calls are batched: one interpretation call and one writing call cover up to 20 requests, one vision call covers the creative checks of a batch, and creatives are described once and cached.
- Numbers (metrics, allocations, test costs) are computed deterministically; the model reads text, inspects creatives and writes narrative, so re-running with the cache reproduces the CSV exactly.
- Free models can rate-limit; failed or unparseable calls are listed above and the affected fields fall back to evidence-based templates (recorded per case in the traces).
- Scored run `final` (wrote output.csv) made 0 live model calls: because of the OpenRouter free-tier daily request cap, it ran with --no-model, so request/limit-note reading used the rule readers, creative checks used the VLM-generated media index (run `media_index`) with lexical matching, and rationales came from evidence templates.
- Runs `dev` and `dev-samples` were prompt-validation runs on the sample requests; they are included so the totals cover all model usage.
