# Topic selection record

Generated 2026-11-24 12:57. Selected: **PHONE, HIRE, FACE, PLEX, ORGAN**.

Criteria: appeal distinctiveness (PI-based; weight 2 on cross-validated appeal prediction), matchability of the six conditions, and shortlist quality. Ranks are combined as a weighted mean; robustness is checked under alternative weightings.

| topic_id | topic_name | rank | topic_score | times_in_top5 | pi_sep_acc | pi_margin_short | pi_hit_six | match_cost | soft_flag_rate_short | eligible_rate | selected |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HIRE | AI assistance in reviewing job applications | 1 | 2.364 | 8 / 8 | 0.627 | 0.505 | 0.833 | 4.977 | 0.033 | 0.833 | True |
| PLEX | Permit small multifamily housing | 2 | 2.545 | 8 / 8 | 0.689 | 0.585 | 0.667 | 6.775 | 0.133 | 0.787 | True |
| FACE | Facial recognition at large public events | 3 | 3.818 | 8 / 8 | 0.583 | 0.543 | 0.5 | 5.44 | 0.167 | 0.62 | True |
| PHONE | All-day school cellphone restrictions | 4 | 4.182 | 8 / 8 | 0.529 | 0.538 | 0.667 | 5.938 | 0.2 | 0.824 | True |
| DST | Permanent daylight saving time | 5 | 4.682 | 6 / 8 | 0.673 | 0.37 | 0.5 | 7.637 | 0.1 | 0.769 | False |
| ORGAN | Soft opt-out organ donation | 6 | 4.773 | 2 / 8 | 0.472 | 0.411 | 0.667 | 6.346 | 0.1 | 0.583 | True |
| GEO | Public funding for solar-geoengineering research | 7 | 5.636 | 0 / 8 | 0.454 | 0.386 | 0.833 | 6.821 | 0.367 | 0.778 | False |

## Dropped topics
- **DST** (Permanent daylight saving time), rank 5, in the top 5 under 6 / 8 weightings: intended-appeal margin 0.37 (median 0.51)
- **GEO** (Public funding for solar-geoengineering research), rank 7, in the top 5 under 0 / 8 weightings: appeal prediction accuracy 0.45 (median 0.58); intended-appeal margin 0.39 (median 0.51); soft flags 0.37/text (median 0.13)

## Robustness
Topics dropped under each weighting:

| index | dropped |
|---|---|
| default | ORGAN, GEO |
| equal_weights | DST, GEO |
| distinctiveness_only | ORGAN, GEO |
| without_pi_sep_acc | DST, GEO |
| without_pi_margin_short | ORGAN, GEO |
| without_pi_hit_six | ORGAN, GEO |
| without_match_cost | ORGAN, GEO |
| without_soft_flag_rate_short | ORGAN, GEO |

Default ranking top 5: HIRE, PLEX, FACE, PHONE, DST; the decision DIFFERS from it.

Caveat: lexicon PI separates appeals only modestly (accuracy 0.34-0.62 vs chance 0.33). §8 re-tests the selected topics with an LLM reader.