"""Dev tool: compact view of the cutoff-filtered evidence for case ids."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import data, evidence, planner

reqs = {}
for f in ("sample_marketing_requests.csv", "marketing_requests.csv"):
    for r in data.load_requests(data.DATASET / f):
        reqs[r["case_id"]] = data.normalize_request(r)
for cid in sys.argv[1:]:
    req = reqs[cid]
    print(f"##### {cid} {req['campaign_id']} as_of={req['as_of']} dl={req['decision_deadline']} ${req['budget_usd']} {req['objective']} val={req['outcome_value_usd']} inc={req['incentive_cost_usd']} {req['secondary_metric']}{req['secondary_operator']}{req['secondary_limit_pct']}")
    print("Q:", req["question"])
    pack = evidence.build_pack(req)
    for sc in pack["scopes"]:
        s = sc["scope"]
        print(f" SCOPE {s['scope_id']} elig={s['eligible']} cap={s['max_spend_usd']} {s['country']}/{s['region']} | {s['audience']} | {s['platform']}/{s['channel']} {s['device']}/{s['os']} lang={s['language']} age={s['age_band']}")
        for de in sc["deliveries"]:
            d = de["delivery"]; p = de["primary"]; sx = de["secondary"]
            print(f"   {d['delivery_id']} {d['ad_id']}({pack['ads'][d['ad_id']]['ad_source']}) {d['delivery_date']} sp={d['spend_usd']} imp={d['impressions']} clk={d['clicks']} vs={d['video_starts']} | P:{p['status']} {p['count']} {p['source_id']} {(p.get('definition') or '')[:70]} | S:{sx['status']} {sx.get('numerator')}/{sx.get('denominator')}={sx['value']} {sx['source_id']} settles={sx.get('settles_on')}")
            for k, v in de["funnel"].items(): print(f"       funnel {k}={v['count']} {v['source_id']} {(v['definition'] or '')[:90]}")
            for f in de["future_reports"]: print(f"       FUTURE {f}")
            for a in de["ab"]: print(f"       AB {a['comparison_id']} {a['arm_id']}")
            if de["segments"]: print(f"       SEGS {[(s['segment_start_ms'],s['segment_end_ms'],s['playbacks_at_start'],s['playbacks_at_end'],s['cta_clicks'],s['segment_report_id']) for s in de['segments']]}")
        for l in data.ad_limits_for_scope(s["scope_id"]):
            print(f"   LIMIT {l['limit_id']} {l['ad_id']} max={l['max_spend_usd']} cap={l['remaining_capacity']} eff={l['effective_on']} rep={l['reported_on']} | {l['reason']}")
    for cid2, rows in pack["comparisons"].items():
        for r in rows:
            print(f" AB {cid2} {r['arm_id']} {r['delivery_id']} rep={r['reported_on']}\n    assign: {r['assignment_method']}\n    changed: {r['changed_element']}\n    fixed: {r['held_fixed']}")
    print(" hidden limits:", pack["hidden_ad_limits"])
    rows = evidence.pair_metrics(pack)
    plan = planner.allocate(rows, req, {})
    print(" BASELINE:", plan["allocations"], "unalloc", plan["unallocated_budget_usd"])
    for st in plan["candidate_status"]: 
        if st['fundable'] or 'eligible' not in st['reason']: print("   ", st)
