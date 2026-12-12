# Evaluation report

Output: `output.csv` · Requests: `marketing_requests.csv` · Cases: 500

## Summary

- Verdicts: PASS 453 · WARN 47 · FAIL 0
- Format: OK
- Most common warnings: reasoning: request asks for a cited creative detail but no reference g (29); decision: unallocated budget while settled passing pairs have room: ad (20)

Checks per case: **Evidence** (brief/scopes retrieved, citations exist and are visible at `as_of`, eligible pairs covered), **Reasoning** (metrics recomputed independently from the raw tables, comparison ids/arms, priced-test arithmetic, cited creative detail), **Decision** (budget reconciliation, eligibility, scope cap, governing ad note, shared caps, confirmed outcome and secondary limit).

## Verdicts

### case_36 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_1379"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 20 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"value_per_outcome_by_ad": {"ad_09": 22, "ad_11": 25}} | plan (standard): ranked [['ad_09', 'scope_1379'], ['ad_11', 'scope_1379']] | write: model rationale=False creative=False

### case_37 — PASS
- Decision: [{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_655"},"allocation_usd":65},{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_656"},"allocation_usd":35}] · unallocated 30
- Verified: budget reconciles ($100 + $30 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-10-15; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_98', 'scope_655'], ['ad_97', 'scope_655'], ['ad_98', 'scope_656']] | write: model rationale=False creative=False

### case_38 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_329"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_329'], ['ad_68', 'scope_329']] | write: model rationale=False creative=False

### case_41 — PASS
- Decision: [{"ad_variant_id":"ad_147","scope":{"scope_id":"scope_140"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 22 citations, all known and visible at 2026-12-12; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_41']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_147', 'scope_140'], ['ad_21', 'scope_140']] | write: model rationale=False creative=False

### case_43 — PASS
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_333"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-03-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_41', 'scope_333'], ['ad_42', 'scope_333']] | write: model rationale=False creative=False

### case_44 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1380"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 8 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"value_per_outcome_by_ad": {"ad_50": 22, "ad_51": 25}} | plan (standard): ranked [['ad_50', 'scope_1380'], ['ad_51', 'scope_1380']] | write: model rationale=False creative=False

### case_46 — PASS
- Decision: [{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_1082"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-04-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_58', 'scope_1082'], ['ad_61', 'scope_1082']] | write: model rationale=False creative=False

### case_47 — PASS
- Decision: [{"ad_variant_id":"ad_162","scope":{"scope_id":"scope_177"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-04-10; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_47']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_162', 'scope_177'], ['ad_58', 'scope_177']] | write: model rationale=False creative=False

### case_48 — PASS
- Decision: [{"ad_variant_id":"ad_160","scope":{"scope_id":"scope_173"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-01-16; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_48']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_160', 'scope_173'], ['ad_54', 'scope_173']] | write: model rationale=False creative=False

### case_49 — PASS
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_666"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 11 citations, all known and visible at 2026-05-22; 2 metric rows match independent recomputation
- Steps: retrieve: 2/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_72', 'scope_666'], ['ad_71', 'scope_668']] | write: model rationale=False creative=False

### case_50 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_287"},"allocation_usd":47},{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_288"},"allocation_usd":68}] · unallocated 51
- Verified: budget reconciles ($115 + $51 = $166); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-27; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | inspect: ad_01 met via lexical | plan (standard): ranked [['ad_01', 'scope_287'], ['ad_05', 'scope_288']] | write: model rationale=False creative=False

### case_52 — WARN
- Decision: [] · unallocated 150
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_167@scope_191 ($150), ad_71@scope_191 ($150) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $150 = $150); retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-05-22; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_52']
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | inspect: ad_71 not met via lexical; ad_167 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_54 — PASS
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_336"},"allocation_usd":150}] · unallocated 10
- Verified: budget reconciles ($150 + $10 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-03-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_41', 'scope_336'], ['ad_42', 'scope_336']] | write: model rationale=False creative=False

### case_55 — PASS
- Decision: [{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_338"},"allocation_usd":60}] · unallocated 60
- Verified: budget reconciles ($60 + $60 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-08-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_46", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_47', 'scope_338']] | write: model rationale=False creative=False

### case_57 — PASS
- Decision: [{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_1085"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-03-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_28', 'scope_1085'], ['ad_29', 'scope_1085']] | write: model rationale=False creative=False

### case_58 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_241"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 12 citations, all known and visible at 2026-08-28; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_58']
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_131', 'scope_241']] | write: model rationale=False creative=False

### case_59 — PASS
- Decision: [{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_340"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 17 citations, all known and visible at 2026-07-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_101', 'scope_340'], ['ad_102', 'scope_340']] | write: model rationale=False creative=False

### case_60 — PASS
- Decision: [{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_343"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-23; 2 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_71', 'scope_343']] | write: model rationale=False creative=False

### case_61 — PASS
- Decision: [{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_1087"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-09-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "football-season first-app-session explainer"} | inspect: ad_63 not met via lexical; ad_64 met via lexical | plan (standard): ranked [['ad_64', 'scope_1087']] | write: model rationale=False creative=False

### case_62 — PASS
- Decision: [{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_675"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-10-07; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_136', 'scope_675']] | write: model rationale=False creative=False

### case_63 — PASS
- Decision: [{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_345"},"allocation_usd":131}] · unallocated 14
- Verified: budget reconciles ($131 + $14 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-03-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_28', 'scope_345'], ['ad_29', 'scope_345']] | write: model rationale=False creative=False

### case_64 — PASS
- Decision: [{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_1089"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "views-without-conversions creative and copy"} | inspect: ad_131 not met via lexical; ad_132 met via lexical | plan (standard): ranked [['ad_132', 'scope_1089']] | write: model rationale=False creative=False

### case_65 — PASS
- Decision: [{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_347"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-04-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_58', 'scope_347'], ['ad_61', 'scope_347']] | write: model rationale=False creative=False

### case_67 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_349"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-06-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_124', 'scope_349'], ['ad_123', 'scope_349']] | write: model rationale=False creative=False

### case_68 — WARN
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_1092"},"allocation_usd":125}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-09-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_92', 'scope_1092'], ['ad_93', 'scope_1092']] | write: model rationale=False creative=False

### case_70 — PASS
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_351"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-09-23; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_92', 'scope_351'], ['ad_93', 'scope_351']] | write: model rationale=False creative=False

### case_71 — PASS
- Decision: [{"ad_variant_id":"ad_200","scope":{"scope_id":"scope_1094"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 34 citations, all known and visible at 2026-07-16; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_71']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_200 met via lexical; ad_201 not met via lexical | plan (standard): ranked [['ad_200', 'scope_1094']] | write: model rationale=False creative=False

### case_72 — WARN
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_1097"},"allocation_usd":120}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-11-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_85', 'scope_1097'], ['ad_86', 'scope_1097']] | write: model rationale=False creative=False

### case_73 — PASS
- Decision: [{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_1100"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-10-10; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_135', 'scope_1100'], ['ad_136', 'scope_1100']] | write: model rationale=False creative=False

### case_74 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_352"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-05-05; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_127', 'scope_352'], ['ad_128', 'scope_352']] | write: model rationale=False creative=False

### case_75 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_1102"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-01-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_54 met via lexical; ad_55 not met via lexical | plan (standard): ranked [['ad_54', 'scope_1102']] | write: model rationale=False creative=False

### case_76 — PASS
- Decision: [{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_353"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_23', 'scope_353']] | write: model rationale=False creative=False

### case_77 — PASS
- Decision: [{"ad_variant_id":"ad_158","scope":{"scope_id":"scope_167"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-08-22; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_77']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_158', 'scope_167'], ['ad_46', 'scope_167']] | write: model rationale=False creative=False

### case_78 — WARN
- Decision: [{"ad_variant_id":"ad_219","scope":{"scope_id":"scope_1104"},"allocation_usd":125}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-09-25; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_78']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_219 met via lexical; ad_218 not met via lexical | plan (standard): ranked [['ad_219', 'scope_1104']] | write: model rationale=False creative=False

### case_80 — PASS
- Decision: [{"ad_variant_id":"ad_178","scope":{"scope_id":"scope_221"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-10-24; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_80']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_178', 'scope_221'], ['ad_107', 'scope_221']] | write: model rationale=False creative=False

### case_81 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_355"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-06-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_123', 'scope_355'], ['ad_124', 'scope_355']] | write: model rationale=False creative=False

### case_82 — WARN
- Decision: [{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_1381"},"allocation_usd":72},{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_1382"},"allocation_usd":38}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_136@scope_1382 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($110 + $15 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-10-06; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_135", "ad_136"], "cap_usd": 110, "effective_on": "2026-10-05"}]} | plan (standard): ranked [['ad_135', 'scope_1381'], ['ad_136', 'scope_1382']] | write: model rationale=False creative=False

### case_83 — PASS
- Decision: [{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_356"},"allocation_usd":77}] · unallocated 78
- Verified: budget reconciles ($77 + $78 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-04-22; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_75", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_76', 'scope_356']] | write: model rationale=False creative=False

### case_85 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_213"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-10-17; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_85']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_213']] | write: model rationale=False creative=False

### case_86 — PASS
- Decision: [{"ad_variant_id":"ad_208","scope":{"scope_id":"scope_1106"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-05-07; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_86']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_208 met via lexical; ad_209 not met via lexical | plan (standard): ranked [['ad_208', 'scope_1106']] | write: model rationale=False creative=False

### case_87 — PASS
- Decision: [{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_360"},"allocation_usd":65}] · unallocated 65
- Verified: budget reconciles ($65 + $65 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-06-02; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_12', 'scope_360']] | write: model rationale=False creative=False

### case_88 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_289"},"allocation_usd":81},{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_290"},"allocation_usd":68}] · unallocated 17
- Verified: budget reconciles ($149 + $17 = $166); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-27; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | inspect: ad_01 met via lexical | plan (standard): ranked [['ad_01', 'scope_289'], ['ad_05', 'scope_290']] | write: model rationale=False creative=False

### case_89 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_154"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-05-16; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_89']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_33', 'scope_154']] | write: model rationale=False creative=False

### case_90 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_683"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 22 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_683'], ['ad_11', 'scope_683']] | write: model rationale=False creative=False

### case_91 — PASS
- Decision: [{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_313"},"allocation_usd":83},{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_314"},"allocation_usd":64}] · unallocated 27
- Verified: budget reconciles ($147 + $27 = $174); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-04-07; 3 metric rows match independent recomputation; test costed at $48 vs $27 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 24, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_58', 'scope_313'], ['ad_61', 'scope_314']] | write: model rationale=False creative=False

### case_93 — WARN
- Decision: [{"ad_variant_id":"ad_215","scope":{"scope_id":"scope_1108"},"allocation_usd":155}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-11-06; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_93']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_215', 'scope_1108'], ['ad_214', 'scope_1108']] | write: model rationale=False creative=False

### case_94 — PASS
- Decision: [{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_692"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 11 citations, all known and visible at 2026-05-22; 2 metric rows match independent recomputation
- Steps: retrieve: 2/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_71', 'scope_692'], ['ad_72', 'scope_690']] | write: model rationale=False creative=False

### case_99 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_1111"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_1111'], ['ad_68', 'scope_1111']] | write: model rationale=False creative=False

### case_100 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_1383"},"allocation_usd":95},{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_1384"},"allocation_usd":65}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-05-05; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_127', 'scope_1383'], ['ad_128', 'scope_1384']] | write: model rationale=False creative=False

### case_101 — PASS
- Decision: [{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_1113"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 18 citations, all known and visible at 2026-07-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_101 met via lexical | plan (standard): ranked [['ad_101', 'scope_1113'], ['ad_102', 'scope_1113']] | write: model rationale=False creative=False

### case_102 — PASS
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_361"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-06-02; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_13', 'scope_361'], ['ad_12', 'scope_361']] | write: model rationale=False creative=False

### case_103 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_1115"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-01-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_54 met via lexical; ad_55 met via lexical | plan (standard): ranked [['ad_54', 'scope_1115'], ['ad_55', 'scope_1115']] | write: model rationale=False creative=False

### case_106 — WARN
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_1118"},"allocation_usd":150}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-07-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_1118'], ['ad_118', 'scope_1118']] | write: model rationale=False creative=False

### case_107 — PASS
- Decision: [{"ad_variant_id":"ad_156","scope":{"scope_id":"scope_160"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-03-27; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_107']
- Steps: retrieve: 1/2 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_156', 'scope_160'], ['ad_41', 'scope_160']] | write: model rationale=False creative=False

### case_109 — PASS
- Decision: [{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_366"},"allocation_usd":67}] · unallocated 68
- Verified: budget reconciles ($67 + $68 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-04-07; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_58", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_61', 'scope_366']] | write: model rationale=False creative=False

### case_111 — PASS
- Decision: [{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_370"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-11-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_140', 'scope_370']] | write: model rationale=False creative=False

### case_112 — PASS
- Decision: [{"ad_variant_id":"ad_172","scope":{"scope_id":"scope_204"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-11-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_112']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_172', 'scope_204'], ['ad_85', 'scope_204']] | write: model rationale=False creative=False

### case_113 — PASS
- Decision: [{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_311"},"allocation_usd":45},{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_312"},"allocation_usd":64}] · unallocated 65
- Verified: budget reconciles ($109 + $65 = $174); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-04-07; 3 metric rows match independent recomputation; test costed at $48 vs $65 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 24, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_58', 'scope_311'], ['ad_61', 'scope_312']] | write: model rationale=False creative=False

### case_114 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_372"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-07-01; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_81', 'scope_372'], ['ad_82', 'scope_372']] | write: model rationale=False creative=False

### case_115 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_704"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-12-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_704'], ['ad_11', 'scope_705']] | write: model rationale=False creative=False

### case_116 — PASS
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_373"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-23; 2 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_72', 'scope_373'], ['ad_71', 'scope_374']] | write: model rationale=False creative=False

### case_117 — PASS
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_706"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 26 citations, all known and visible at 2026-12-12; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_21', 'scope_706'], ['ad_23', 'scope_706']] | write: model rationale=False creative=False

### case_118 — PASS
- Decision: [{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_376"},"allocation_usd":77}] · unallocated 78
- Verified: budget reconciles ($77 + $78 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-11-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_38', 'scope_376']] | write: model rationale=False creative=False

### case_119 — PASS
- Decision: [{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_377"},"allocation_usd":65}] · unallocated 65
- Verified: budget reconciles ($65 + $65 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-01-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_54", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_55', 'scope_377']] | write: model rationale=False creative=False

### case_121 — PASS
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_319"},"allocation_usd":52},{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_320"},"allocation_usd":70}] · unallocated 62
- Verified: budget reconciles ($122 + $62 = $184); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-09-23; 3 metric rows match independent recomputation; test costed at $60 vs $62 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 27, "arms": 2, "setup_fee_usd": 6}} | plan (standard): ranked [['ad_92', 'scope_319'], ['ad_93', 'scope_320']] | write: model rationale=False creative=False

### case_122 — PASS
- Decision: [{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_325"},"allocation_usd":68},{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_326"},"allocation_usd":71}] · unallocated 37
- Verified: budget reconciles ($139 + $37 = $176); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 19 citations, all known and visible at 2026-07-22; 3 metric rows match independent recomputation; test costed at $54 vs $37 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 27, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_102', 'scope_325'], ['ad_101', 'scope_326']] | write: model rationale=False creative=False

### case_123 — PASS
- Decision: [{"ad_variant_id":"ad_176","scope":{"scope_id":"scope_217"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-07-25; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_123']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_176', 'scope_217'], ['ad_102', 'scope_217']] | write: model rationale=False creative=False

### case_124 — PASS
- Decision: [{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_381"},"allocation_usd":72}] · unallocated 73
- Verified: budget reconciles ($72 + $73 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-02-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_113", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_114', 'scope_381']] | write: model rationale=False creative=False

### case_126 — PASS
- Decision: [{"ad_variant_id":"ad_199","scope":{"scope_id":"scope_1120"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-02-06; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_126']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_199 met via lexical; ad_198 not met via lexical | plan (standard): ranked [['ad_199', 'scope_1120']] | write: model rationale=False creative=False

### case_127 — PASS
- Decision: [{"ad_variant_id":"ad_196","scope":{"scope_id":"scope_1122"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-03-13; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_127']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_196 met via lexical; ad_197 not met via lexical | plan (standard): ranked [['ad_196', 'scope_1122']] | write: model rationale=False creative=False

### case_128 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_133"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 22 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_128']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_133']] | write: model rationale=False creative=False

### case_129 — PASS
- Decision: [{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_383"},"allocation_usd":70}] · unallocated 70
- Verified: budget reconciles ($70 + $70 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-02-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_25', 'scope_383']] | write: model rationale=False creative=False

### case_131 — WARN
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_1125"},"allocation_usd":125}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_1125'], ['ad_11', 'scope_1125']] | write: model rationale=False creative=False

### case_132 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_1127"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "Apple Watch close-up"} | inspect: ad_09 met via lexical; ad_11 not met via lexical | plan (standard): ranked [['ad_09', 'scope_1127']] | write: model rationale=False creative=False

### case_133 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_1130"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-01-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_54', 'scope_1130'], ['ad_55', 'scope_1130']] | write: model rationale=False creative=False

### case_134 — PASS
- Decision: [{"ad_variant_id":"ad_148","scope":{"scope_id":"scope_142"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 22 citations, all known and visible at 2026-12-12; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_134']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_148', 'scope_142'], ['ad_21', 'scope_142']] | write: model rationale=False creative=False

### case_135 — PASS
- Decision: [{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_384"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-04-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_61', 'scope_384'], ['ad_58', 'scope_384']] | write: model rationale=False creative=False

### case_138 — PASS
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_295"},"allocation_usd":58},{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_296"},"allocation_usd":77}] · unallocated 46
- Verified: budget reconciles ($135 + $46 = $181); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-12-09; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_21', 'scope_295'], ['ad_23', 'scope_296']] | write: model rationale=False creative=False

### case_139 — PASS
- Decision: [{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_386"},"allocation_usd":80}] · unallocated 80
- Verified: budget reconciles ($80 + $80 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-03-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_42', 'scope_386']] | write: model rationale=False creative=False

### case_140 — PASS
- Decision: [{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_1133"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-02-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_113', 'scope_1133'], ['ad_114', 'scope_1133']] | write: model rationale=False creative=False

### case_141 — PASS
- Decision: [{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_387"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 15 citations, all known and visible at 2026-07-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_101', 'scope_387']] | write: model rationale=False creative=False

### case_142 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_1136"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_127', 'scope_1136'], ['ad_128', 'scope_1136']] | write: model rationale=False creative=False

### case_143 — PASS
- Decision: [{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_1385"},"allocation_usd":82},{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_1386"},"allocation_usd":63}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-02-04; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_113", "ad_114"], "cap_usd": 145, "effective_on": "2026-02-03"}]} | plan (standard): ranked [['ad_113', 'scope_1385'], ['ad_114', 'scope_1386']] | write: model rationale=False creative=False

### case_145 — PASS
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_389"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-09-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_92', 'scope_389'], ['ad_93', 'scope_389']] | write: model rationale=False creative=False

### case_147 — PASS
- Decision: [{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_391"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-01-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_55', 'scope_391']] | write: model rationale=False creative=False

### case_148 — PASS
- Decision: [{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_722"},"allocation_usd":60}] · unallocated 60
- Verified: budget reconciles ($60 + $60 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-20; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_47', 'scope_722']] | write: model rationale=False creative=False

### case_149 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_393"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-08-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_131', 'scope_393'], ['ad_132', 'scope_393']] | write: model rationale=False creative=False

### case_150 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_723"},"allocation_usd":62},{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_724"},"allocation_usd":35}] · unallocated 28
- Verified: budget reconciles ($97 + $28 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-12-17; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_723'], ['ad_51', 'scope_723'], ['ad_51', 'scope_724']] | write: model rationale=False creative=False

### case_151 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_394"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-06-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_124', 'scope_394']] | write: model rationale=False creative=False

### case_152 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_1139"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_33', 'scope_1139'], ['ad_34', 'scope_1139']] | write: model rationale=False creative=False

### case_153 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_309"},"allocation_usd":80},{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_310"},"allocation_usd":73}] · unallocated 43
- Verified: budget reconciles ($153 + $43 = $196); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-01-13; 3 metric rows match independent recomputation; test costed at $60 vs $43 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 24, "arms": 2, "setup_fee_usd": 12}} | plan (standard): ranked [['ad_54', 'scope_309'], ['ad_55', 'scope_310']] | write: model rationale=False creative=False

### case_155 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_398"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-06-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_398'], ['ad_124', 'scope_398']] | write: model rationale=False creative=False

### case_156 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_725"},"allocation_usd":62},{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_726"},"allocation_usd":35}] · unallocated 28
- Verified: budget reconciles ($97 + $28 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-12-17; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_725'], ['ad_11', 'scope_725'], ['ad_11', 'scope_726']] | write: model rationale=False creative=False

### case_157 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_1141"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-10-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "first app order browsing wording and visual"} | inspect: ad_97 met via lexical; ad_98 met via lexical | plan (standard): ranked [['ad_97', 'scope_1141'], ['ad_98', 'scope_1141']] | write: model rationale=False creative=False

### case_158 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1387"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 8 citations, all known and visible at 2026-06-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"value_per_outcome_by_ad": {"ad_123": 22, "ad_124": 25}} | plan (standard): ranked [['ad_123', 'scope_1387'], ['ad_124', 'scope_1387']] | write: model rationale=False creative=False

### case_160 — WARN
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_1144"},"allocation_usd":135}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_21', 'scope_1144'], ['ad_23', 'scope_1144']] | write: model rationale=False creative=False

### case_161 — PASS
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_208"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 24 citations, all known and visible at 2026-09-26; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_161']
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_92', 'scope_208']] | write: model rationale=False creative=False

### case_162 — PASS
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_1146"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-04-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_75 met via lexical; ad_76 met via lexical | plan (standard): ranked [['ad_75', 'scope_1146'], ['ad_76', 'scope_1146']] | write: model rationale=False creative=False

### case_164 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_400"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-01-29; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_01', 'scope_400'], ['ad_05', 'scope_400']] | write: model rationale=False creative=False

### case_165 — PASS
- Decision: [{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_1388"},"allocation_usd":72},{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_1389"},"allocation_usd":53}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-10-06; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_135", "ad_136"], "cap_usd": 125, "effective_on": "2026-10-05"}]} | plan (standard): ranked [['ad_135', 'scope_1388'], ['ad_136', 'scope_1389']] | write: model rationale=False creative=False

### case_166 — PASS
- Decision: [{"ad_variant_id":"ad_179","scope":{"scope_id":"scope_223"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-02-07; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_166']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_179', 'scope_223'], ['ad_113', 'scope_223']] | write: model rationale=False creative=False

### case_168 — PASS
- Decision: [{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_404"},"allocation_usd":72}] · unallocated 73
- Verified: budget reconciles ($72 + $73 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-03-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_28", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_29', 'scope_404']] | write: model rationale=False creative=False

### case_169 — PASS
- Decision: [{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_733"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-08-22; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_47', 'scope_733'], ['ad_46', 'scope_733']] | write: model rationale=False creative=False

### case_170 — WARN
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_1149"},"allocation_usd":140}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-10-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_107', 'scope_1149'], ['ad_108', 'scope_1149']] | write: model rationale=False creative=False

### case_171 — PASS
- Decision: [{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_1151"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "weekend retailer availability multipack video"} | inspect: ad_67 not met via lexical; ad_68 met via lexical | plan (standard): ranked [['ad_68', 'scope_1151']] | write: model rationale=False creative=False

### case_172 — PASS
- Decision: [{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_406"},"allocation_usd":77}] · unallocated 78
- Verified: budget reconciles ($77 + $78 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-04-22; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_75", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_76', 'scope_406']] | write: model rationale=False creative=False

### case_173 — PASS
- Decision: [{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_736"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_68', 'scope_736'], ['ad_67', 'scope_736']] | write: model rationale=False creative=False

### case_175 — PASS
- Decision: [{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_742"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-14; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_140', 'scope_742'], ['ad_139', 'scope_742']] | write: model rationale=False creative=False

### case_176 — WARN
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_1154"},"allocation_usd":160}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-03-28; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_41', 'scope_1154'], ['ad_42', 'scope_1154']] | write: model rationale=False creative=False

### case_177 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_408"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_50', 'scope_408'], ['ad_51', 'scope_408']] | write: model rationale=False creative=False

### case_178 — PASS
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_744"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-08-22; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_46', 'scope_744'], ['ad_47', 'scope_744']] | write: model rationale=False creative=False

### case_179 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_409"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_409'], ['ad_11', 'scope_409']] | write: model rationale=False creative=False

### case_180 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_411"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_411'], ['ad_51', 'scope_411']] | write: model rationale=False creative=False

### case_182 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_307"},"allocation_usd":60},{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_308"},"allocation_usd":73}] · unallocated 63
- Verified: budget reconciles ($133 + $63 = $196); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-01-13; 3 metric rows match independent recomputation; test costed at $60 vs $63 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 24, "arms": 2, "setup_fee_usd": 12}} | plan (standard): ranked [['ad_54', 'scope_307'], ['ad_55', 'scope_308']] | write: model rationale=False creative=False

### case_183 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_749"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-12-19; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_749'], ['ad_51', 'scope_749']] | write: model rationale=False creative=False

### case_184 — PASS
- Decision: [{"ad_variant_id":"ad_169","scope":{"scope_id":"scope_196"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-04-25; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_184']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_169', 'scope_196'], ['ad_75', 'scope_196']] | write: model rationale=False creative=False

### case_188 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_1156"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-05-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_33 met via lexical; ad_34 met via lexical | plan (standard): ranked [['ad_33', 'scope_1156'], ['ad_34', 'scope_1156']] | write: model rationale=False creative=False

### case_189 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_415"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-11-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_139', 'scope_415']] | write: model rationale=False creative=False

### case_190 — WARN
- Decision: [{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_1159"},"allocation_usd":135}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 16 citations, all known and visible at 2026-07-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_102', 'scope_1159'], ['ad_101', 'scope_1159']] | write: model rationale=False creative=False

### case_191 — PASS
- Decision: [{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_757"},"allocation_usd":75}] · unallocated 75
- Verified: budget reconciles ($75 + $75 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 29 citations, all known and visible at 2026-07-15; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_118', 'scope_757']] | write: model rationale=False creative=False

### case_192 — PASS
- Decision: [{"ad_variant_id":"ad_200","scope":{"scope_id":"scope_1161"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 34 citations, all known and visible at 2026-07-16; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_192']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_200 met via lexical; ad_201 not met via lexical | plan (standard): ranked [['ad_200', 'scope_1161']] | write: model rationale=False creative=False

### case_193 — WARN
- Decision: [{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_1164"},"allocation_usd":135}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 16 citations, all known and visible at 2026-07-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_102', 'scope_1164'], ['ad_101', 'scope_1164']] | write: model rationale=False creative=False

### case_195 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_1390"},"allocation_usd":60},{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_1391"},"allocation_usd":90}] · unallocated 10
- Verified: budget reconciles ($150 + $10 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-05-05; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_127', 'scope_1390'], ['ad_128', 'scope_1391']] | write: model rationale=False creative=False

### case_196 — PASS
- Decision: [{"ad_variant_id":"ad_170","scope":{"scope_id":"scope_198"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-07-04; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_196']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_170', 'scope_198'], ['ad_81', 'scope_198']] | write: model rationale=False creative=False

### case_197 — PASS
- Decision: [{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_417"},"allocation_usd":142}] · unallocated 13
- Verified: budget reconciles ($142 + $13 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-04-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_76', 'scope_417'], ['ad_75', 'scope_417']] | write: model rationale=False creative=False

### case_198 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_1167"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-07-05; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_81', 'scope_1167'], ['ad_82', 'scope_1167']] | write: model rationale=False creative=False

### case_199 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_419"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_51', 'scope_419'], ['ad_50', 'scope_419']] | write: model rationale=False creative=False

### case_200 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_200"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-07-04; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_200']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_81', 'scope_200']] | write: model rationale=False creative=False

### case_201 — PASS
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_760"},"allocation_usd":80},{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_761"},"allocation_usd":35}] · unallocated 45
- Verified: budget reconciles ($115 + $45 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-03-25; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_41', 'scope_760'], ['ad_42', 'scope_760'], ['ad_42', 'scope_761']] | write: model rationale=False creative=False

### case_202 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_421"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_421'], ['ad_11', 'scope_421']] | write: model rationale=False creative=False

### case_205 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_1392"},"allocation_usd":85},{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_1393"},"allocation_usd":55}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-09-15; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_63', 'scope_1392'], ['ad_64', 'scope_1393']] | write: model rationale=False creative=False

### case_207 — WARN
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_1394"},"allocation_usd":70},{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_1395"},"allocation_usd":35}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_132@scope_1395 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($105 + $15 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-08-25; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_131", "ad_132"], "cap_usd": 105, "effective_on": "2026-08-24"}]} | plan (standard): ranked [['ad_131', 'scope_1394'], ['ad_132', 'scope_1395']] | write: model rationale=False creative=False

### case_208 — PASS
- Decision: [{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_766"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-03-14; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_28', 'scope_766'], ['ad_29', 'scope_766']] | write: model rationale=False creative=False

### case_209 — PASS
- Decision: [{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_425"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-01-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_55', 'scope_425']] | write: model rationale=False creative=False

### case_210 — PASS
- Decision: [{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_427"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-10-06; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_135", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_136', 'scope_427']] | write: model rationale=False creative=False

### case_211 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_770"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-12-19; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_51', 'scope_770'], ['ad_50', 'scope_770']] | write: model rationale=False creative=False

### case_212 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_772"},"allocation_usd":77},{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_773"},"allocation_usd":35}] · unallocated 43
- Verified: budget reconciles ($112 + $43 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-06-18; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_772'], ['ad_124', 'scope_772'], ['ad_124', 'scope_773']] | write: model rationale=False creative=False

### case_213 — PASS
- Decision: [{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_774"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-04-10; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_58', 'scope_774'], ['ad_61', 'scope_774']] | write: model rationale=False creative=False

### case_214 — PASS
- Decision: [{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_778"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 28 citations, all known and visible at 2026-11-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_86', 'scope_778'], ['ad_85', 'scope_778']] | write: model rationale=False creative=False

### case_215 — PASS
- Decision: [{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_781"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-07-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_82', 'scope_781'], ['ad_81', 'scope_781']] | write: model rationale=False creative=False

### case_216 — PASS
- Decision: [{"ad_variant_id":"ad_195","scope":{"scope_id":"scope_1169"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-03-26; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_216']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_195 met via lexical; ad_194 not met via lexical | plan (standard): ranked [['ad_195', 'scope_1169']] | write: model rationale=False creative=False

### case_217 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_1172"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-08-29; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_131', 'scope_1172'], ['ad_132', 'scope_1172']] | write: model rationale=False creative=False

### case_218 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_429"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-07-05; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_81', 'scope_429'], ['ad_82', 'scope_429']] | write: model rationale=False creative=False

### case_219 — PASS
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_137"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 23 citations, all known and visible at 2026-06-05; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_219']
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_13', 'scope_137'], ['ad_146', 'scope_137']] | write: model rationale=False creative=False

### case_221 — WARN
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_1396"},"allocation_usd":75},{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_1397"},"allocation_usd":40}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_140@scope_1397 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($115 + $15 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-11-11; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_139", "ad_140"], "cap_usd": 115, "effective_on": "2026-11-10"}]} | plan (standard): ranked [['ad_139', 'scope_1396'], ['ad_140', 'scope_1397']] | write: model rationale=False creative=False

### case_222 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_171"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_222']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_171']] | write: model rationale=False creative=False

### case_224 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_1398"},"allocation_usd":45},{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_1399"},"allocation_usd":75}] · unallocated 10
- Verified: budget reconciles ($120 + $10 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-10-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_1398'], ['ad_98', 'scope_1399']] | write: model rationale=False creative=False

### case_225 — PASS
- Decision: [{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_432"},"allocation_usd":75}] · unallocated 75
- Verified: budget reconciles ($75 + $75 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-05-19; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_71', 'scope_432']] | write: model rationale=False creative=False

### case_226 — PASS
- Decision: [{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_433"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 24 citations, all known and visible at 2026-04-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_76', 'scope_433']] | write: model rationale=False creative=False

### case_227 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_435"},"allocation_usd":77}] · unallocated 78
- Verified: budget reconciles ($77 + $78 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-06-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_124', 'scope_435']] | write: model rationale=False creative=False

### case_228 — WARN
- Decision: [] · unallocated 145
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_199@scope_1174 ($145), ad_198@scope_1174 ($145) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $145 = $145); retrieved brief and all 2 case scopes; 15 citations, all known and visible at 2026-02-06; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_228']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_199 not met via lexical; ad_198 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_229 — WARN
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_1177"},"allocation_usd":135}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_21', 'scope_1177'], ['ad_23', 'scope_1177']] | write: model rationale=False creative=False

### case_231 — PASS
- Decision: [{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_438"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-22; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_25', 'scope_438']] | write: model rationale=False creative=False

### case_232 — PASS
- Decision: [{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_440"},"allocation_usd":67}] · unallocated 68
- Verified: budget reconciles ($67 + $68 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-07-22; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_102", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_101', 'scope_440']] | write: model rationale=False creative=False

### case_233 — PASS
- Decision: [{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_301"},"allocation_usd":96},{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_302"},"allocation_usd":75}] · unallocated 44
- Verified: budget reconciles ($171 + $44 = $215); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-03-11; 3 metric rows match independent recomputation; test costed at $64 vs $44 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 32, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_28', 'scope_301'], ['ad_29', 'scope_302']] | write: model rationale=False creative=False

### case_234 — PASS
- Decision: [{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_788"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-02-07; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_114', 'scope_788'], ['ad_113', 'scope_788']] | write: model rationale=False creative=False

### case_235 — PASS
- Decision: [{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_442"},"allocation_usd":65}] · unallocated 65
- Verified: budget reconciles ($65 + $65 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-01-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_54", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_55', 'scope_442']] | write: model rationale=False creative=False

### case_236 — WARN
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_1179"},"allocation_usd":105}] · unallocated 25
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_12@scope_1179 ($25) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($105 + $25 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-06-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_13 met via lexical; ad_12 not met via deterministic | plan (standard): ranked [['ad_13', 'scope_1179']] | write: model rationale=False creative=False

### case_237 — PASS
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_1181"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-12-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_21 met via lexical; ad_23 met via lexical | plan (standard): ranked [['ad_21', 'scope_1181'], ['ad_23', 'scope_1181']] | write: model rationale=False creative=False

### case_238 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_444"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-10-14; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_97', 'scope_444'], ['ad_98', 'scope_444']] | write: model rationale=False creative=False

### case_240 — PASS
- Decision: [{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_1184"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-10-10; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_135', 'scope_1184'], ['ad_136', 'scope_1184']] | write: model rationale=False creative=False

### case_241 — WARN
- Decision: [{"ad_variant_id":"ad_210","scope":{"scope_id":"scope_1186"},"allocation_usd":140}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-02-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_241']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_211 not met via lexical; ad_210 met via lexical | plan (standard): ranked [['ad_210', 'scope_1186']] | write: model rationale=False creative=False

### case_242 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_1188"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-10-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "early-access drop wording and visual"} | inspect: ad_97 met via lexical; ad_98 not met via lexical | plan (standard): ranked [['ad_97', 'scope_1188']] | write: model rationale=False creative=False

### case_243 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_447"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-06-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_447'], ['ad_124', 'scope_447']] | write: model rationale=False creative=False

### case_244 — PASS
- Decision: [{"ad_variant_id":"ad_150","scope":{"scope_id":"scope_146"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-02-21; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_244']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_150', 'scope_146'], ['ad_24', 'scope_146']] | write: model rationale=False creative=False

### case_245 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_449"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_33', 'scope_449'], ['ad_34', 'scope_449']] | write: model rationale=False creative=False

### case_246 — PASS
- Decision: [{"ad_variant_id":"ad_206","scope":{"scope_id":"scope_1190"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-10-08; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_246']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_206 met via lexical; ad_207 not met via lexical | plan (standard): ranked [['ad_206', 'scope_1190']] | write: model rationale=False creative=False

### case_247 — PASS
- Decision: [{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_451"},"allocation_usd":107}] · unallocated 13
- Verified: budget reconciles ($107 + $13 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_132', 'scope_451'], ['ad_131', 'scope_451']] | write: model rationale=False creative=False

### case_249 — PASS
- Decision: [{"ad_variant_id":"ad_192","scope":{"scope_id":"scope_792"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 29 citations, all known and visible at 2026-06-05; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_249']
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_192 met via lexical; ad_193 not met via deterministic | plan (standard): ranked [['ad_192', 'scope_792']] | write: model rationale=False creative=False

### case_250 — PASS
- Decision: [{"ad_variant_id":"ad_161","scope":{"scope_id":"scope_175"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-01-16; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_250']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_161', 'scope_175'], ['ad_54', 'scope_175']] | write: model rationale=False creative=False

### case_251 — PASS
- Decision: [{"ad_variant_id":"ad_183","scope":{"scope_id":"scope_235"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-05-08; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_251']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_183', 'scope_235'], ['ad_127', 'scope_235']] | write: model rationale=False creative=False

### case_253 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_453"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_67', 'scope_453'], ['ad_68', 'scope_453']] | write: model rationale=False creative=False

### case_254 — PASS
- Decision: [{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_454"},"allocation_usd":80}] · unallocated 80
- Verified: budget reconciles ($80 + $80 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-05-05; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_128', 'scope_454']] | write: model rationale=False creative=False

### case_255 — PASS
- Decision: [{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_798"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-04-10; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_61', 'scope_798'], ['ad_58', 'scope_798']] | write: model rationale=False creative=False

### case_256 — PASS
- Decision: [{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_800"},"allocation_usd":60},{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_801"},"allocation_usd":35}] · unallocated 25
- Verified: budget reconciles ($95 + $25 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-11-18; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_86', 'scope_800'], ['ad_85', 'scope_800'], ['ad_86', 'scope_801']] | write: model rationale=False creative=False

### case_257 — WARN
- Decision: [] · unallocated 140
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_64@scope_1192 ($140), ad_63@scope_1192 ($140) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $140 = $140); retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-09-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "Battle Royale first-session explainer"} | inspect: ad_63 not met via lexical; ad_64 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_258 — PASS
- Decision: [{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_802"},"allocation_usd":70},{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_803"},"allocation_usd":35}] · unallocated 35
- Verified: budget reconciles ($105 + $35 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-10-22; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_108', 'scope_802'], ['ad_107', 'scope_802'], ['ad_108', 'scope_803']] | write: model rationale=False creative=False

### case_260 — PASS
- Decision: [{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_457"},"allocation_usd":60}] · unallocated 60
- Verified: budget reconciles ($60 + $60 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-08-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_46", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_47', 'scope_457']] | write: model rationale=False creative=False

### case_261 — PASS
- Decision: [{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_804"},"allocation_usd":60},{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_805"},"allocation_usd":35}] · unallocated 25
- Verified: budget reconciles ($95 + $25 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-28; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_05', 'scope_804'], ['ad_01', 'scope_804'], ['ad_05', 'scope_805']] | write: model rationale=False creative=False

### case_263 — PASS
- Decision: [{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_459"},"allocation_usd":67}] · unallocated 68
- Verified: budget reconciles ($67 + $68 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-04-07; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_58", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_61', 'scope_459']] | write: model rationale=False creative=False

### case_264 — PASS
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_1400"},"allocation_usd":80},{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_1401"},"allocation_usd":60}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-02-18; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_24", "ad_25"], "cap_usd": 140, "effective_on": "2026-02-17"}]} | plan (standard): ranked [['ad_24', 'scope_1400'], ['ad_25', 'scope_1401']] | write: model rationale=False creative=False

### case_265 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_808"},"allocation_usd":75},{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_809"},"allocation_usd":35}] · unallocated 40
- Verified: budget reconciles ($110 + $40 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-05-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_33', 'scope_808'], ['ad_34', 'scope_808'], ['ad_34', 'scope_809']] | write: model rationale=False creative=False

### case_266 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_810"},"allocation_usd":65},{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_811"},"allocation_usd":35}] · unallocated 30
- Verified: budget reconciles ($100 + $30 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_54', 'scope_810'], ['ad_55', 'scope_810'], ['ad_55', 'scope_811']] | write: model rationale=False creative=False

### case_267 — PASS
- Decision: [{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_1194"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "cost and capacity sizing guide message"} | inspect: ad_46 not met via lexical; ad_47 met via lexical | plan (standard): ranked [['ad_47', 'scope_1194']] | write: model rationale=False creative=False

### case_268 — PASS
- Decision: [{"ad_variant_id":"ad_203","scope":{"scope_id":"scope_1196"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-11-13; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_268']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_202 not met via lexical; ad_203 met via lexical | plan (standard): ranked [['ad_203', 'scope_1196']] | write: model rationale=False creative=False

### case_270 — PASS
- Decision: [{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_812"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 20 citations, all known and visible at 2026-07-25; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_102', 'scope_812'], ['ad_101', 'scope_812']] | write: model rationale=False creative=False

### case_272 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_463"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_11', 'scope_463'], ['ad_09', 'scope_463']] | write: model rationale=False creative=False

### case_273 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1199"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_1199'], ['ad_51', 'scope_1199']] | write: model rationale=False creative=False

### case_274 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_1202"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-01-31; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_01', 'scope_1202'], ['ad_05', 'scope_1202']] | write: model rationale=False creative=False

### case_275 — PASS
- Decision: [{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_257"},"allocation_usd":130}] · unallocated 25
- Verified: budget reconciles ($130 + $25 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 24 citations, all known and visible at 2026-04-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_76', 'scope_257']] | write: model rationale=False creative=False

### case_276 — PASS
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_1204"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "AI factory build and infrastructure guide message"} | inspect: ad_46 met via lexical; ad_47 not met via lexical | plan (standard): ranked [['ad_46', 'scope_1204']] | write: model rationale=False creative=False

### case_277 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_1207"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_139', 'scope_1207'], ['ad_140', 'scope_1207']] | write: model rationale=False creative=False

### case_281 — PASS
- Decision: [{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_469"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-10-06; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_135", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_136', 'scope_469']] | write: model rationale=False creative=False

### case_282 — PASS
- Decision: [{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_471"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_34', 'scope_471'], ['ad_33', 'scope_471']] | write: model rationale=False creative=False

### case_283 — WARN
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_1210"},"allocation_usd":160}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-03-28; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_41', 'scope_1210'], ['ad_42', 'scope_1210']] | write: model rationale=False creative=False

### case_285 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1213"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-06-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_1213'], ['ad_124', 'scope_1213']] | write: model rationale=False creative=False

### case_287 — PASS
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_1216"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 11 citations, all known and visible at 2026-05-23; 2 metric rows match independent recomputation
- Steps: retrieve: 2/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_72', 'scope_1216'], ['ad_71', 'scope_1217']] | write: model rationale=False creative=False

### case_288 — PASS
- Decision: [{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_1220"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-03-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_28', 'scope_1220'], ['ad_29', 'scope_1220']] | write: model rationale=False creative=False

### case_289 — PASS
- Decision: [{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_822"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-10-09; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_136', 'scope_822'], ['ad_135', 'scope_822']] | write: model rationale=False creative=False

### case_290 — PASS
- Decision: [{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_825"},"allocation_usd":80}] · unallocated 80
- Verified: budget reconciles ($80 + $80 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-06; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_128', 'scope_825']] | write: model rationale=False creative=False

### case_291 — PASS
- Decision: [{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_475"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-07; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_128', 'scope_475'], ['ad_127', 'scope_475']] | write: model rationale=False creative=False

### case_293 — PASS
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_291"},"allocation_usd":62},{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_292"},"allocation_usd":58}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-06-02; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_13', 'scope_291'], ['ad_12', 'scope_292']] | write: model rationale=False creative=False

### case_294 — PASS
- Decision: [{"ad_variant_id":"ad_152","scope":{"scope_id":"scope_150"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-03-14; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_294']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_152', 'scope_150'], ['ad_28', 'scope_150']] | write: model rationale=False creative=False

### case_295 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_828"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-01-30; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_01', 'scope_828'], ['ad_05', 'scope_828']] | write: model rationale=False creative=False

### case_296 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1402"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 8 citations, all known and visible at 2026-06-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"value_per_outcome_by_ad": {"ad_123": 18, "ad_124": 25}} | plan (standard): ranked [['ad_124', 'scope_1402'], ['ad_123', 'scope_1402']] | write: model rationale=False creative=False

### case_297 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_831"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-05-08; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_127', 'scope_831'], ['ad_128', 'scope_831']] | write: model rationale=False creative=False

### case_298 — PASS
- Decision: [{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_477"},"allocation_usd":75}] · unallocated 75
- Verified: budget reconciles ($75 + $75 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-05-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_34', 'scope_477']] | write: model rationale=False creative=False

### case_299 — PASS
- Decision: [{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_478"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-10-10; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_135', 'scope_478'], ['ad_136', 'scope_478']] | write: model rationale=False creative=False

### case_300 — WARN
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_1223"},"allocation_usd":140}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-10-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_107', 'scope_1223'], ['ad_108', 'scope_1223']] | write: model rationale=False creative=False

### case_302 — PASS
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_229"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-07-17; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_302']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_229']] | write: model rationale=False creative=False

### case_303 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_1225"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-05-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_33 met via lexical; ad_34 met via lexical | plan (standard): ranked [['ad_33', 'scope_1225'], ['ad_34', 'scope_1225']] | write: model rationale=False creative=False

### case_304 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1227"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-06-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "QuietComfort Coastal Collection headphones creative"} | inspect: ad_123 not met via lexical; ad_124 met via lexical | plan (standard): ranked [['ad_124', 'scope_1227']] | write: model rationale=False creative=False

### case_305 — WARN
- Decision: [{"ad_variant_id":"ad_212","scope":{"scope_id":"scope_1229"},"allocation_usd":120}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-29; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_305']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_213 not met via lexical; ad_212 met via lexical | plan (standard): ranked [['ad_212', 'scope_1229']] | write: model rationale=False creative=False

### case_306 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_1232"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-09-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_63', 'scope_1232'], ['ad_64', 'scope_1232']] | write: model rationale=False creative=False

### case_307 — PASS
- Decision: [{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_480"},"allocation_usd":151}] · unallocated 9
- Verified: budget reconciles ($151 + $9 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-03-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_42', 'scope_480'], ['ad_41', 'scope_480']] | write: model rationale=False creative=False

### case_308 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_482"},"allocation_usd":112}] · unallocated 8
- Verified: budget reconciles ($112 + $8 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_131', 'scope_482'], ['ad_132', 'scope_482']] | write: model rationale=False creative=False

### case_309 — PASS
- Decision: [{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_484"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-11-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_38', 'scope_484']] | write: model rationale=False creative=False

### case_311 — PASS
- Decision: [{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_486"},"allocation_usd":60}] · unallocated 60
- Verified: budget reconciles ($60 + $60 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-08-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_132', 'scope_486']] | write: model rationale=False creative=False

### case_312 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_838"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_838'], ['ad_68', 'scope_839']] | write: model rationale=False creative=False

### case_313 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_1403"},"allocation_usd":95},{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_1404"},"allocation_usd":65}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-07-01; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_81', 'scope_1403'], ['ad_82', 'scope_1404']] | write: model rationale=False creative=False

### case_314 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_1235"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_139', 'scope_1235'], ['ad_140', 'scope_1235']] | write: model rationale=False creative=False

### case_315 — PASS
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_487"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 27 citations, all known and visible at 2026-07-14; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_117', 'scope_487'], ['ad_118', 'scope_487']] | write: model rationale=False creative=False

### case_316 — PASS
- Decision: [{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_843"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 13 citations, all known and visible at 2026-02-21; 3 metric rows match independent recomputation
- Steps: retrieve: 3/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_25', 'scope_843'], ['ad_24', 'scope_841']] | write: model rationale=False creative=False

### case_317 — PASS
- Decision: [{"ad_variant_id":"ad_151","scope":{"scope_id":"scope_148"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-03-14; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_317']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_151', 'scope_148'], ['ad_28', 'scope_148']] | write: model rationale=False creative=False

### case_318 — PASS
- Decision: [{"ad_variant_id":"ad_154","scope":{"scope_id":"scope_156"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-11-07; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_318']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_154', 'scope_156'], ['ad_37', 'scope_156']] | write: model rationale=False creative=False

### case_319 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_1405"},"allocation_usd":92},{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_1406"},"allocation_usd":63}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-11-04; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_37', 'scope_1405'], ['ad_38', 'scope_1406']] | write: model rationale=False creative=False

### case_320 — PASS
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_1407"},"allocation_usd":55},{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_1408"},"allocation_usd":85}] · unallocated 10
- Verified: budget reconciles ($140 + $10 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-07-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_1407'], ['ad_118', 'scope_1408']] | write: model rationale=False creative=False

### case_322 — PASS
- Decision: [{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_488"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 15 citations, all known and visible at 2026-07-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_102', 'scope_488'], ['ad_101', 'scope_488']] | write: model rationale=False creative=False

### case_323 — PASS
- Decision: [{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_490"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-01-29; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_05', 'scope_490'], ['ad_01', 'scope_490']] | write: model rationale=False creative=False

### case_325 — PASS
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_1238"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-08-23; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_46', 'scope_1238'], ['ad_47', 'scope_1238']] | write: model rationale=False creative=False

### case_326 — PASS
- Decision: [{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_1240"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-04-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "scheduled-post preview wording with checklist"} | inspect: ad_58 not met via lexical; ad_61 met via lexical | plan (standard): ranked [['ad_61', 'scope_1240']] | write: model rationale=False creative=False

### case_327 — PASS
- Decision: [{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_492"},"allocation_usd":60}] · unallocated 60
- Verified: budget reconciles ($60 + $60 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 27 citations, all known and visible at 2026-11-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_86', 'scope_492']] | write: model rationale=False creative=False

### case_328 — PASS
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_1409"},"allocation_usd":90},{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_1410"},"allocation_usd":60}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-07-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_1409'], ['ad_118', 'scope_1410']] | write: model rationale=False creative=False

### case_329 — PASS
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_493"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-21; 2 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_72', 'scope_493'], ['ad_71', 'scope_494']] | write: model rationale=False creative=False

### case_330 — PASS
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_848"},"allocation_usd":67},{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_849"},"allocation_usd":35}] · unallocated 33
- Verified: budget reconciles ($102 + $33 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-12-10; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_21', 'scope_848'], ['ad_23', 'scope_848'], ['ad_23', 'scope_849']] | write: model rationale=False creative=False

### case_331 — WARN
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_1243"},"allocation_usd":120}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-11-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_85', 'scope_1243'], ['ad_86', 'scope_1243']] | write: model rationale=False creative=False

### case_332 — WARN
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_1411"},"allocation_usd":70},{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_1412"},"allocation_usd":35}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_47@scope_1412 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($105 + $15 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-08-19; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_46", "ad_47"], "cap_usd": 105, "effective_on": "2026-08-18"}]} | plan (standard): ranked [['ad_46', 'scope_1411'], ['ad_47', 'scope_1412']] | write: model rationale=False creative=False

### case_333 — WARN
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_1413"},"allocation_usd":85},{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_1414"},"allocation_usd":50}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_71@scope_1414 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($135 + $15 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-05-19; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_72", "ad_71"], "cap_usd": 135, "effective_on": "2026-05-18"}]} | plan (standard): ranked [['ad_72', 'scope_1413'], ['ad_71', 'scope_1414']] | write: model rationale=False creative=False

### case_334 — PASS
- Decision: [{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_850"},"allocation_usd":67},{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_851"},"allocation_usd":35}] · unallocated 33
- Verified: budget reconciles ($102 + $33 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-12-10; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_23', 'scope_850'], ['ad_21', 'scope_850'], ['ad_23', 'scope_851']] | write: model rationale=False creative=False

### case_335 — PASS
- Decision: [{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_853"},"allocation_usd":75}] · unallocated 75
- Verified: budget reconciles ($75 + $75 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-14; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_34', 'scope_853']] | write: model rationale=False creative=False

### case_336 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_1246"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-09-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_63', 'scope_1246'], ['ad_64', 'scope_1246']] | write: model rationale=False creative=False

### case_337 — PASS
- Decision: [{"ad_variant_id":"ad_149","scope":{"scope_id":"scope_144"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-02-21; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_337']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_149', 'scope_144'], ['ad_24', 'scope_144']] | write: model rationale=False creative=False

### case_339 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_498"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_498'], ['ad_51', 'scope_498']] | write: model rationale=False creative=False

### case_340 — PASS
- Decision: [{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_854"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-02-07; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_113', 'scope_854'], ['ad_114', 'scope_854']] | write: model rationale=False creative=False

### case_342 — PASS
- Decision: [{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_860"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 20 citations, all known and visible at 2026-07-25; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_101', 'scope_860'], ['ad_102', 'scope_860']] | write: model rationale=False creative=False

### case_343 — PASS
- Decision: [{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_500"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-07-03; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_82', 'scope_500'], ['ad_81', 'scope_500']] | write: model rationale=False creative=False

### case_346 — PASS
- Decision: [{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_504"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-09-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_93', 'scope_504'], ['ad_92', 'scope_504']] | write: model rationale=False creative=False

### case_347 — PASS
- Decision: [{"ad_variant_id":"ad_155","scope":{"scope_id":"scope_158"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-11-07; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_347']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_155', 'scope_158'], ['ad_37', 'scope_158']] | write: model rationale=False creative=False

### case_348 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_506"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-05-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_33', 'scope_506'], ['ad_34', 'scope_506']] | write: model rationale=False creative=False

### case_349 — PASS
- Decision: [{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_507"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_25', 'scope_507']] | write: model rationale=False creative=False

### case_350 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_1249"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-07-05; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_81', 'scope_1249'], ['ad_82', 'scope_1249']] | write: model rationale=False creative=False

### case_351 — PASS
- Decision: [{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_865"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-07; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_38', 'scope_865'], ['ad_37', 'scope_865']] | write: model rationale=False creative=False

### case_352 — PASS
- Decision: [{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_299"},"allocation_usd":69},{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_300"},"allocation_usd":75}] · unallocated 71
- Verified: budget reconciles ($144 + $71 = $215); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-03-11; 3 metric rows match independent recomputation; test costed at $64 vs $71 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 32, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_28', 'scope_299'], ['ad_29', 'scope_300']] | write: model rationale=False creative=False

### case_353 — PASS
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_867"},"allocation_usd":70},{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_868"},"allocation_usd":35}] · unallocated 35
- Verified: budget reconciles ($105 + $35 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-10-22; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_107', 'scope_867'], ['ad_108', 'scope_867'], ['ad_108', 'scope_868']] | write: model rationale=False creative=False

### case_354 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_1252"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-01-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_54', 'scope_1252'], ['ad_55', 'scope_1252']] | write: model rationale=False creative=False

### case_355 — PASS
- Decision: [{"ad_variant_id":"ad_187","scope":{"scope_id":"scope_248"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-11-14; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_355']
- Steps: retrieve: 1/2 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_187', 'scope_248'], ['ad_139', 'scope_248']] | write: model rationale=False creative=False

### case_358 — PASS
- Decision: [{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_509"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-11-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_140', 'scope_509']] | write: model rationale=False creative=False

### case_359 — WARN
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_1255"},"allocation_usd":150}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-07-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_1255'], ['ad_118', 'scope_1255']] | write: model rationale=False creative=False

### case_360 — PASS
- Decision: [{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_511"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_68', 'scope_511']] | write: model rationale=False creative=False

### case_361 — PASS
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_513"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-11-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_85', 'scope_513'], ['ad_86', 'scope_513']] | write: model rationale=False creative=False

### case_362 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_874"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-07; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_37', 'scope_874'], ['ad_38', 'scope_874']] | write: model rationale=False creative=False

### case_364 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1258"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-06-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_1258'], ['ad_124', 'scope_1258']] | write: model rationale=False creative=False

### case_365 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_877"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-06; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_127', 'scope_877'], ['ad_128', 'scope_878']] | write: model rationale=False creative=False

### case_366 — PASS
- Decision: [{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_517"},"allocation_usd":72}] · unallocated 73
- Verified: budget reconciles ($72 + $73 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-03-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_28", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_29', 'scope_517']] | write: model rationale=False creative=False

### case_367 — PASS
- Decision: [{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_880"},"allocation_usd":65}] · unallocated 65
- Verified: budget reconciles ($65 + $65 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-06-03; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_12', 'scope_880']] | write: model rationale=False creative=False

### case_370 — PASS
- Decision: [{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_884"},"allocation_usd":80}] · unallocated 80
- Verified: budget reconciles ($80 + $80 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-03-25; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_42', 'scope_884']] | write: model rationale=False creative=False

### case_371 — WARN
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_1261"},"allocation_usd":155}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 24 citations, all known and visible at 2026-04-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_75', 'scope_1261'], ['ad_76', 'scope_1261']] | write: model rationale=False creative=False

### case_372 — PASS
- Decision: [{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_886"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 28 citations, all known and visible at 2026-07-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_118', 'scope_886'], ['ad_117', 'scope_886']] | write: model rationale=False creative=False

### case_374 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_305"},"allocation_usd":88},{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_306"},"allocation_usd":82}] · unallocated 37
- Verified: budget reconciles ($170 + $37 = $207); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-05-13; 3 metric rows match independent recomputation; test costed at $56 vs $37 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 20, "arms": 2, "setup_fee_usd": 16}} | plan (standard): ranked [['ad_33', 'scope_305'], ['ad_34', 'scope_306']] | write: model rationale=False creative=False

### case_375 — WARN
- Decision: [{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_1415"},"allocation_usd":82},{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_1416"},"allocation_usd":48}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_114@scope_1416 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($130 + $15 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-02-04; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_113", "ad_114"], "cap_usd": 130, "effective_on": "2026-02-03"}]} | plan (standard): ranked [['ad_113', 'scope_1415'], ['ad_114', 'scope_1416']] | write: model rationale=False creative=False

### case_376 — PASS
- Decision: [{"ad_variant_id":"ad_205","scope":{"scope_id":"scope_1263"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 34 citations, all known and visible at 2026-10-23; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_376']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_205 met via lexical; ad_204 not met via lexical | plan (standard): ranked [['ad_205', 'scope_1263']] | write: model rationale=False creative=False

### case_377 — WARN
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_1266"},"allocation_usd":130}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-06-06; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_13', 'scope_1266'], ['ad_12', 'scope_1266']] | write: model rationale=False creative=False

### case_378 — PASS
- Decision: [{"ad_variant_id":"ad_175","scope":{"scope_id":"scope_215"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-07-25; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_378']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_175', 'scope_215'], ['ad_102', 'scope_215']] | write: model rationale=False creative=False

### case_379 — WARN
- Decision: [] · unallocated 125
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_207@scope_1268 ($125), ad_206@scope_1268 ($125) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $125 = $125); retrieved brief and all 2 case scopes; 15 citations, all known and visible at 2026-10-08; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_379']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_206 not met via lexical; ad_207 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_380 — PASS
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_521"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_21', 'scope_521']] | write: model rationale=False creative=False

### case_382 — PASS
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_525"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-10-23; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_107', 'scope_525']] | write: model rationale=False creative=False

### case_383 — PASS
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_1417"},"allocation_usd":70},{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_1418"},"allocation_usd":50}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 30 citations, all known and visible at 2026-11-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_85", "ad_86"], "cap_usd": 120, "effective_on": "2026-11-16"}]} | plan (standard): ranked [['ad_85', 'scope_1417'], ['ad_86', 'scope_1418']] | write: model rationale=False creative=False

### case_384 — WARN
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_1271"},"allocation_usd":125}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-09-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_92', 'scope_1271'], ['ad_93', 'scope_1271']] | write: model rationale=False creative=False

### case_385 — PASS
- Decision: [{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_891"},"allocation_usd":65}] · unallocated 65
- Verified: budget reconciles ($65 + $65 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-10-15; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_98', 'scope_891']] | write: model rationale=False creative=False

### case_386 — PASS
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_1419"},"allocation_usd":80},{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_1420"},"allocation_usd":60}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 30 citations, all known and visible at 2026-10-21; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_107", "ad_108"], "cap_usd": 140, "effective_on": "2026-10-20"}]} | plan (standard): ranked [['ad_107', 'scope_1419'], ['ad_108', 'scope_1420']] | write: model rationale=False creative=False

### case_387 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_892"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-07-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_81', 'scope_892'], ['ad_82', 'scope_892']] | write: model rationale=False creative=False

### case_388 — WARN
- Decision: [{"ad_variant_id":"ad_216","scope":{"scope_id":"scope_1273"},"allocation_usd":120}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-11-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_388']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_216 met via lexical; ad_217 not met via lexical | plan (standard): ranked [['ad_216', 'scope_1273']] | write: model rationale=False creative=False

### case_389 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_527"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-01-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_54', 'scope_527']] | write: model rationale=False creative=False

### case_390 — PASS
- Decision: [{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_529"},"allocation_usd":75}] · unallocated 75
- Verified: budget reconciles ($75 + $75 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 27 citations, all known and visible at 2026-07-14; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_118', 'scope_529']] | write: model rationale=False creative=False

### case_391 — WARN
- Decision: [] · unallocated 160
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_220@scope_1275 ($160), ad_221@scope_1275 ($160) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $160 = $160); retrieved brief and all 2 case scopes; 15 citations, all known and visible at 2026-07-03; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_391']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_221 not met via lexical; ad_220 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_392 — WARN
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_1421"},"allocation_usd":80},{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_1422"},"allocation_usd":45}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_25@scope_1422 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($125 + $15 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-02-18; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_24", "ad_25"], "cap_usd": 125, "effective_on": "2026-02-17"}]} | plan (standard): ranked [['ad_24', 'scope_1421'], ['ad_25', 'scope_1422']] | write: model rationale=False creative=False

### case_393 — PASS
- Decision: [{"ad_variant_id":"ad_144","scope":{"scope_id":"scope_129"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-01-30; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_393']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_144', 'scope_129'], ['ad_01', 'scope_129']] | write: model rationale=False creative=False

### case_394 — PASS
- Decision: [{"ad_variant_id":"ad_193","scope":{"scope_id":"scope_896"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 29 citations, all known and visible at 2026-06-05; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_394']
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_192 not met via lexical; ad_193 met via lexical | plan (standard): ranked [['ad_193', 'scope_896']] | write: model rationale=False creative=False

### case_395 — PASS
- Decision: [{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_530"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-11-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_86', 'scope_530']] | write: model rationale=False creative=False

### case_396 — PASS
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_898"},"allocation_usd":60},{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_899"},"allocation_usd":35}] · unallocated 25
- Verified: budget reconciles ($95 + $25 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-08-20; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_46', 'scope_898'], ['ad_47', 'scope_898'], ['ad_47', 'scope_899']] | write: model rationale=False creative=False

### case_397 — WARN
- Decision: [] · unallocated 160
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_209@scope_1277 ($160), ad_208@scope_1277 ($160) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $160 = $160); retrieved brief and all 2 case scopes; 15 citations, all known and visible at 2026-05-07; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_397']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_208 not met via lexical; ad_209 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_398 — PASS
- Decision: [{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_900"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-10-07; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_135', 'scope_900'], ['ad_136', 'scope_901']] | write: model rationale=False creative=False

### case_399 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_233"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-06-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_399']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_233']] | write: model rationale=False creative=False

### case_400 — PASS
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_902"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-20; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_46', 'scope_902'], ['ad_47', 'scope_903']] | write: model rationale=False creative=False

### case_401 — PASS
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_1423"},"allocation_usd":70},{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_1424"},"allocation_usd":50}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-08-19; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_46", "ad_47"], "cap_usd": 120, "effective_on": "2026-08-18"}]} | plan (standard): ranked [['ad_46', 'scope_1423'], ['ad_47', 'scope_1424']] | write: model rationale=False creative=False

### case_402 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_1425"},"allocation_usd":52},{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_1426"},"allocation_usd":83}] · unallocated 10
- Verified: budget reconciles ($135 + $10 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-12-16; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_1425'], ['ad_68', 'scope_1426']] | write: model rationale=False creative=False

### case_404 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_1427"},"allocation_usd":87},{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_1428"},"allocation_usd":58}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-12-16; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_1427'], ['ad_68', 'scope_1428']] | write: model rationale=False creative=False

### case_406 — PASS
- Decision: [{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_534"},"allocation_usd":72}] · unallocated 73
- Verified: budget reconciles ($72 + $73 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-02-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_113", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_114', 'scope_534']] | write: model rationale=False creative=False

### case_407 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_1279"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "Country Home play-focused creative"} | inspect: ad_50 not met via lexical; ad_51 met via lexical | plan (standard): ranked [['ad_51', 'scope_1279']] | write: model rationale=False creative=False

### case_408 — PASS
- Decision: [{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_536"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_114', 'scope_536']] | write: model rationale=False creative=False

### case_409 — WARN
- Decision: [{"ad_variant_id":"ad_212","scope":{"scope_id":"scope_1281"},"allocation_usd":120}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-29; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_409']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_213 not met via lexical; ad_212 met via lexical | plan (standard): ranked [['ad_212', 'scope_1281']] | write: model rationale=False creative=False

### case_411 — PASS
- Decision: [{"ad_variant_id":"ad_171","scope":{"scope_id":"scope_202"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-11-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_411']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_171', 'scope_202'], ['ad_85', 'scope_202']] | write: model rationale=False creative=False

### case_412 — PASS
- Decision: [{"ad_variant_id":"ad_146","scope":{"scope_id":"scope_135"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-06-05; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_412']
- Steps: retrieve: 1/2 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_146', 'scope_135'], ['ad_13', 'scope_135']] | write: model rationale=False creative=False

### case_413 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_1284"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_127', 'scope_1284'], ['ad_128', 'scope_1284']] | write: model rationale=False creative=False

### case_414 — PASS
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_321"},"allocation_usd":73},{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_322"},"allocation_usd":70}] · unallocated 41
- Verified: budget reconciles ($143 + $41 = $184); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-09-23; 3 metric rows match independent recomputation; test costed at $60 vs $41 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 27, "arms": 2, "setup_fee_usd": 6}} | plan (standard): ranked [['ad_92', 'scope_321'], ['ad_93', 'scope_322']] | write: model rationale=False creative=False

### case_415 — PASS
- Decision: [{"ad_variant_id":"ad_166","scope":{"scope_id":"scope_185"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_415']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_166', 'scope_185'], ['ad_67', 'scope_185']] | write: model rationale=False creative=False

### case_416 — WARN
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_1429"},"allocation_usd":80},{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_1430"},"allocation_usd":45}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_108@scope_1430 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($125 + $15 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 30 citations, all known and visible at 2026-10-21; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_107", "ad_108"], "cap_usd": 125, "effective_on": "2026-10-20"}]} | plan (standard): ranked [['ad_107', 'scope_1429'], ['ad_108', 'scope_1430']] | write: model rationale=False creative=False

### case_417 — PASS
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_540"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-22; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_24', 'scope_540'], ['ad_25', 'scope_540']] | write: model rationale=False creative=False

### case_418 — PASS
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_542"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-05-19; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_72', 'scope_542'], ['ad_71', 'scope_543']] | write: model rationale=False creative=False

### case_419 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_906"},"allocation_usd":60},{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_907"},"allocation_usd":35}] · unallocated 25
- Verified: budget reconciles ($95 + $25 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-28; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_01', 'scope_906'], ['ad_05', 'scope_906'], ['ad_05', 'scope_907']] | write: model rationale=False creative=False

### case_421 — PASS
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_546"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-02-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_24', 'scope_546'], ['ad_25', 'scope_546']] | write: model rationale=False creative=False

### case_422 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_547"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-01-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_01', 'scope_547'], ['ad_05', 'scope_547']] | write: model rationale=False creative=False

### case_423 — PASS
- Decision: [{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_909"},"allocation_usd":70}] · unallocated 70
- Verified: budget reconciles ($70 + $70 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-09-16; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_64', 'scope_909']] | write: model rationale=False creative=False

### case_424 — PASS
- Decision: [{"ad_variant_id":"ad_157","scope":{"scope_id":"scope_165"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-08-22; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_424']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_157', 'scope_165'], ['ad_46', 'scope_165']] | write: model rationale=False creative=False

### case_425 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_1287"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-10-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_1287'], ['ad_98', 'scope_1287']] | write: model rationale=False creative=False

### case_426 — PASS
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_297"},"allocation_usd":58},{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_298"},"allocation_usd":77}] · unallocated 46
- Verified: budget reconciles ($135 + $46 = $181); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-12-09; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_21', 'scope_297'], ['ad_23', 'scope_298']] | write: model rationale=False creative=False

### case_427 — PASS
- Decision: [{"ad_variant_id":"ad_185","scope":{"scope_id":"scope_244"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-10-09; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_427']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_185', 'scope_244'], ['ad_135', 'scope_244']] | write: model rationale=False creative=False

### case_429 — PASS
- Decision: [] · unallocated 140
- Verified: budget reconciles ($0 + $140 = $140); retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-10-23; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [] | write: model rationale=False creative=False

### case_430 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_913"},"allocation_usd":72},{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_914"},"allocation_usd":35}] · unallocated 38
- Verified: budget reconciles ($107 + $38 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-12-17; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_913'], ['ad_68', 'scope_913'], ['ad_68', 'scope_914']] | write: model rationale=False creative=False

### case_431 — PASS
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_550"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_24', 'scope_550']] | write: model rationale=False creative=False

### case_432 — PASS
- Decision: [{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_552"},"allocation_usd":67}] · unallocated 68
- Verified: budget reconciles ($67 + $68 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 22 citations, all known and visible at 2026-12-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_21", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_23', 'scope_552']] | write: model rationale=False creative=False

### case_433 — PASS
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_253"},"allocation_usd":110}] · unallocated 30
- Verified: budget reconciles ($110 + $30 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 10 citations, all known and visible at 2026-02-22; 1 metric rows match independent recomputation
- Steps: retrieve: 1/4 eligible scopes, 4 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | inspect: ad_24 met via lexical | plan (standard): ranked [['ad_24', 'scope_253']] | write: model rationale=False creative=False

### case_434 — PASS
- Decision: [{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_918"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 11 citations, all known and visible at 2026-09-18; 2 metric rows match independent recomputation
- Steps: retrieve: 2/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_64', 'scope_918'], ['ad_63', 'scope_916']] | write: model rationale=False creative=False

### case_435 — PASS
- Decision: [{"ad_variant_id":"ad_220","scope":{"scope_id":"scope_1289"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-07-03; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_435']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_221 not met via lexical; ad_220 met via lexical | plan (standard): ranked [['ad_220', 'scope_1289']] | write: model rationale=False creative=False

### case_436 — PASS
- Decision: [{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_920"},"allocation_usd":72}] · unallocated 73
- Verified: budget reconciles ($72 + $73 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_68', 'scope_920']] | write: model rationale=False creative=False

### case_437 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_237"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-05-08; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_437']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_127', 'scope_237']] | write: model rationale=False creative=False

### case_438 — PASS
- Decision: [{"ad_variant_id":"ad_163","scope":{"scope_id":"scope_179"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-04-10; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_438']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_163', 'scope_179'], ['ad_58', 'scope_179']] | write: model rationale=False creative=False

### case_440 — PASS
- Decision: [{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_556"},"allocation_usd":138}] · unallocated 7
- Verified: budget reconciles ($138 + $7 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-03-13; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_29', 'scope_556'], ['ad_28', 'scope_556']] | write: model rationale=False creative=False

### case_441 — PASS
- Decision: [{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_921"},"allocation_usd":60},{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_922"},"allocation_usd":35}] · unallocated 25
- Verified: budget reconciles ($95 + $25 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-08-20; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_47', 'scope_921'], ['ad_46', 'scope_921'], ['ad_47', 'scope_922']] | write: model rationale=False creative=False

### case_442 — PASS
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_293"},"allocation_usd":62},{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_294"},"allocation_usd":58}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-06-02; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_13', 'scope_293'], ['ad_12', 'scope_294']] | write: model rationale=False creative=False

### case_443 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_923"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-09-16; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_63', 'scope_923'], ['ad_64', 'scope_924']] | write: model rationale=False creative=False

### case_444 — PASS
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_925"},"allocation_usd":60},{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_926"},"allocation_usd":35}] · unallocated 25
- Verified: budget reconciles ($95 + $25 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-11-18; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_85', 'scope_925'], ['ad_86', 'scope_925'], ['ad_86', 'scope_926']] | write: model rationale=False creative=False

### case_446 — PASS
- Decision: [{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_323"},"allocation_usd":51},{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_324"},"allocation_usd":71}] · unallocated 54
- Verified: budget reconciles ($122 + $54 = $176); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 19 citations, all known and visible at 2026-07-22; 3 metric rows match independent recomputation; test costed at $54 vs $54 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 27, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_102', 'scope_323'], ['ad_101', 'scope_324']] | write: model rationale=False creative=False

### case_447 — PASS
- Decision: [{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_930"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-01-30; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_05', 'scope_930'], ['ad_01', 'scope_930']] | write: model rationale=False creative=False

### case_448 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_1292"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-10-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_1292'], ['ad_98', 'scope_1292']] | write: model rationale=False creative=False

### case_449 — PASS
- Decision: [{"ad_variant_id":"ad_173","scope":{"scope_id":"scope_206"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-09-26; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_449']
- Steps: retrieve: 1/2 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_173', 'scope_206'], ['ad_92', 'scope_206']] | write: model rationale=False creative=False

### case_450 — PASS
- Decision: [{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_933"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-05-08; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_128', 'scope_933'], ['ad_127', 'scope_933']] | write: model rationale=False creative=False

### case_451 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1294"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "Cozy Cottage unboxing or gift-focused copy"} | inspect: ad_50 met via lexical; ad_51 not met via lexical | plan (standard): ranked [['ad_50', 'scope_1294']] | write: model rationale=False creative=False

### case_452 — PASS
- Decision: [{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_1296"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 12 citations, all known and visible at 2026-05-21; 2 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "Parbhani participating parlour wording and storefront creative"} | inspect: ad_71 met via lexical; ad_72 met via lexical | plan (standard): ranked [['ad_71', 'scope_1296'], ['ad_72', 'scope_1297']] | write: model rationale=False creative=False

### case_453 — PASS
- Decision: [{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_558"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-10-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_98', 'scope_558']] | write: model rationale=False creative=False

### case_454 — WARN
- Decision: [] · unallocated 155
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_215@scope_1299 ($155), ad_214@scope_1299 ($155) (acceptable only if a creative requirement, minimum count or shared cap blocks them); reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($0 + $155 = $155); retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-11-06; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_454']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_214 not met via lexical; ad_215 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_455 — WARN
- Decision: [{"ad_variant_id":"ad_216","scope":{"scope_id":"scope_1301"},"allocation_usd":120}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-11-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_455']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_216 met via lexical; ad_217 not met via lexical | plan (standard): ranked [['ad_216', 'scope_1301']] | write: model rationale=False creative=False

### case_456 — PASS
- Decision: [{"ad_variant_id":"ad_194","scope":{"scope_id":"scope_1303"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-03-26; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_456']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_195 not met via lexical; ad_194 met via lexical | plan (standard): ranked [['ad_194', 'scope_1303']] | write: model rationale=False creative=False

### case_457 — WARN
- Decision: [] · unallocated 150
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_167@scope_189 ($150), ad_71@scope_189 ($150) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $150 = $150); retrieved brief and all 2 case scopes; 15 citations, all known and visible at 2026-05-22; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_457']
- Steps: retrieve: 1/2 eligible scopes, 4 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | inspect: ad_71 not met via lexical; ad_167 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_458 — PASS
- Decision: [{"ad_variant_id":"ad_159","scope":{"scope_id":"scope_169"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_458']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_159', 'scope_169'], ['ad_50', 'scope_169']] | write: model rationale=False creative=False

### case_459 — PASS
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_1306"},"allocation_usd":110}] · unallocated 30
- Verified: budget reconciles ($110 + $30 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 11 citations, all known and visible at 2026-02-22; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {} | inspect: ad_24 met via lexical | plan (standard): ranked [['ad_24', 'scope_1306'], ['ad_25', 'scope_1306']] | write: model rationale=False creative=False

### case_460 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_935"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-06-20; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_935'], ['ad_124', 'scope_935']] | write: model rationale=False creative=False

### case_461 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_560"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-10-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_560'], ['ad_98', 'scope_560']] | write: model rationale=False creative=False

### case_462 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_939"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-12-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_11', 'scope_939']] | write: model rationale=False creative=False

### case_463 — PASS
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_940"},"allocation_usd":62},{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_941"},"allocation_usd":35}] · unallocated 28
- Verified: budget reconciles ($97 + $28 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-09-24; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_92', 'scope_940'], ['ad_93', 'scope_940'], ['ad_93', 'scope_941']] | write: model rationale=False creative=False

### case_464 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_943"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 22 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_11', 'scope_943'], ['ad_09', 'scope_943']] | write: model rationale=False creative=False

### case_465 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_1431"},"allocation_usd":57},{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_1432"},"allocation_usd":88}] · unallocated 10
- Verified: budget reconciles ($145 + $10 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-11-04; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_37', 'scope_1431'], ['ad_38', 'scope_1432']] | write: model rationale=False creative=False

### case_466 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_562"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_11', 'scope_562']] | write: model rationale=False creative=False

### case_467 — PASS
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_945"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-06-03; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_13', 'scope_945'], ['ad_12', 'scope_946']] | write: model rationale=False creative=False

### case_468 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_947"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-06-18; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_123', 'scope_947'], ['ad_124', 'scope_948']] | write: model rationale=False creative=False

### case_469 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_1309"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_37', 'scope_1309'], ['ad_38', 'scope_1309']] | write: model rationale=False creative=False

### case_470 — PASS
- Decision: [] · unallocated 135
- Verified: budget reconciles ($0 + $135 = $135); retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-07-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [] | write: model rationale=False creative=False

### case_471 — PASS
- Decision: [{"ad_variant_id":"ad_153","scope":{"scope_id":"scope_152"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-05-16; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_471']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_153', 'scope_152'], ['ad_33', 'scope_152']] | write: model rationale=False creative=False

### case_472 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_949"},"allocation_usd":62},{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_950"},"allocation_usd":35}] · unallocated 28
- Verified: budget reconciles ($97 + $28 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-12-17; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_51', 'scope_949'], ['ad_50', 'scope_949'], ['ad_51', 'scope_950']] | write: model rationale=False creative=False

### case_473 — PASS
- Decision: [{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_952"},"allocation_usd":77}] · unallocated 78
- Verified: budget reconciles ($77 + $78 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-11-05; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_38', 'scope_952']] | write: model rationale=False creative=False

### case_474 — PASS
- Decision: [{"ad_variant_id":"ad_182","scope":{"scope_id":"scope_231"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-06-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_474']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_182', 'scope_231'], ['ad_123', 'scope_231']] | write: model rationale=False creative=False

### case_477 — PASS
- Decision: [{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_568"},"allocation_usd":116}] · unallocated 14
- Verified: budget reconciles ($116 + $14 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-06-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_12', 'scope_568'], ['ad_13', 'scope_568']] | write: model rationale=False creative=False

### case_479 — PASS
- Decision: [{"ad_variant_id":"ad_181","scope":{"scope_id":"scope_227"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-07-17; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_479']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_181', 'scope_227'], ['ad_117', 'scope_227']] | write: model rationale=False creative=False

### case_480 — PASS
- Decision: [{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_955"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-04-08; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_58', 'scope_955'], ['ad_61', 'scope_956']] | write: model rationale=False creative=False

### case_481 — PASS
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_572"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-10-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_107', 'scope_572'], ['ad_108', 'scope_572']] | write: model rationale=False creative=False

### case_482 — PASS
- Decision: [{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_574"},"allocation_usd":67}] · unallocated 68
- Verified: budget reconciles ($67 + $68 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-07-22; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_102", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_101', 'scope_574']] | write: model rationale=False creative=False

### case_483 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_1312"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_1312'], ['ad_68', 'scope_1312']] | write: model rationale=False creative=False

### case_484 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_957"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 11 citations, all known and visible at 2026-09-18; 2 metric rows match independent recomputation
- Steps: retrieve: 2/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_63', 'scope_957'], ['ad_64', 'scope_959']] | write: model rationale=False creative=False

### case_485 — PASS
- Decision: [{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_1315"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-08-23; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_46', 'scope_1315'], ['ad_47', 'scope_1315']] | write: model rationale=False creative=False

### case_486 — PASS
- Decision: [{"ad_variant_id":"ad_165","scope":{"scope_id":"scope_183"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-09-18; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_486']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_165', 'scope_183'], ['ad_63', 'scope_183']] | write: model rationale=False creative=False

### case_487 — PASS
- Decision: [{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_576"},"allocation_usd":60}] · unallocated 60
- Verified: budget reconciles ($60 + $60 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-01-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_05', 'scope_576']] | write: model rationale=False creative=False

### case_488 — PASS
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_961"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-04-23; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_75', 'scope_961'], ['ad_76', 'scope_962']] | write: model rationale=False creative=False

### case_490 — PASS
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_317"},"allocation_usd":85},{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_318"},"allocation_usd":78}] · unallocated 41
- Verified: budget reconciles ($163 + $41 = $204); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-04-22; 3 metric rows match independent recomputation; test costed at $56 vs $41 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 28, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_75', 'scope_317'], ['ad_76', 'scope_318']] | write: model rationale=False creative=False

### case_491 — PASS
- Decision: [{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_964"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-08-28; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_132', 'scope_964'], ['ad_131', 'scope_964']] | write: model rationale=False creative=False

### case_492 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_967"},"allocation_usd":77}] · unallocated 78
- Verified: budget reconciles ($77 + $78 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-06-18; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_124', 'scope_967']] | write: model rationale=False creative=False

### case_494 — WARN
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_1318"},"allocation_usd":125}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_09', 'scope_1318'], ['ad_11', 'scope_1318']] | write: model rationale=False creative=False

### case_495 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_1433"},"allocation_usd":70},{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_1434"},"allocation_usd":50}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-08-25; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_131", "ad_132"], "cap_usd": 120, "effective_on": "2026-08-24"}]} | plan (standard): ranked [['ad_131', 'scope_1433'], ['ad_132', 'scope_1434']] | write: model rationale=False creative=False

### case_497 — PASS
- Decision: [{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_581"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_113', 'scope_581'], ['ad_114', 'scope_581']] | write: model rationale=False creative=False

### case_498 — PASS
- Decision: [{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_583"},"allocation_usd":72}] · unallocated 73
- Verified: budget reconciles ($72 + $73 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_68', 'scope_583']] | write: model rationale=False creative=False

### case_499 — PASS
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_970"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-03-25; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_41', 'scope_970'], ['ad_42', 'scope_971']] | write: model rationale=False creative=False

### case_500 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_1435"},"allocation_usd":75},{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_1436"},"allocation_usd":55}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-11-11; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_139", "ad_140"], "cap_usd": 130, "effective_on": "2026-11-10"}]} | plan (standard): ranked [['ad_139', 'scope_1435'], ['ad_140', 'scope_1436']] | write: model rationale=False creative=False

### case_501 — PASS
- Decision: [{"ad_variant_id":"ad_164","scope":{"scope_id":"scope_181"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-09-18; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_501']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_164', 'scope_181'], ['ad_63', 'scope_181']] | write: model rationale=False creative=False

### case_502 — PASS
- Decision: [{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_1321"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-01-31; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_01', 'scope_1321'], ['ad_05', 'scope_1321']] | write: model rationale=False creative=False

### case_503 — PASS
- Decision: [{"ad_variant_id":"ad_186","scope":{"scope_id":"scope_246"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-10-09; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_503']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_186', 'scope_246'], ['ad_135', 'scope_246']] | write: model rationale=False creative=False

### case_505 — PASS
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_975"},"allocation_usd":75},{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_976"},"allocation_usd":35}] · unallocated 40
- Verified: budget reconciles ($110 + $40 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-07-15; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_975'], ['ad_118', 'scope_975'], ['ad_118', 'scope_976']] | write: model rationale=False creative=False

### case_507 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_586"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-11-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_37', 'scope_586'], ['ad_38', 'scope_586']] | write: model rationale=False creative=False

### case_510 — PASS
- Decision: [{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_590"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-08-29; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_132', 'scope_590']] | write: model rationale=False creative=False

### case_512 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_980"},"allocation_usd":62},{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_981"},"allocation_usd":35}] · unallocated 28
- Verified: budget reconciles ($97 + $28 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-12-17; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_11', 'scope_980'], ['ad_09', 'scope_980'], ['ad_11', 'scope_981']] | write: model rationale=False creative=False

### case_513 — PASS
- Decision: [{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_1323"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 19 citations, all known and visible at 2026-07-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_102 met via lexical; ad_101 met via lexical | plan (standard): ranked [['ad_102', 'scope_1323']] | write: model rationale=False creative=False

### case_514 — PASS
- Decision: [{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_983"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-09-24; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_93', 'scope_983']] | write: model rationale=False creative=False

### case_515 — PASS
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_1437"},"allocation_usd":85},{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_1438"},"allocation_usd":65}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 12 citations, all known and visible at 2026-05-19; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_72", "ad_71"], "cap_usd": 150, "effective_on": "2026-05-18"}]} | plan (standard): ranked [['ad_72', 'scope_1437'], ['ad_71', 'scope_1438']] | write: model rationale=False creative=False

### case_516 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_1325"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "AirPods Max 2 creative"} | inspect: ad_09 not met via lexical; ad_11 met via lexical | plan (standard): ranked [['ad_11', 'scope_1325']] | write: model rationale=False creative=False

### case_517 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_1328"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_33', 'scope_1328'], ['ad_34', 'scope_1328']] | write: model rationale=False creative=False

### case_518 — PASS
- Decision: [{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_594"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-07; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_127', 'scope_594'], ['ad_128', 'scope_594']] | write: model rationale=False creative=False

### case_519 — PASS
- Decision: [{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_984"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 13 citations, all known and visible at 2026-02-21; 3 metric rows match independent recomputation
- Steps: retrieve: 3/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_24', 'scope_984'], ['ad_25', 'scope_986']] | write: model rationale=False creative=False

### case_520 — PASS
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_596"},"allocation_usd":123}] · unallocated 7
- Verified: budget reconciles ($123 + $7 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-06-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_13', 'scope_596'], ['ad_12', 'scope_596']] | write: model rationale=False creative=False

### case_521 — PASS
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_598"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 24 citations, all known and visible at 2026-04-26; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_75', 'scope_598'], ['ad_76', 'scope_598']] | write: model rationale=False creative=False

### case_522 — PASS
- Decision: [{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_600"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-09-23; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_93', 'scope_600']] | write: model rationale=False creative=False

### case_523 — WARN
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_1439"},"allocation_usd":70},{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_1440"},"allocation_usd":35}] · unallocated 15
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_86@scope_1440 ($15) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($105 + $15 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 30 citations, all known and visible at 2026-11-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {"shared_caps": [{"ad_ids": ["ad_85", "ad_86"], "cap_usd": 105, "effective_on": "2026-11-16"}]} | plan (standard): ranked [['ad_85', 'scope_1439'], ['ad_86', 'scope_1440']] | write: model rationale=False creative=False

### case_525 — PASS
- Decision: [{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_601"},"allocation_usd":70}] · unallocated 70
- Verified: budget reconciles ($70 + $70 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-10-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_107", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_108', 'scope_601']] | write: model rationale=False creative=False

### case_526 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_990"},"allocation_usd":65},{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_991"},"allocation_usd":35}] · unallocated 30
- Verified: budget reconciles ($100 + $30 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-10-15; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_990'], ['ad_98', 'scope_990'], ['ad_98', 'scope_991']] | write: model rationale=False creative=False

### case_528 — PASS
- Decision: [{"ad_variant_id":"ad_174","scope":{"scope_id":"scope_211"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-10-17; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_528']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_174', 'scope_211'], ['ad_97', 'scope_211']] | write: model rationale=False creative=False

### case_529 — PASS
- Decision: [{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_994"},"allocation_usd":62},{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_995"},"allocation_usd":35}] · unallocated 28
- Verified: budget reconciles ($97 + $28 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-09-24; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_93', 'scope_994'], ['ad_92', 'scope_994'], ['ad_93', 'scope_995']] | write: model rationale=False creative=False

### case_531 — PASS
- Decision: [{"ad_variant_id":"ad_177","scope":{"scope_id":"scope_219"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-10-24; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_531']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_177', 'scope_219'], ['ad_107', 'scope_219']] | write: model rationale=False creative=False

### case_532 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_1441"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 20 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"value_per_outcome_by_ad": {"ad_09": 18, "ad_11": 25}} | plan (standard): ranked [['ad_11', 'scope_1441'], ['ad_09', 'scope_1441']] | write: model rationale=False creative=False

### case_533 — PASS
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_1442"},"allocation_usd":60},{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_1443"},"allocation_usd":90}] · unallocated 10
- Verified: budget reconciles ($150 + $10 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-03-24; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_41', 'scope_1442'], ['ad_42', 'scope_1443']] | write: model rationale=False creative=False

### case_534 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_1331"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-08-29; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_131', 'scope_1331'], ['ad_132', 'scope_1331']] | write: model rationale=False creative=False

### case_535 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_605"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-09-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_63', 'scope_605'], ['ad_64', 'scope_605']] | write: model rationale=False creative=False

### case_536 — PASS
- Decision: [{"ad_variant_id":"ad_204","scope":{"scope_id":"scope_1333"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 34 citations, all known and visible at 2026-10-23; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_536']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_205 not met via lexical; ad_204 met via lexical | plan (standard): ranked [['ad_204', 'scope_1333']] | write: model rationale=False creative=False

### case_537 — PASS
- Decision: [{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_996"},"allocation_usd":65},{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_997"},"allocation_usd":35}] · unallocated 30
- Verified: budget reconciles ($100 + $30 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-01-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_55', 'scope_996'], ['ad_54', 'scope_996'], ['ad_55', 'scope_997']] | write: model rationale=False creative=False

### case_538 — PASS
- Decision: [{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_999"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 26 citations, all known and visible at 2026-12-12; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_23', 'scope_999'], ['ad_21', 'scope_999']] | write: model rationale=False creative=False

### case_539 — PASS
- Decision: [{"ad_variant_id":"ad_143","scope":{"scope_id":"scope_127"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-01-30; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_539']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_143', 'scope_127'], ['ad_01', 'scope_127']] | write: model rationale=False creative=False

### case_541 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_250"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 11 citations, all known and visible at 2026-11-14; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_541']
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_139', 'scope_250'], ['ad_187', 'scope_250']] | write: model rationale=False creative=False

### case_542 — PASS
- Decision: [{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_606"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 27 citations, all known and visible at 2026-10-25; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_108', 'scope_606']] | write: model rationale=False creative=False

### case_543 — PASS
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_1003"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 28 citations, all known and visible at 2026-11-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_85', 'scope_1003'], ['ad_86', 'scope_1003']] | write: model rationale=False creative=False

### case_544 — PASS
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_1006"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 29 citations, all known and visible at 2026-07-15; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_1006'], ['ad_118', 'scope_1007']] | write: model rationale=False creative=False

### case_545 — PASS
- Decision: [{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_608"},"allocation_usd":65}] · unallocated 65
- Verified: budget reconciles ($65 + $65 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-10-14; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 9} | plan (standard): ranked [['ad_98', 'scope_608']] | write: model rationale=False creative=False

### case_546 — PASS
- Decision: [{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_1008"},"allocation_usd":72},{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_1009"},"allocation_usd":35}] · unallocated 38
- Verified: budget reconciles ($107 + $38 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-03-12; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_29', 'scope_1008'], ['ad_28', 'scope_1008'], ['ad_29', 'scope_1009']] | write: model rationale=False creative=False

### case_547 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1011"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-06-20; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_124', 'scope_1011'], ['ad_123', 'scope_1011']] | write: model rationale=False creative=False

### case_548 — PASS
- Decision: [{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_609"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-06; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_113', 'scope_609'], ['ad_114', 'scope_609']] | write: model rationale=False creative=False

### case_550 — PASS
- Decision: [{"ad_variant_id":"ad_145","scope":{"scope_id":"scope_131"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 22 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_550']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_145', 'scope_131'], ['ad_09', 'scope_131']] | write: model rationale=False creative=False

### case_551 — PASS
- Decision: [{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_613"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-10-10; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_136', 'scope_613']] | write: model rationale=False creative=False

### case_552 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_1013"},"allocation_usd":70},{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_1014"},"allocation_usd":35}] · unallocated 35
- Verified: budget reconciles ($105 + $35 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-09-16; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_63', 'scope_1013'], ['ad_64', 'scope_1013'], ['ad_64', 'scope_1014']] | write: model rationale=False creative=False

### case_553 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_615"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-11-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_139', 'scope_615'], ['ad_140', 'scope_615']] | write: model rationale=False creative=False

### case_554 — PASS
- Decision: [{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_617"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-02-06; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_114', 'scope_617'], ['ad_113', 'scope_617']] | write: model rationale=False creative=False

### case_555 — PASS
- Decision: [{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_619"},"allocation_usd":70}] · unallocated 70
- Verified: budget reconciles ($70 + $70 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-09-15; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_64', 'scope_619']] | write: model rationale=False creative=False

### case_556 — PASS
- Decision: [{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_1015"},"allocation_usd":72},{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_1016"},"allocation_usd":35}] · unallocated 38
- Verified: budget reconciles ($107 + $38 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-03-12; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_28', 'scope_1015'], ['ad_29', 'scope_1015'], ['ad_29', 'scope_1016']] | write: model rationale=False creative=False

### case_557 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_1018"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_51', 'scope_1018']] | write: model rationale=False creative=False

### case_559 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_622"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_51', 'scope_622']] | write: model rationale=False creative=False

### case_561 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_187"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_561']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_187']] | write: model rationale=False creative=False

### case_562 — PASS
- Decision: [{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_623"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-01-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_54', 'scope_623'], ['ad_55', 'scope_623']] | write: model rationale=False creative=False

### case_565 — PASS
- Decision: [{"ad_variant_id":"ad_184","scope":{"scope_id":"scope_239"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-08-28; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_565']
- Steps: retrieve: 1/2 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_184', 'scope_239'], ['ad_131', 'scope_239']] | write: model rationale=False creative=False

### case_567 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_1025"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-11-05; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_37', 'scope_1025'], ['ad_38', 'scope_1026']] | write: model rationale=False creative=False

### case_568 — PASS
- Decision: [{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_627"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_09', 'scope_627'], ['ad_11', 'scope_627']] | write: model rationale=False creative=False

### case_569 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_1444"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 8 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"value_per_outcome_by_ad": {"ad_50": 18, "ad_51": 25}} | plan (standard): ranked [['ad_51', 'scope_1444'], ['ad_50', 'scope_1444']] | write: model rationale=False creative=False

### case_570 — PASS
- Decision: [{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_1335"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-06-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_13 met via lexical; ad_12 met via lexical | plan (standard): ranked [['ad_12', 'scope_1335'], ['ad_13', 'scope_1335']] | write: model rationale=False creative=False

### case_571 — PASS
- Decision: [{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_628"},"allocation_usd":67}] · unallocated 68
- Verified: budget reconciles ($67 + $68 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 22 citations, all known and visible at 2026-12-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_21", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_23', 'scope_628']] | write: model rationale=False creative=False

### case_572 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_1337"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-08-27; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "first sandbox publish walkthrough copy"} | inspect: ad_131 met via lexical; ad_132 not met via lexical | plan (standard): ranked [['ad_131', 'scope_1337']] | write: model rationale=False creative=False

### case_573 — PASS
- Decision: [{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_1340"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-02-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_113', 'scope_1340'], ['ad_114', 'scope_1340']] | write: model rationale=False creative=False

### case_574 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_1027"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-05-14; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_33', 'scope_1027'], ['ad_34', 'scope_1028']] | write: model rationale=False creative=False

### case_575 — PASS
- Decision: [{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_1029"},"allocation_usd":75},{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_1030"},"allocation_usd":35}] · unallocated 40
- Verified: budget reconciles ($110 + $40 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-05-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_34', 'scope_1029'], ['ad_33', 'scope_1029'], ['ad_34', 'scope_1030']] | write: model rationale=False creative=False

### case_576 — PASS
- Decision: [{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_1032"},"allocation_usd":67}] · unallocated 68
- Verified: budget reconciles ($67 + $68 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-04-08; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_61', 'scope_1032']] | write: model rationale=False creative=False

### case_577 — PASS
- Decision: [{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_630"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_51', 'scope_630']] | write: model rationale=False creative=False

### case_578 — PASS
- Decision: [{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_632"},"allocation_usd":70}] · unallocated 70
- Verified: budget reconciles ($70 + $70 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-10-21; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"conditional_test": {"ad_id": "ad_107", "condition": "settled qualifying count is zero"}} | plan (standard): ranked [['ad_108', 'scope_632']] | write: model rationale=False creative=False

### case_579 — WARN
- Decision: [{"ad_variant_id":"ad_210","scope":{"scope_id":"scope_1342"},"allocation_usd":140}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-02-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_579']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_211 not met via lexical; ad_210 met via lexical | plan (standard): ranked [['ad_210', 'scope_1342']] | write: model rationale=False creative=False

### case_580 — PASS
- Decision: [{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_634"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-07-05; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_82', 'scope_634']] | write: model rationale=False creative=False

### case_581 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_1344"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-18; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "festive get-together multipack video"} | inspect: ad_67 met via lexical; ad_68 not met via lexical | plan (standard): ranked [['ad_67', 'scope_1344']] | write: model rationale=False creative=False

### case_582 — PASS
- Decision: [{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_1347"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 4 case scopes; 11 citations, all known and visible at 2026-05-23; 2 metric rows match independent recomputation
- Steps: retrieve: 2/4 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_72', 'scope_1347'], ['ad_71', 'scope_1348']] | write: model rationale=False creative=False

### case_584 — PASS
- Decision: [{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_1033"},"allocation_usd":80},{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_1034"},"allocation_usd":35}] · unallocated 45
- Verified: budget reconciles ($115 + $45 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-03-25; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_42', 'scope_1033'], ['ad_41', 'scope_1033'], ['ad_42', 'scope_1034']] | write: model rationale=False creative=False

### case_585 — PASS
- Decision: [{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_1035"},"allocation_usd":75},{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_1036"},"allocation_usd":35}] · unallocated 40
- Verified: budget reconciles ($110 + $40 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 32 citations, all known and visible at 2026-07-15; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_118', 'scope_1035'], ['ad_117', 'scope_1035'], ['ad_118', 'scope_1036']] | write: model rationale=False creative=False

### case_586 — PASS
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_638"},"allocation_usd":139}] · unallocated 16
- Verified: budget reconciles ($139 + $16 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-04-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 3 visible limits (0 hidden after cutoff) | interpret (rules): {"booking_mode": "single_block"} | plan (single_block): ranked [['ad_75', 'scope_638'], ['ad_76', 'scope_638']] | write: model rationale=False creative=False

### case_587 — PASS
- Decision: [{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_1351"},"allocation_usd":135}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-04-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_58', 'scope_1351'], ['ad_61', 'scope_1351']] | write: model rationale=False creative=False

### case_588 — WARN
- Decision: [] · unallocated 125
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_219@scope_1353 ($125), ad_218@scope_1353 ($125) (acceptable only if a creative requirement, minimum count or shared cap blocks them); reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($0 + $125 = $125); retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-09-25; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_588']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_219 not met via lexical; ad_218 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_589 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1037"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-12-17; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_1037'], ['ad_51', 'scope_1038']] | write: model rationale=False creative=False

### case_590 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_640"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 9 citations, all known and visible at 2026-08-29; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_131', 'scope_640'], ['ad_132', 'scope_640']] | write: model rationale=False creative=False

### case_591 — PASS
- Decision: [{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1039"},"allocation_usd":77},{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1040"},"allocation_usd":35}] · unallocated 43
- Verified: budget reconciles ($112 + $43 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-06-18; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_124', 'scope_1039'], ['ad_123', 'scope_1039'], ['ad_124', 'scope_1040']] | write: model rationale=False creative=False

### case_592 — PASS
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_315"},"allocation_usd":69},{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_316"},"allocation_usd":78}] · unallocated 57
- Verified: budget reconciles ($147 + $57 = $204); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-04-22; 3 metric rows match independent recomputation; test costed at $56 vs $57 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 28, "arms": 2, "setup_fee_usd": 0}} | plan (standard): ranked [['ad_75', 'scope_315'], ['ad_76', 'scope_316']] | write: model rationale=False creative=False

### case_593 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_1041"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-14; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_139', 'scope_1041'], ['ad_140', 'scope_1041']] | write: model rationale=False creative=False

### case_595 — PASS
- Decision: [{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_1355"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 12 citations, all known and visible at 2026-05-21; 2 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "Panchvati, Nashik parlour wording and storefront creative"} | inspect: ad_71 met via lexical; ad_72 met via lexical | plan (standard): ranked [['ad_71', 'scope_1355'], ['ad_72', 'scope_1356']] | write: model rationale=False creative=False

### case_596 — PASS
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_162"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 23 citations, all known and visible at 2026-03-27; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_596']
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_41', 'scope_162'], ['ad_156', 'scope_162']] | write: model rationale=False creative=False

### case_597 — PASS
- Decision: [{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_642"},"allocation_usd":62}] · unallocated 63
- Verified: budget reconciles ($62 + $63 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 21 citations, all known and visible at 2026-12-16; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_11', 'scope_642']] | write: model rationale=False creative=False

### case_598 — PASS
- Decision: [{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_303"},"allocation_usd":60},{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_304"},"allocation_usd":82}] · unallocated 65
- Verified: budget reconciles ($142 + $65 = $207); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-05-13; 3 metric rows match independent recomputation; test costed at $56 vs $65 available
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"test_pricing": {"per_arm_usd": 20, "arms": 2, "setup_fee_usd": 16}} | plan (standard): ranked [['ad_33', 'scope_303'], ['ad_34', 'scope_304']] | write: model rationale=False creative=False

### case_599 — WARN
- Decision: [] · unallocated 135
- Warnings: decision: unallocated budget while settled passing pairs have room: ad_61@scope_1358 ($135), ad_58@scope_1358 ($135) (acceptable only if a creative requirement, minimum count or shared cap blocks them)
- Verified: budget reconciles ($0 + $135 = $135); retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-04-09; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "calendar-first text proof with no checklist"} | inspect: ad_58 not met via lexical; ad_61 not met via lexical | plan (standard): ranked [] | write: model rationale=False creative=False

### case_600 — PASS
- Decision: [{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_1445"},"allocation_usd":50},{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_1446"},"allocation_usd":80}] · unallocated 10
- Verified: budget reconciles ($130 + $10 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-09-15; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_63', 'scope_1445'], ['ad_64', 'scope_1446']] | write: model rationale=False creative=False

### case_601 — WARN
- Decision: [{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_1361"},"allocation_usd":130}] · unallocated 0
- Warnings: reasoning: request asks for a cited creative detail but no reference given
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 21 citations, all known and visible at 2026-06-06; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_13', 'scope_1361'], ['ad_12', 'scope_1361']] | write: model rationale=False creative=False

### case_602 — PASS
- Decision: [{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_1047"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-08-28; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_131', 'scope_1047'], ['ad_132', 'scope_1047']] | write: model rationale=False creative=False

### case_603 — PASS
- Decision: [{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_1050"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-12-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_67', 'scope_1050'], ['ad_68', 'scope_1050']] | write: model rationale=False creative=False

### case_604 — PASS
- Decision: [{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_644"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-05-21; 2 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_71', 'scope_644'], ['ad_72', 'scope_643']] | write: model rationale=False creative=False

### case_605 — PASS
- Decision: [{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_1053"},"allocation_usd":72},{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_1054"},"allocation_usd":35}] · unallocated 38
- Verified: budget reconciles ($107 + $38 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-12-17; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_68', 'scope_1053'], ['ad_67', 'scope_1053'], ['ad_68', 'scope_1054']] | write: model rationale=False creative=False

### case_606 — PASS
- Decision: [{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1364"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-12-20; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_50', 'scope_1364'], ['ad_51', 'scope_1364']] | write: model rationale=False creative=False

### case_607 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_1367"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 10 citations, all known and visible at 2026-11-08; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_37', 'scope_1367'], ['ad_38', 'scope_1367']] | write: model rationale=False creative=False

### case_608 — PASS
- Decision: [{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_1056"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-03-14; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_29', 'scope_1056'], ['ad_28', 'scope_1056']] | write: model rationale=False creative=False

### case_609 — PASS
- Decision: [{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_646"},"allocation_usd":65}] · unallocated 65
- Verified: budget reconciles ($65 + $65 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-11-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_140', 'scope_646']] | write: model rationale=False creative=False

### case_610 — PASS
- Decision: [{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1369"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-06-19; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {"creative_requirement": "Coastal Collection open-ear earbuds still"} | inspect: ad_123 met via lexical; ad_124 not met via lexical | plan (standard): ranked [['ad_123', 'scope_1369']] | write: model rationale=False creative=False

### case_611 — PASS
- Decision: [{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_1058"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 14 citations, all known and visible at 2026-10-09; 4 metric rows match independent recomputation
- Steps: retrieve: 2/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_135', 'scope_1058'], ['ad_136', 'scope_1058']] | write: model rationale=False creative=False

### case_612 — PASS
- Decision: [{"ad_variant_id":"ad_197","scope":{"scope_id":"scope_1371"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-03-13; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_612']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_196 not met via lexical; ad_197 met via lexical | plan (standard): ranked [['ad_197', 'scope_1371']] | write: model rationale=False creative=False

### case_613 — PASS
- Decision: [{"ad_variant_id":"ad_180","scope":{"scope_id":"scope_225"},"allocation_usd":145}] · unallocated 0
- Verified: budget reconciles ($145 + $0 = $145); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 10 citations, all known and visible at 2026-02-07; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_613']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_180', 'scope_225'], ['ad_113', 'scope_225']] | write: model rationale=False creative=False

### case_614 — PASS
- Decision: [{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_1373"},"allocation_usd":116},{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_1373"},"allocation_usd":19}] · unallocated 0
- Verified: budget reconciles ($135 + $0 = $135); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-12-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_21 met via lexical; ad_23 met via lexical | plan (standard): ranked [['ad_21', 'scope_1373'], ['ad_23', 'scope_1373']] | write: model rationale=False creative=False

### case_617 — PASS
- Decision: [{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_1066"},"allocation_usd":125}] · unallocated 0
- Verified: budget reconciles ($125 + $0 = $125); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 23 citations, all known and visible at 2026-09-24; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_92', 'scope_1066'], ['ad_93', 'scope_1067']] | write: model rationale=False creative=False

### case_618 — PASS
- Decision: [{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_1447"},"allocation_usd":95},{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_1448"},"allocation_usd":65}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-03-24; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_41', 'scope_1447'], ['ad_42', 'scope_1448']] | write: model rationale=False creative=False

### case_619 — PASS
- Decision: [{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_647"},"allocation_usd":80}] · unallocated 80
- Verified: budget reconciles ($80 + $80 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-07-01; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_82', 'scope_647']] | write: model rationale=False creative=False

### case_620 — PASS
- Decision: [{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_1068"},"allocation_usd":70},{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_1069"},"allocation_usd":35}] · unallocated 35
- Verified: budget reconciles ($105 + $35 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-09-16; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 2 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_64', 'scope_1068'], ['ad_63', 'scope_1068'], ['ad_64', 'scope_1069']] | write: model rationale=False creative=False

### case_621 — PASS
- Decision: [{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_648"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 27 citations, all known and visible at 2026-11-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 11} | plan (standard): ranked [['ad_85', 'scope_648'], ['ad_86', 'scope_648']] | write: model rationale=False creative=False

### case_622 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_1070"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-10-15; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_1070'], ['ad_98', 'scope_1071']] | write: model rationale=False creative=False

### case_624 — PASS
- Decision: [{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_1074"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 28 citations, all known and visible at 2026-07-17; 2 metric rows match independent recomputation
- Steps: retrieve: 1/3 eligible scopes, 6 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_117', 'scope_1074'], ['ad_118', 'scope_1074']] | write: model rationale=False creative=False

### case_625 — PASS
- Decision: [{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_1375"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-04-24; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_75 met via lexical; ad_76 met via lexical | plan (standard): ranked [['ad_75', 'scope_1375'], ['ad_76', 'scope_1375']] | write: model rationale=False creative=False

### case_626 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_649"},"allocation_usd":160}] · unallocated 0
- Verified: budget reconciles ($160 + $0 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 11 citations, all known and visible at 2026-07-03; 2 metric rows match independent recomputation
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 2 visible limits (1 hidden after cutoff) | interpret (rules): {"booking_mode": "single_reservation"} | plan (single_reservation): ranked [['ad_81', 'scope_649'], ['ad_82', 'scope_649']] | write: model rationale=False creative=False

### case_627 — PASS
- Decision: [{"ad_variant_id":"ad_203","scope":{"scope_id":"scope_1377"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 16 citations, all known and visible at 2026-11-13; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_627']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 4 visible limits (2 hidden after cutoff) | interpret (rules): {} | inspect: ad_202 not met via lexical; ad_203 met via lexical | plan (standard): ranked [['ad_203', 'scope_1377']] | write: model rationale=False creative=False

### case_628 — PASS
- Decision: [{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_1449"},"allocation_usd":60},{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_1450"},"allocation_usd":90}] · unallocated 10
- Verified: budget reconciles ($150 + $10 = $160); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-07-01; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_81', 'scope_1449'], ['ad_82', 'scope_1450']] | write: model rationale=False creative=False

### case_629 — PASS
- Decision: [{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_1078"},"allocation_usd":77}] · unallocated 78
- Verified: budget reconciles ($77 + $78 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 26 citations, all known and visible at 2026-04-23; 2 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 2 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_76', 'scope_1078']] | write: model rationale=False creative=False

### case_631 — PASS
- Decision: [{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_1451"},"allocation_usd":80},{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_1452"},"allocation_usd":50}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 14 citations, all known and visible at 2026-10-14; 3 metric rows match independent recomputation
- Steps: retrieve: 2/2 eligible scopes, 3 deliveries, 3 visible limits (1 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_97', 'scope_1451'], ['ad_98', 'scope_1452']] | write: model rationale=False creative=False

### case_632 — PASS
- Decision: [{"ad_variant_id":"ad_168","scope":{"scope_id":"scope_194"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 25 citations, all known and visible at 2026-04-25; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_632']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_168', 'scope_194'], ['ad_75', 'scope_194']] | write: model rationale=False creative=False

### case_634 — PASS
- Decision: [{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_653"},"allocation_usd":155}] · unallocated 0
- Verified: budget reconciles ($155 + $0 = $155); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-11-04; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 8} | plan (standard): ranked [['ad_37', 'scope_653'], ['ad_38', 'scope_653']] | write: model rationale=False creative=False

### case_635 — PASS
- Decision: [{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_654"},"allocation_usd":130}] · unallocated 0
- Verified: budget reconciles ($130 + $0 = $130); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 1 case scopes; 9 citations, all known and visible at 2026-11-11; 2 metric rows match independent recomputation
- Steps: retrieve: 1/1 eligible scopes, 2 deliveries, 1 visible limits (0 hidden after cutoff) | interpret (rules): {"min_confirmed_outcomes": 10} | plan (standard): ranked [['ad_139', 'scope_654'], ['ad_140', 'scope_654']] | write: model rationale=False creative=False

### case_638 — PASS
- Decision: [{"ad_variant_id":"ad_188","scope":{"scope_id":"scope_1453"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 13 citations, all known and visible at 2026-05-22; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_638']
- Steps: retrieve: 1/2 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_188', 'scope_1453'], ['ad_71', 'scope_1453']] | write: model rationale=False creative=False

### case_639 — PASS
- Decision: [{"ad_variant_id":"ad_188","scope":{"scope_id":"scope_1455"},"allocation_usd":150}] · unallocated 0
- Verified: budget reconciles ($150 + $0 = $150); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 3 case scopes; 13 citations, all known and visible at 2026-05-22; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_639']
- Steps: retrieve: 1/3 eligible scopes, 4 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_188', 'scope_1455'], ['ad_71', 'scope_1455']] | write: model rationale=False creative=False

### case_640 — PASS
- Decision: [{"ad_variant_id":"ad_189","scope":{"scope_id":"scope_1458"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-11-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_640']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_189', 'scope_1458'], ['ad_85', 'scope_1458']] | write: model rationale=False creative=False

### case_641 — PASS
- Decision: [{"ad_variant_id":"ad_190","scope":{"scope_id":"scope_1460"},"allocation_usd":120}] · unallocated 0
- Verified: budget reconciles ($120 + $0 = $120); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-11-20; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_641']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_190', 'scope_1460'], ['ad_85', 'scope_1460']] | write: model rationale=False creative=False

### case_642 — PASS
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_1462"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-10-24; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_642']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_107', 'scope_1462']] | write: model rationale=False creative=False

### case_643 — PASS
- Decision: [{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_1464"},"allocation_usd":140}] · unallocated 0
- Verified: budget reconciles ($140 + $0 = $140); every funded pair is eligible, within caps, settled and inside the secondary limit; retrieved brief and all 2 case scopes; 28 citations, all known and visible at 2026-10-24; 2 metric rows match independent recomputation; analyzed completed comparison(s) ['ab-test_643']
- Steps: retrieve: 1/2 eligible scopes, 3 deliveries, 0 visible limits (0 hidden after cutoff) | interpret (rules): {} | plan (standard): ranked [['ad_107', 'scope_1464']] | write: model rationale=False creative=False

