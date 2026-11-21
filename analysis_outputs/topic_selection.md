# Topic selection record

Generated 2026-11-21 11:31. Selected: **PHONE, HIRE, FACE, PLEX, ORGAN**.

Criteria: appeal distinctiveness (PI-based; weight 2 on cross-validated appeal prediction), matchability of the six conditions, and shortlist quality. Ranks are combined as a weighted mean; robustness is checked under alternative weightings.

| topic_id | topic_name | rank | topic_score | times_in_top5 | pi_sep_acc | pi_margin_short | pi_hit_six | match_cost | soft_flag_rate_short | eligible_rate | selected |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PHONE | All-day school cellphone restrictions | 1 | 1.773 | 8 / 8 | 0.593 | 0.466 | 0.667 | 5.821 | 0.167 | 0.852 | True |
| HIRE | AI assistance in reviewing job applications | 2 | 2.818 | 8 / 8 | 0.62 | 0.386 | 0.5 | 6.47 | 0.533 | 0.815 | True |
| FACE | Facial recognition at large public events | 3 | 4.0 | 8 / 8 | 0.53 | 0.487 | 0.5 | 6.24 | 0.567 | 0.741 | True |
| PLEX | Permit small multifamily housing | 4 | 4.227 | 8 / 8 | 0.56 | 0.342 | 0.5 | 6.712 | 0.167 | 0.796 | True |
| ORGAN | Soft opt-out organ donation | 5 | 4.545 | 6 / 8 | 0.564 | 0.372 | 0.333 | 8.009 | 0.433 | 0.824 | True |
| DST | Permanent daylight saving time | 6 | 4.818 | 2 / 8 | 0.536 | 0.269 | 0.333 | 5.065 | 0.633 | 0.796 | False |
| GEO | Public funding for solar-geoengineering research | 7 | 5.818 | 0 / 8 | 0.339 | 0.193 | 0.5 | 6.452 | 0.8 | 0.731 | False |

## Dropped topics
- **DST** (Permanent daylight saving time), rank 6, in the top 5 under 2 / 8 weightings: appeal prediction accuracy 0.54 (median 0.56); intended-appeal margin 0.27 (median 0.37); soft flags 0.63/text (median 0.53); note: easy to match (cost 5.1)
- **GEO** (Public funding for solar-geoengineering research), rank 7, in the top 5 under 0 / 8 weightings: appeal prediction accuracy 0.34 (median 0.56); intended-appeal margin 0.19 (median 0.37); soft flags 0.80/text (median 0.53); note: easy to match (cost 6.5)

## Robustness
Topics dropped under each weighting:

| index | dropped |
|---|---|
| default | DST, GEO |
| equal_weights | DST, GEO |
| distinctiveness_only | DST, GEO |
| without_pi_sep_acc | ORGAN, GEO |
| without_pi_margin_short | ORGAN, GEO |
| without_pi_hit_six | DST, GEO |
| without_match_cost | DST, GEO |
| without_soft_flag_rate_short | DST, GEO |

Default ranking top 5: PHONE, HIRE, FACE, PLEX, ORGAN; the decision matches it.

Caveat: lexicon PI separates appeals only modestly (accuracy 0.34-0.62 vs chance 0.33). §8 re-tests the selected topics with an LLM reader.