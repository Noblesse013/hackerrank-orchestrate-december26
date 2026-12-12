# Campaign budget agent

An agent that decides, for each marketing request, which ads to fund, in which eligible
placement, and with how much of the client's remaining budget. It can also recommend a
creative edit or an A/B test and explain what would change the plan. An independent
evaluator re-derives the facts and reviews every case.

## Setup

```bash
python -m pip install -r code/requirements.txt          # Python 3.10+: opencv-python, pillow
cp code/.env.example code/.env                           # or put .env at the repo root
# set OPENROUTER_API_KEY; only models ending in ":free" are ever called
```

## Reproduce `output.csv`

From the repository root:

```bash
python code/index_media.py        # once: describe every creative with the vision model (cached)
python code/main.py               # all 500 requests -> ./output.csv, traces -> code/traces/
python code/evaluation/main.py --judge 25              # -> code/evaluation/evaluation.md
python code/evaluation/usage_report.py --runs media_index,<run-id printed by main.py>
```

Every model response is cached in `code/cache/llm/` keyed on the exact prompt, so a rerun
with the cache reproduces the CSV byte for byte at no cost. `--no-model` runs the same
pipeline with the deterministic fallbacks only. `--cases case_1,case_2` runs a subset.
Samples: `python code/main.py --requests dataset/sample_marketing_requests.csv --out code/cache/sample.csv`
then `python code/evaluation/main.py --output code/cache/sample.csv --requests dataset/sample_marketing_requests.csv --gold dataset/sample_output.csv`.

### How the submitted `output.csv` was produced

The submitted file came from `python code/main.py --no-model --run-id final` (500 requests, 0 live model calls).
The OpenRouter free tier allows about 50 requests a day, and in trials the live interpreter sometimes put the
outcome-counting rule where a creative requirement belongs; that is now validated (`interpret.is_creative_requirement`).
In the submitted run, request and limit-note text was read by the rule readers, and creative checks used the
VLM-generated media index (`cache/media/`, run `media_index`). Rationales came from evidence templates.
Results: 37/37 sample allocations match `sample_output.csv`, and the evaluator gives PASS 453 / WARN 47 / FAIL 0.
To use the models for every phase once quota is available, run without `--no-model`.

## How the agent works

`code/agent/run.py` runs batched phases. Up to 20 requests share one model call per phase.

| Phase | Module | What happens |
|---|---|---|
| Retrieve | `data.py`, `evidence.py` | Tools return the brief, the case's scopes, deliveries (joined to the ad catalog on `ad_id`), outcome and secondary reports, ad-specific notes, comparisons, video segments, and any delivery named in the request or peer ad. Only records with `reported_on`/`effective_on` ≤ `as_of` are visible. For each delivery and metric, the latest visible snapshot wins, because signed reviews replace cumulative ones. Later reports are kept aside as "future" to explain what is still pending. |
| Interpret | `interpret.py` | Two readers, a pattern reader and the LLM, turn the request and the limit notes into constraints: shared caps, minimum outcome counts, per-ad contribution terms, block or reservation booking, priced tests, creative requirements, and conditional test rules. Each limit note is classified (spend cap / block quote / finance terms / creative requirement / superseded / not approved). The model's answer is validated: ids must exist and every number must occur in the source text. Disagreements are written to the trace. |
| Inspect | `media.py`, `creative.py` | Videos become timestamped contact sheets (1 frame/s); the vision model returns a scene timeline and on-screen text for every creative once, and the result is cached. When a placement approval or signed handoff demands something visible, the agent rebuilds the **played window** from the segment report (timestamps from the start of the original video). It applies deterministic checks (window longer than a sold N-second slot; video demanded but the ad has none) and asks the vision model to judge the requirement on a fine-grained sheet of that window. The verdict cites a timestamp, image detail or copy line. |
| Plan | `planner.py` | Funds only client ads in eligible scopes with room, with a confirmed qualifying result (and any minimum count) and a **confirmed** secondary metric that meets the limit; pending or unavailable means the limit cannot be established, so the pair is not funded. Spend is bounded by the scope cap (NULL = no scope cap), the governing ad note (latest active one), shared caps and the budget. Candidates fill greedily by the client's objective: cost per outcome, net value per dollar (stated unit value or signed contribution, minus incentive) or outcomes per dollar. Block and reservation requests book at most one full quote, with outcomes projected as ⌊price × historical outcomes ÷ historical spend⌋. Money that the evidence doesn't support stays unallocated. |
| Analyze | `analysis.py` | Decision metrics for every eligible client pair, both arms of each completed comparison (spend, outcomes, cost per outcome, secondary counts, pass/fail, pending), CTA clicks per 100 playbacks per video segment, test cost vs the balance left after rollout, and citations. |
| Write | `writer.py` | The LLM drafts the rationale, creative recommendations, comparison findings and proposed test designs from the computed facts. Validation drops unknown ids and unsupported test costs; numbers and feasibility flags always come from the analysis. Templates fill anything missing. |

### How comparisons are used
A completed comparison is reported with its recorded `comparison_id` and arm ids. The finding gives both
arms' primary and secondary results and which arm met the limit. The agent credits a single
element only when the comparison isolated it; when several things changed, the result applies to the
full ads. When more evidence would change the decision, the agent proposes a test with named arms,
the single varied element, what stays fixed, and a switching rule on the primary metric with the
secondary limit. When the request prices a test, the proposal carries `estimated_cost_usd` (both arms
plus fees), `available_for_test_usd` (budget left after the rollout) and `fits_budget`. A result date
adds `fits_deadline` and timing. `unallocated_budget_usd` is always computed from rollout allocations only.

## How the evaluator reviews decisions
`code/evaluation/main.py` does not import the agent's metric code. It recomputes every pair from the raw
sqlite tables and checks each case:

* **Evidence**: the brief and all of the case's scopes were retrieved; every cited id exists and was published by `as_of`; every eligible client pair is reported.
* **Reasoning**: spend, outcomes, cost per outcome, secondary rate and `meets_limit` match the recomputation; analyzed comparisons use real ids and arms; priced tests have correct cost/balance/fit arithmetic; cited creative detail is present when requested.
* **Decision**: budget reconciliation; eligibility; scope cap; active ad note; shared caps; confirmed outcome and secondary limit for every funded pair; and a warning when money is left while a settled, passing pair still has room.
* **Gold**: on the sample requests, exact match against the worked plans (37/37 allocations).
* **Judge** (optional): a batched LLM review of grounding, question coverage and test design quality.

It writes one verdict per case (PASS / WARN / FAIL with reasons and the agent's steps) to
`evaluation/evaluation.md`. Per-case traces are in `traces/`.

## Models, cost and nondeterminism
* OpenRouter free models only (`nvidia/nemotron-3.5-super-vl:free` for text and vision, with free fallbacks). Cost is $0; see `evaluation/usage_report.md` for calls and tokens.
* Allocations, metrics, caps and test arithmetic are deterministic. Model output affects constraint reading (validated), creative requirement verdicts and wording. Temperature is 0, and the cache makes reruns identical. A fresh run without the cache can word things differently, and if a free model is unavailable the affected fields fall back to the templates or lexical matching, as recorded per case in the trace.
* The free tier allows about 50 requests per day, so the run is batched (about 2 calls per 20 requests plus vision checks) and resumable: rerunning skips anything already cached.
