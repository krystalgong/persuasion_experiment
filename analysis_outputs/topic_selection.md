# Topic selection record

Generated 2026-11-24 22:12. Selected: **PHONE, HIRE, FACE, PLEX, ORGAN**.

Criteria: appeal distinctiveness (PI-based; weight 2 on cross-validated appeal prediction), matchability of the six conditions, and shortlist quality. Ranks are combined as a weighted mean; robustness is checked under alternative weightings.

| topic_id | topic_name | rank | topic_score | times_in_top5 | pi_sep_acc | pi_margin_short | pi_hit_six | match_cost | soft_flag_rate_short | eligible_rate | selected |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PLEX | Permit small multifamily housing | 1 | 1.909 | 8 / 8 | 0.707 | 0.656 | 1.0 | 5.758 | 0.233 | 1.0 | True |
| DST | Permanent daylight saving time | 2 | 3.545 | 8 / 8 | 0.683 | 0.569 | 1.0 | 7.192 | 0.467 | 1.0 | False |
| HIRE | AI assistance in reviewing job applications | 3 | 3.545 | 8 / 8 | 0.66 | 0.558 | 0.667 | 4.245 | 0.2 | 1.0 | True |
| FACE | Facial recognition at large public events | 4 | 3.636 | 8 / 8 | 0.669 | 0.63 | 0.5 | 5.042 | 0.433 | 1.0 | True |
| PHONE | All-day school cellphone restrictions | 5 | 4.273 | 8 / 8 | 0.484 | 0.595 | 0.833 | 4.962 | 0.333 | 0.991 | True |
| ORGAN | Soft opt-out organ donation | 6 | 5.091 | 0 / 8 | 0.585 | 0.442 | 0.667 | 5.154 | 0.467 | 1.0 | True |
| GEO | Public funding for solar-geoengineering research | 7 | 6.0 | 0 / 8 | 0.486 | 0.428 | 0.667 | 6.465 | 0.467 | 1.0 | False |

## Dropped topics
- **DST** (Permanent daylight saving time), rank 2, in the top 5 under 8 / 8 weightings: intended-appeal margin 0.57 (median 0.57); soft flags 0.47/text (median 0.43)
- **GEO** (Public funding for solar-geoengineering research), rank 7, in the top 5 under 0 / 8 weightings: appeal prediction accuracy 0.49 (median 0.66); intended-appeal margin 0.43 (median 0.57); soft flags 0.47/text (median 0.43)

## Robustness
Topics dropped under each weighting:

| index | dropped |
|---|---|
| default | ORGAN, GEO |
| equal_weights | ORGAN, GEO |
| distinctiveness_only | ORGAN, GEO |
| without_pi_sep_acc | ORGAN, GEO |
| without_pi_margin_short | ORGAN, GEO |
| without_pi_hit_six | ORGAN, GEO |
| without_match_cost | ORGAN, GEO |
| without_soft_flag_rate_short | ORGAN, GEO |

Default ranking top 5: PLEX, DST, HIRE, FACE, PHONE; the decision DIFFERS from it.

Caveat: lexicon PI separates appeals only modestly (accuracy 0.34-0.62 vs chance 0.33). §8 re-tests the selected topics with an LLM reader.