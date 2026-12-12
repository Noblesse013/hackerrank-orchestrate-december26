"""Dev harness: compare deterministic allocations with the worked sample plans."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import data, evidence, planner

D = data.DATASET
reqs = {r["case_id"]: data.normalize_request(r) for r in data.load_requests(D / "sample_marketing_requests.csv")}
gold = {r["case_id"]: r for r in csv.DictReader(open(D / "sample_output.csv", encoding="utf-8"))}
cons_by = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
ok = 0
for cid, g in gold.items():
    req = reqs[cid]
    pack = evidence.build_pack(req)
    rows = evidence.pair_metrics(pack)
    plan = planner.allocate(rows, req, cons_by.get(cid, {}))
    mine = sorted((a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in plan["allocations"])
    theirs = sorted((a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in json.loads(g["allocations_json"]))
    match = mine == theirs
    ok += match
    if not match:
        print(f"XX {cid} budget={req['budget_usd']} mine={mine} unalloc={plan['unallocated_budget_usd']}\n   gold={theirs} unalloc={g['unallocated_budget_usd']}")
print(f"{ok}/{len(gold)} allocation matches")
