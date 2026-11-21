# Analysis record: argument screening, topic selection, stimulus comparability

Generated 2026-11-21 11:32 by `argument_analysis.ipynb`. Inputs: argument_generation/results/prompt2.

## 1. Data
756 candidate posts from 6 generation runs (prompts promptA2, promptB2 × models chatgpt, claude, gemini); 7 topics × 6 conditions (pro/con × logos/ethos/pathos), 3 candidates per run × cell.

| run_id | n | mean_words | pass_text_gates |
|---|---|---|---|
| chatgpt-promptA2-01 | 126 | 122.095 | 0.968 |
| chatgpt-promptB2-01 | 126 | 117.651 | 0.984 |
| claude-promptA2-01 | 126 | 109.667 | 0.976 |
| claude-promptB2-01 | 126 | 107.373 | 0.96 |
| gemini-promptA2-full | 126 | 95.952 | 0.167 |
| gemini-promptB2-full | 126 | 102.5 | 0.706 |

## 2. Per-candidate measures (all topics)
| Family | Measures | Why |
|---|---|---|
| Length & surface | word/sentence count, mean/SD sentence length, mean word length, long-word share (≥7 letters), polysyllable share, rare-word share (wordfreq Zipf < 3.5), TTR | Length and lexical difficulty must not differ between conditions |
| Readability formulas (textstat) | Flesch Reading Ease, Flesch–Kincaid grade, Gunning fog, Coleman–Liau, ARI, Dale–Chall | Conventional readability indices; used relatively (noisy on 100–150 words) |
| textcomplexity (Proisl; spaCy → CoNLL-U) | MATTR (window 50), MTLD, HD-D, Yule's K, entropy, lexical density, rarity, sentence length, punctuation/sentence, dependency distance, closeness centrality, dependents/word | Lexical diversity and syntactic complexity beyond readability formulas |
| Style & meta-framing (regex) | "hypothetical" labels, premise scaffolding, proposal framing, self-reference, stance announcements, policy-summary blocks, template openers, intensifiers, scene openers (recorded only) | Keep posts natural and free of exercise-like framing |
| Topic specificity | max TF-IDF similarity to texts on other topics; topic keyword count | Catch boilerplate pasted across topics |
| Persuasion Index (lexicon `expanded`) | 15 dimensions → logos/ethos/pathos composites (z within topic) and intended-appeal margin | Profile of the intended appeal relative to the other candidates of the same topic |

PI resources available: {'spacy_model': True, 'single_word_concreteness': True, 'multiword_concreteness': True, 'liwc': True, 'nrc_vad': True}.

Mean relative lexicon-PI composite by intended appeal (texts passing the text gates; the diagonal should dominate):

| appeal | pi_logos | pi_ethos | pi_pathos |
|---|---|---|---|
| logos | 0.019 | -0.046 | -0.105 |
| ethos | 0.109 | 0.14 | -0.069 |
| pathos | -0.013 | -0.02 | -0.025 |

## 3. Stage 1 screening (all topics)
Text validity gates: word count (100, 150); cross-topic similarity < 0.35; no ['premise_scaffold', 'self_reference'] in the opening sentence; no ['proposal_frame', 'self_reference'] anywhere; ≥ 1 topic keyword.
Soft flags (−0.12 each on the composite): hypothetical labels, premise scaffolding, stance announcement, summary block, template opener, intensifiers > 2.5/100 words, artifacts. Scene openers are not penalised.
Composite weights: {'complexity_closeness': 1.0, 'pi_target_margin': 1.0, 'llm_appeal_match': 1.5, 'llm_pi_target_margin': 1.0, 'bt_target_appeal': 1.0} (components without data are dropped).
Texts passing the text gates: 600 / 756.

## 4. Topic selection (7 → 5)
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

## 5. LLM annotation (ChatGPT)
Model `gpt-6.1-terra`, rubric `v3-binary`: stance, one dominant appeal, and the 15 PI categories as 0/1; blinded to model, prompt, and intended labels. 435 texts (PHONE, HIRE, FACE, PLEX, ORGAN; every text passing the text gates).
Stance agreement 0.95; dominant-appeal agreement 0.76.

Intended appeal (rows) × LLM dominant appeal (columns):

| appeal | logos | ethos | pathos |
|---|---|---|---|
| logos | 150 | 0 | 2 |
| ethos | 72 | 65 | 2 |
| pathos | 25 | 3 | 116 |

Appeal agreement by run:

| run_id | logos | ethos | pathos |
|---|---|---|---|
| chatgpt-promptA2-01 | 1.0 | 0.8 | 0.93 |
| chatgpt-promptB2-01 | 1.0 | 0.03 | 0.3 |
| claude-promptA2-01 | 0.97 | 0.25 | 0.9 |
| claude-promptB2-01 | 0.97 | 0.43 | 0.93 |
| gemini-promptA2-full | 1.0 | 1.0 | 1.0 |
| gemini-promptB2-full | 1.0 | 0.9 | 1.0 |

Share of texts with each category marked present, by intended appeal:

| appeal | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View | Authority/Credibility | Politeness | Commitment | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | 0.63 | 0.97 | 1.0 | 1.0 | 0.69 | 0.01 | 0.91 | 0.92 | 0.92 | 0.16 | 0.5 | 0.78 | 0.51 | 0.04 | 0.13 |
| ethos | 0.46 | 0.88 | 1.0 | 1.0 | 0.55 | 0.76 | 0.94 | 0.96 | 0.91 | 0.32 | 0.29 | 0.76 | 0.78 | 0.02 | 0.12 |
| pathos | 0.76 | 0.88 | 1.0 | 1.0 | 0.35 | 0.06 | 0.81 | 0.78 | 1.0 | 0.99 | 0.95 | 1.0 | 0.52 | 0.1 | 0.18 |

## 6. Final candidate filter and shortlist (selected topics)
Layer 1, validity gates: the text gates above plus LLM stance = intended and LLM dominant appeal = intended.
Layer 2, quality checks: LLM-annotated; complexity distance ≤ 1.5; none of ['summary_block', 'template_opener', 'hypothetical_label', 'premise_scaffold', 'artifact']; at least one key LLM category of the intended appeal {'logos': ['Evidence', 'Opponent’s View'], 'ethos': ['Authority/Credibility'], 'pathos': ['Sentiment', 'Impact']}; lexicon-PI margin > -0.75.
Layer 3, ranking and tiers: ranked by composite; **recommended** = passes everything (up to 6 per cell, so the number varies); **reserve** = fails exactly one quality check, added only to reach 3; near-duplicates (cosine ≥ 0.55) skipped.

Funnel:

| topic_id | generated | pass_text_gates | pass_llm_gates | pass_quality | recommended | reserve |
|---|---|---|---|---|---|---|
| PHONE | 108 | 92 | 70 | 50 | 31 | 1 |
| HIRE | 108 | 88 | 65 | 45 | 32 | 1 |
| FACE | 108 | 80 | 64 | 41 | 33 | 0 |
| PLEX | 108 | 86 | 62 | 42 | 32 | 1 |
| ORGAN | 108 | 89 | 61 | 37 | 30 | 0 |
| total | 540 | 435 | 322 | 215 | 158 | 3 |

Gate-passing texts failing each quality check:

| index | llm_annotated | complexity | clean_style | key_category | pi_not_contrary |
|---|---|---|---|---|---|
| texts failing (among gate-passers) | 0 | 43 | 50 | 11 | 14 |

Recommended per cell:

| topic_id | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| PHONE | 6 | 6 | 6 | 6 | 1 | 6 |
| HIRE | 6 | 6 | 6 | 6 | 2 | 6 |
| FACE | 6 | 5 | 6 | 6 | 4 | 6 |
| PLEX | 6 | 6 | 6 | 6 | 2 | 6 |
| ORGAN | 6 | 3 | 6 | 6 | 3 | 6 |

Reserves per cell:

| topic_id | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| PHONE | 0 | 0 | 0 | 0 | 1 | 0 |
| HIRE | 0 | 0 | 0 | 0 | 1 | 0 |
| FACE | 0 | 0 | 0 | 0 | 0 | 0 |
| PLEX | 0 | 0 | 0 | 0 | 1 | 0 |
| ORGAN | 0 | 0 | 0 | 0 | 0 | 0 |

## 6b. PI dimension profiles relative to a reference
Reference: the UKPConvArg1 median (PI web demo baseline) (`PI_REFERENCE = 'ukp'`). UKP values are the UKPConvArg1 medians used as the baseline in the PI web demo (https://pi.umiacs.umd.edu/; read from the site script on 2026-11-21; 0–100 rescaled to 0–1). They are medians, not means, and assume the demo scored UKP with the same PI configuration as our local scores (not verified automatically).
Positive = the argument uses more of the dimension than the reference; negative = less. Per text and dimension: diff_points = (score − reference) × 100 (used for charts); pct_vs_avg (only where the reference ≥ 0.1); differences vs the UKP median and vs the shortlist mean; z and percentile within the shortlist.
Uninformative dimensions (non-zero in < 20% of shortlisted texts or constant): Opponent’s View, Commitment. PI detects Opponent's View only from explicit cue phrases, which these posts do not use.

Reference values (reference used, UKP median, shortlist mean):

| index | group | reference_used | ukp_median | shortlist_mean | shortlist_sd | shortlist_share_nonzero | informative |
|---|---|---|---|---|---|---|---|
| Evidence | logos | 0.25 | 0.25 | 0.284 | 0.193 | 0.894 | True |
| Specificity | logos | 0.3 | 0.3 | 0.257 | 0.177 | 1.0 | True |
| Logic/Cohesion | logos | 0.77 | 0.77 | 0.892 | 0.085 | 1.0 | True |
| Argumentation | logos | 0.5 | 0.5 | 0.658 | 0.179 | 1.0 | True |
| Opponent’s View | logos | 0.01 | 0.01 | 0.0 | 0.0 | 0.0 | False |
| Authority/Credibility | ethos | 0.12 | 0.12 | 0.151 | 0.108 | 1.0 | True |
| Politeness | ethos | 0.35 | 0.35 | 0.48 | 0.187 | 1.0 | True |
| Commitment | ethos | 0.04 | 0.04 | 0.146 | 0.3 | 0.193 | False |
| Style | ethos | 0.56 | 0.56 | 0.596 | 0.041 | 1.0 | True |
| Sentiment | pathos | 0.4 | 0.4 | 0.463 | 0.083 | 1.0 | True |
| Impact | pathos | 0.08 | 0.08 | 0.272 | 0.215 | 0.727 | True |
| Engagement | pathos | 0.35 | 0.35 | 0.286 | 0.132 | 0.988 | True |
| Reciprocity | pathos | 0.02 | 0.02 | 0.099 | 0.174 | 0.267 | True |
| Scarcity/Urgency | pathos | 0.16 | 0.16 | 0.271 | 0.173 | 0.87 | True |
| Propaganda | pathos | 0.1 | 0.1 | 0.312 | 0.185 | 0.851 | True |

Shortlist: mean points vs the UKPConvArg1 median (PI web demo baseline), by intended appeal:

| appeal | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View † | Authority/Credibility | Politeness | Commitment † | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda | LOGOS | ETHOS | PATHOS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | 6.7 | -8.7 | 13.5 | 15.9 | -1.0 | 3.1 | 12.5 | 1.0 | 4.3 | 3.3 | 13.7 | -17.2 | 10.2 | 7.2 | 23.2 | 6.9 | 6.6 | 6.7 |
| ethos | 3.4 | -4.8 | 11.6 | 21.8 | -1.0 | 3.8 | 15.6 | 22.2 | 2.8 | 6.6 | 17.0 | -2.9 | 6.1 | 8.4 | 16.7 | 8.0 | 7.4 | 8.6 |
| pathos | 0.2 | 0.4 | 11.3 | 11.7 | -1.0 | 2.6 | 11.7 | 12.2 | 3.4 | 9.0 | 26.2 | 2.1 | 6.9 | 16.7 | 22.3 | 5.9 | 5.9 | 13.8 |

## 7. Stage 2 comparability (provisional selection from the shortlist)
Selection source: PROVISIONAL (optimiser over shortlist; no human validation yet); 30 texts. Matched metrics and tolerances: {'word_count': 15, 'fk_grade': 1.5, 'mean_sentence_len': 4, 'mean_word_len': 0.35, 'rare_word_share': 0.06, 'tc_mattr': 0.06, 'tc_lexical_density': 0.06, 'tc_dep_distance': 0.5}.
Source spread across conditions (Cramér's V): model 0.61, prompt 0.43.

Metrics with |SMD| ≥ 0.5 (excluding PI):

| index | p_stance | p_appeal | smd_pro_minus_con | smd_logos_minus_ethos | smd_logos_minus_pathos | smd_ethos_minus_pathos | max_abs_smd |
|---|---|---|---|---|---|---|---|
| mean_word_len | 0.083 | 0.038 | -0.32 | 0.097 | 0.559 | 0.462 | 0.559 |
| tc_mattr | 0.668 | 0.234 | -0.119 | -0.138 | 0.431 | 0.569 | 0.569 |
| tc_lexical_density | 0.979 | 0.057 | -0.005 | 0.642 | 0.261 | -0.38 | 0.642 |
| tc_rarity | 0.277 | 0.026 | -0.256 | -0.465 | -0.835 | -0.37 | 0.835 |
| second_person_rate | 0.407 | 0.425 | -0.325 | 0.1 | -0.488 | -0.588 | 0.588 |
| first_person_rate | 0.033 | 0.025 | 0.675 | -1.057 | -0.721 | 0.336 | 1.057 |
| intensifiers_per_100w | 0.423 | 0.045 | 0.347 | -0.79 | -1.4 | -0.61 | 1.4 |
| n_soft_flags | 0.017 | 0.83 | -0.713 | -0.178 | 0.0 | 0.178 | 0.713 |

## 8. Prompt A vs prompt B
Prompts differ only in the appeal description (promptA2: one plain sentence per appeal; promptB2: the PI dimensions per appeal). Effects are B − A from `y ~ prompt + model + topic + condition` (HC3); binary outcomes are linear probability models.

| index | n | mean_promptA2 | mean_promptB2 | B_minus_A | ci_low | ci_high | p |
|---|---|---|---|---|---|---|---|
| passes text gates | 756.0 | 0.704 | 0.884 | 0.18 | 0.137 | 0.223 | 0.0 |
| clean style (no excluded flags) | 756.0 | 0.894 | 0.653 | -0.241 | -0.286 | -0.196 | 0.0 |
| soft flags per text | 756.0 | 0.357 | 0.603 | 0.246 | 0.175 | 0.317 | 0.0 |
| word count | 756.0 | 109.238 | 109.175 | -0.063 | -1.179 | 1.052 | 0.911 |
| Flesch–Kincaid grade | 756.0 | 9.932 | 10.156 | 0.224 | 0.028 | 0.42 | 0.025 |
| lexical diversity (MATTR) | 756.0 | 0.837 | 0.834 | -0.003 | -0.008 | 0.002 | 0.216 |
| similarity among the 3 alternatives | 756.0 | 0.171 | 0.236 | 0.065 | 0.056 | 0.074 | 0.0 |
| lexicon PI intended-appeal margin | 756.0 | 0.121 | 0.095 | -0.026 | -0.103 | 0.051 | 0.51 |
| LLM stance = intended | 435.0 | 0.943 | 0.963 | 0.012 | -0.026 | 0.051 | 0.535 |
| LLM appeal = intended | 435.0 | 0.828 | 0.708 | -0.168 | -0.237 | -0.1 | 0.0 |
| LLM category margin | 435.0 | 0.186 | 0.18 | -0.016 | -0.049 | 0.016 | 0.323 |
| ends up recommended | 540.0 | 0.337 | 0.248 | -0.089 | -0.165 | -0.013 | 0.022 |

B − A by model (raw):

| index | chatgpt | claude | gemini |
|---|---|---|---|
| passes text gates | 0.016 | -0.016 | 0.54 |
| clean style (no excluded flags) | -0.659 | 0.0 | -0.063 |
| soft flags per text | 0.683 | 0.0 | 0.056 |
| word count | -4.444 | -2.294 | 6.548 |
| Flesch–Kincaid grade | 0.473 | 0.024 | 0.174 |
| lexical diversity (MATTR) | -0.015 | 0.004 | 0.003 |
| similarity among the 3 alternatives | 0.176 | 0.011 | 0.008 |
| lexicon PI intended-appeal margin | -0.019 | -0.001 | -0.057 |
| LLM stance = intended | 0.0 | 0.023 | 0.0 |
| LLM appeal = intended | -0.472 | 0.069 | -0.03 |
| LLM category margin | -0.069 | 0.017 | 0.021 |
| ends up recommended | -0.6 | 0.078 | 0.256 |

Within each appeal:

| level_0 | level_1 | n | mean_promptA2 | mean_promptB2 | B_minus_A | ci_low | ci_high | p |
|---|---|---|---|---|---|---|---|---|
| logos | LLM appeal = intended | 152.0 | 0.986 | 0.988 | 0.001 | -0.038 | 0.039 | 0.976 |
| logos | lexicon PI intended-appeal margin | 252.0 | 0.102 | 0.053 | -0.049 | -0.163 | 0.065 | 0.399 |
| logos | LLM category margin | 152.0 | 0.333 | 0.339 | 0.025 | -0.02 | 0.07 | 0.268 |
| logos | clean style (no excluded flags) | 252.0 | 0.865 | 0.706 | -0.159 | -0.244 | -0.074 | 0.0 |
| ethos | LLM appeal = intended | 139.0 | 0.55 | 0.405 | -0.293 | -0.449 | -0.137 | 0.0 |
| ethos | lexicon PI intended-appeal margin | 252.0 | 0.128 | 0.101 | -0.027 | -0.153 | 0.099 | 0.673 |
| ethos | LLM category margin | 139.0 | 0.374 | 0.272 | -0.095 | -0.155 | -0.035 | 0.002 |
| ethos | clean style (no excluded flags) | 252.0 | 0.929 | 0.611 | -0.317 | -0.389 | -0.246 | 0.0 |
| pathos | LLM appeal = intended | 144.0 | 0.921 | 0.716 | -0.276 | -0.403 | -0.15 | 0.0 |
| pathos | lexicon PI intended-appeal margin | 252.0 | 0.132 | 0.131 | -0.001 | -0.109 | 0.106 | 0.981 |
| pathos | LLM category margin | 144.0 | -0.154 | -0.071 | -0.006 | -0.043 | 0.032 | 0.773 |
| pathos | clean style (no excluded flags) | 252.0 | 0.889 | 0.643 | -0.246 | -0.326 | -0.166 | 0.0 |

LLM category prevalence, promptB2 − promptA2, by intended appeal:

| index | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View | Authority/Credibility | Politeness | Commitment | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | -0.17 | -0.02 | 0.0 | 0.0 | 0.2 | -0.0 | 0.0 | -0.06 | -0.06 | 0.09 | 0.04 | -0.08 | 0.13 | -0.06 | 0.03 |
| ethos | -0.1 | -0.14 | 0.0 | 0.0 | 0.2 | -0.18 | -0.07 | -0.03 | -0.03 | 0.23 | 0.11 | -0.2 | 0.0 | 0.01 | 0.14 |
| pathos | -0.22 | -0.15 | 0.0 | 0.0 | -0.05 | -0.03 | -0.19 | 0.1 | 0.0 | -0.01 | -0.06 | 0.0 | -0.01 | 0.04 | 0.18 |

## 9. Decisions and open items
- Prompts A2/B2 (social-media style, few restrictions); no further generation runs.
- Topics carried forward: PHONE, HIRE, FACE, PLEX, ORGAN.
- Final choice is human: pick one text per cell from `shortlist_review.md` (recommended first), save as `final_selection.csv`, rerun §10.
- Validate the LLM annotation against two human coders on a subset.