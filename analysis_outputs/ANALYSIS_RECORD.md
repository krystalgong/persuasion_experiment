# Analysis record: argument screening, topic selection, stimulus comparability

Generated 2026-11-24 22:26 by `argument_analysis.ipynb`. Inputs: argument_generation/results/prompt3.

## 1. Data
756 candidate posts from 6 generation runs (prompts promptA3, promptB3 × models chatgpt, claude, gemini); 7 topics × 6 conditions (pro/con × logos/ethos/pathos), 3 candidates per run × cell.

| run_id | n | mean_words | pass_text_gates |
|---|---|---|---|
| chatgpt-promptA3-01 | 126 | 122.563 | 1.0 |
| chatgpt-promptB3-01 | 126 | 117.31 | 0.992 |
| claude-promptA3-01 | 126 | 120.19 | 1.0 |
| claude-promptB3-01 | 126 | 120.175 | 1.0 |
| gemini-promptA3-01 | 126 | 109.698 | 1.0 |
| gemini-promptB3-01 | 126 | 107.214 | 1.0 |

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
| logos | -0.018 | -0.123 | -0.064 |
| ethos | 0.027 | 0.223 | -0.05 |
| pathos | -0.008 | -0.097 | 0.118 |

## 3. Stage 1 screening (all topics)
Text validity gates: word count (100, 150); cross-topic similarity < 0.35; no ['premise_scaffold', 'self_reference'] in the opening sentence; no ['self_reference'] anywhere; ≥ 1 topic keyword.
Soft flags (−0.12 each on the composite): hypothetical labels, premise scaffolding, stance announcement, summary block, template opener, intensifiers > 2.5/100 words, artifacts, "the proposal" framing (hard gate until round 2). Scene openers are not penalised.
Composite weights: {'complexity_closeness': 1.0, 'pi_target_margin': 1.0, 'llm_appeal_match': 1.5, 'llm_pi_target_margin': 1.0, 'bt_target_appeal': 1.0} (components without data are dropped).
Texts passing the text gates: 755 / 756.

## 4. Topic selection (7 → 5)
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

## 5. LLM annotation (ChatGPT)
Model `gpt-6.1-terra`, rubric `v4-binary-logic`: stance, one dominant appeal, and the 15 PI categories as 0/1; blinded to model, prompt, and intended labels. 539 texts (PHONE, HIRE, FACE, PLEX, ORGAN; every text passing the text gates).
Stance agreement 0.95; dominant-appeal agreement 0.86; judged logically coherent 0.93.

Intended appeal (rows) × LLM dominant appeal (columns):

| appeal | logos | ethos | pathos |
|---|---|---|---|
| logos | 179 | 0 | 0 |
| ethos | 67 | 111 | 2 |
| pathos | 6 | 0 | 174 |

Appeal agreement by run:

| run_id | logos | ethos | pathos |
|---|---|---|---|
| chatgpt-promptA3-01 | 1.0 | 0.9 | 0.97 |
| chatgpt-promptB3-01 | 1.0 | 0.97 | 0.83 |
| claude-promptA3-01 | 1.0 | 0.43 | 1.0 |
| claude-promptB3-01 | 1.0 | 0.53 | 1.0 |
| gemini-promptA3-01 | 1.0 | 0.43 | 1.0 |
| gemini-promptB3-01 | 1.0 | 0.43 | 1.0 |

Share of texts with each category marked present, by intended appeal:

| appeal | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View | Authority/Credibility | Politeness | Commitment | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | 0.88 | 1.0 | 1.0 | 1.0 | 0.74 | 0.01 | 0.99 | 0.74 | 0.89 | 0.06 | 0.54 | 0.7 | 0.52 | 0.1 | 0.0 |
| ethos | 0.65 | 1.0 | 1.0 | 0.99 | 0.48 | 0.96 | 1.0 | 0.6 | 0.96 | 0.07 | 0.26 | 0.74 | 0.63 | 0.01 | 0.0 |
| pathos | 0.76 | 1.0 | 1.0 | 0.98 | 0.37 | 0.04 | 0.99 | 0.43 | 1.0 | 0.99 | 0.97 | 1.0 | 0.32 | 0.1 | 0.01 |

## 6. Final candidate filter and shortlist (selected topics)
Layer 1, validity gates: the text gates above plus LLM stance = intended and LLM dominant appeal = intended.
Layer 2, quality checks: LLM-annotated; complexity distance ≤ 1.5; none of ['summary_block', 'template_opener', 'hypothetical_label', 'premise_scaffold', 'artifact']; at least one key LLM category of the intended appeal {'logos': ['Evidence', 'Opponent’s View'], 'ethos': ['Authority/Credibility'], 'pathos': ['Sentiment', 'Impact']}; lexicon-PI margin > -0.75.
Layer 3, ranking and tiers: ranked by composite; **recommended** = passes everything (up to 6 per cell, so the number varies); **reserve** = fails exactly one quality check, added only to reach 3; near-duplicates (cosine ≥ 0.55) skipped.

Funnel:

| topic_id | generated | pass_text_gates | pass_llm_gates | pass_quality | recommended | reserve |
|---|---|---|---|---|---|---|
| PHONE | 108 | 107 | 91 | 49 | 33 | 0 |
| HIRE | 108 | 108 | 84 | 49 | 32 | 0 |
| FACE | 108 | 108 | 84 | 43 | 29 | 1 |
| PLEX | 108 | 108 | 90 | 62 | 34 | 0 |
| ORGAN | 108 | 108 | 89 | 36 | 26 | 4 |
| total | 540 | 539 | 438 | 239 | 154 | 5 |

Gate-passing texts failing each quality check:

| index | llm_annotated | complexity | clean_style | key_category | logic | pi_not_contrary |
|---|---|---|---|---|---|---|
| texts failing (among gate-passers) | 0 | 87 | 119 | 1 | 21 | 19 |

Recommended per cell:

| topic_id | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| PHONE | 6 | 6 | 6 | 6 | 3 | 6 |
| HIRE | 6 | 4 | 6 | 6 | 4 | 6 |
| FACE | 6 | 6 | 5 | 6 | 0 | 6 |
| PLEX | 6 | 6 | 6 | 6 | 4 | 6 |
| ORGAN | 6 | 2 | 6 | 6 | 0 | 6 |

Reserves per cell:

| topic_id | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| PHONE | 0 | 0 | 0 | 0 | 0 | 0 |
| HIRE | 0 | 0 | 0 | 0 | 0 | 0 |
| FACE | 0 | 0 | 0 | 0 | 1 | 0 |
| PLEX | 0 | 0 | 0 | 0 | 0 | 0 |
| ORGAN | 0 | 1 | 0 | 0 | 3 | 0 |

## 6b. PI dimension profiles relative to a reference
Reference: the UKPConvArg1 median (PI web demo baseline) (`PI_REFERENCE = 'ukp'`). UKP values are the UKPConvArg1 medians used as the baseline in the PI web demo (https://pi.umiacs.umd.edu/; read from the site script on 2026-11-21; 0–100 rescaled to 0–1). They are medians, not means, and assume the demo scored UKP with the same PI configuration as our local scores (not verified automatically).
Positive = the argument uses more of the dimension than the reference; negative = less. Per text and dimension: diff_points = (score − reference) × 100 (used for charts); pct_vs_avg (only where the reference ≥ 0.1); differences vs the UKP median and vs the shortlist mean; z and percentile within the shortlist.
Uninformative dimensions (non-zero in < 20% of shortlisted texts or constant): Opponent’s View, Commitment. PI detects Opponent's View only from explicit cue phrases, which these posts do not use.

Reference values (reference used, UKP median, shortlist mean):

| index | group | reference_used | ukp_median | shortlist_mean | shortlist_sd | shortlist_share_nonzero | informative |
|---|---|---|---|---|---|---|---|
| Evidence | logos | 0.25 | 0.25 | 0.317 | 0.169 | 0.969 | True |
| Specificity | logos | 0.3 | 0.3 | 0.255 | 0.165 | 1.0 | True |
| Logic/Cohesion | logos | 0.77 | 0.77 | 0.873 | 0.12 | 1.0 | True |
| Argumentation | logos | 0.5 | 0.5 | 0.705 | 0.168 | 1.0 | True |
| Opponent’s View | logos | 0.01 | 0.01 | 0.0 | 0.0 | 0.0 | False |
| Authority/Credibility | ethos | 0.12 | 0.12 | 0.139 | 0.113 | 1.0 | True |
| Politeness | ethos | 0.35 | 0.35 | 0.462 | 0.189 | 0.994 | True |
| Commitment | ethos | 0.04 | 0.04 | 0.124 | 0.291 | 0.157 | False |
| Style | ethos | 0.56 | 0.56 | 0.589 | 0.036 | 1.0 | True |
| Sentiment | pathos | 0.4 | 0.4 | 0.452 | 0.064 | 1.0 | True |
| Impact | pathos | 0.08 | 0.08 | 0.319 | 0.248 | 0.767 | True |
| Engagement | pathos | 0.35 | 0.35 | 0.221 | 0.119 | 0.95 | True |
| Reciprocity | pathos | 0.02 | 0.02 | 0.105 | 0.16 | 0.308 | True |
| Scarcity/Urgency | pathos | 0.16 | 0.16 | 0.271 | 0.192 | 0.78 | True |
| Propaganda | pathos | 0.1 | 0.1 | 0.327 | 0.171 | 0.912 | True |

Shortlist: mean points vs the UKPConvArg1 median (PI web demo baseline), by intended appeal:

| appeal | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View † | Authority/Credibility | Politeness | Commitment † | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda | LOGOS | ETHOS | PATHOS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | 8.5 | -6.0 | 13.1 | 20.9 | -1.0 | 2.5 | 10.0 | 1.4 | 2.6 | 4.0 | 22.4 | -21.3 | 8.6 | 13.2 | 22.7 | 9.1 | 5.0 | 8.3 |
| ethos | 3.1 | -7.4 | 13.0 | 25.0 | -1.0 | 4.0 | 19.4 | 21.6 | 2.9 | 6.1 | 22.6 | -11.2 | 5.5 | 4.9 | 26.8 | 8.4 | 8.7 | 9.1 |
| pathos | 7.4 | -1.1 | 5.7 | 17.1 | -1.0 | -0.0 | 6.9 | 6.6 | 3.1 | 5.9 | 26.3 | -5.4 | 10.4 | 13.2 | 19.9 | 7.3 | 3.3 | 11.7 |

## 7. Stage 2 comparability (provisional selection from the shortlist)
Selection source: PROVISIONAL (optimiser over shortlist; no human validation yet); 30 texts. Matched metrics and tolerances: {'word_count': 15, 'fk_grade': 1.5, 'mean_sentence_len': 4, 'mean_word_len': 0.35, 'rare_word_share': 0.06, 'tc_mattr': 0.06, 'tc_lexical_density': 0.06, 'tc_dep_distance': 0.5}.
Source spread across conditions (Cramér's V): model 0.50, prompt 0.31.

Metrics with |SMD| ≥ 0.5 (excluding PI):

| index | p_stance | p_appeal | smd_pro_minus_con | smd_logos_minus_ethos | smd_logos_minus_pathos | smd_ethos_minus_pathos | max_abs_smd |
|---|---|---|---|---|---|---|---|
| word_count | 0.693 | 0.09 | 0.116 | 0.392 | 0.827 | 0.435 | 0.827 |
| fk_grade | 0.435 | 0.049 | -0.139 | -0.469 | 0.043 | 0.512 | 0.512 |
| mean_sentence_len | 0.697 | 0.083 | -0.09 | -0.621 | -0.113 | 0.507 | 0.621 |
| gunning_fog | 0.173 | 0.005 | -0.241 | -0.686 | -0.024 | 0.662 | 0.686 |
| dale_chall | 0.018 | 0.0 | -0.315 | -0.232 | 0.471 | 0.703 | 0.703 |
| first_person_rate | 0.093 | 0.005 | -0.386 | -0.923 | -0.789 | 0.133 | 0.923 |
| intensifiers_per_100w | 0.969 | 0.108 | -0.011 | 0.0 | -0.638 | -0.638 | 0.638 |

## 8. Prompt A vs prompt B
Prompts differ only in the appeal description (promptA3: one plain sentence per appeal; promptB3: the PI dimensions per appeal). Effects are B − A from `y ~ prompt + model + topic + condition` (HC3); binary outcomes are linear probability models.

| index | n | mean_promptA3 | mean_promptB3 | B_minus_A | ci_low | ci_high | p |
|---|---|---|---|---|---|---|---|
| passes text gates | 756.0 | 1.0 | 0.997 | -0.003 | -0.008 | 0.003 | 0.322 |
| clean style (no excluded flags) | 756.0 | 0.865 | 0.463 | -0.402 | -0.46 | -0.344 | 0.0 |
| soft flags per text | 756.0 | 0.384 | 0.854 | 0.471 | 0.385 | 0.557 | 0.0 |
| word count | 756.0 | 117.484 | 114.899 | -2.585 | -3.268 | -1.902 | 0.0 |
| Flesch–Kincaid grade | 756.0 | 12.31 | 12.12 | -0.191 | -0.399 | 0.018 | 0.073 |
| lexical diversity (MATTR) | 756.0 | 0.869 | 0.868 | -0.001 | -0.005 | 0.003 | 0.552 |
| similarity among the 3 alternatives | 756.0 | 0.177 | 0.179 | 0.001 | -0.004 | 0.006 | 0.633 |
| lexicon PI intended-appeal margin | 756.0 | 0.17 | 0.151 | -0.02 | -0.099 | 0.06 | 0.628 |
| LLM stance = intended | 539.0 | 0.948 | 0.948 | -0.0 | -0.035 | 0.034 | 0.983 |
| LLM appeal = intended | 539.0 | 0.859 | 0.862 | 0.004 | -0.045 | 0.053 | 0.871 |
| LLM category margin | 539.0 | 0.225 | 0.178 | -0.046 | -0.07 | -0.022 | 0.0 |
| LLM judges logic coherent | 539.0 | 0.937 | 0.926 | -0.011 | -0.054 | 0.032 | 0.606 |
| ends up recommended | 540.0 | 0.337 | 0.233 | -0.104 | -0.177 | -0.03 | 0.006 |

B − A by model (raw):

| index | chatgpt | claude | gemini |
|---|---|---|---|
| passes text gates | -0.008 | 0.0 | 0.0 |
| clean style (no excluded flags) | -0.198 | -0.373 | -0.635 |
| soft flags per text | 0.214 | 0.524 | 0.675 |
| word count | -5.254 | -0.016 | -2.484 |
| Flesch–Kincaid grade | -0.334 | -0.239 | 0.001 |
| lexical diversity (MATTR) | -0.002 | -0.0 | -0.002 |
| similarity among the 3 alternatives | 0.01 | -0.008 | 0.002 |
| lexicon PI intended-appeal margin | 0.038 | -0.062 | -0.035 |
| LLM stance = intended | -0.013 | 0.011 | 0.0 |
| LLM appeal = intended | -0.023 | 0.033 | 0.0 |
| LLM category margin | -0.051 | -0.02 | -0.07 |
| LLM judges logic coherent | 0.011 | -0.022 | -0.022 |
| ends up recommended | -0.022 | -0.178 | -0.111 |

Within each appeal:

| level_0 | level_1 | n | mean_promptA3 | mean_promptB3 | B_minus_A | ci_low | ci_high | p |
|---|---|---|---|---|---|---|---|---|
| logos | lexicon PI intended-appeal margin | 252.0 | 0.078 | 0.077 | -0.002 | -0.125 | 0.122 | 0.979 |
| logos | LLM category margin | 179.0 | 0.439 | 0.432 | -0.007 | -0.042 | 0.029 | 0.716 |
| logos | clean style (no excluded flags) | 252.0 | 0.849 | 0.651 | -0.198 | -0.296 | -0.101 | 0.0 |
| ethos | LLM appeal = intended | 180.0 | 0.589 | 0.644 | 0.056 | -0.07 | 0.182 | 0.388 |
| ethos | lexicon PI intended-appeal margin | 252.0 | 0.288 | 0.18 | -0.108 | -0.262 | 0.045 | 0.167 |
| ethos | LLM category margin | 180.0 | 0.39 | 0.257 | -0.133 | -0.184 | -0.083 | 0.0 |
| ethos | clean style (no excluded flags) | 252.0 | 0.865 | 0.254 | -0.611 | -0.707 | -0.516 | 0.0 |
| pathos | LLM appeal = intended | 180.0 | 0.989 | 0.944 | -0.044 | -0.096 | 0.007 | 0.09 |
| pathos | lexicon PI intended-appeal margin | 252.0 | 0.144 | 0.196 | 0.051 | -0.074 | 0.177 | 0.425 |
| pathos | LLM category margin | 180.0 | -0.154 | -0.152 | 0.002 | -0.029 | 0.033 | 0.902 |
| pathos | clean style (no excluded flags) | 252.0 | 0.881 | 0.484 | -0.397 | -0.498 | -0.295 | 0.0 |

LLM category prevalence, promptB3 − promptA3, by intended appeal:

| index | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View | Authority/Credibility | Politeness | Commitment | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | -0.02 | 0.0 | 0.0 | 0.0 | 0.2 | -0.01 | 0.01 | 0.13 | 0.04 | 0.02 | -0.03 | -0.0 | 0.26 | -0.02 | 0.0 |
| ethos | 0.12 | 0.0 | 0.0 | -0.01 | 0.17 | 0.02 | 0.0 | -0.29 | 0.0 | 0.02 | -0.07 | 0.37 | 0.14 | 0.0 | 0.0 |
| pathos | 0.06 | 0.0 | 0.0 | 0.01 | 0.07 | 0.03 | 0.01 | -0.03 | 0.0 | 0.01 | -0.03 | 0.0 | 0.07 | 0.04 | 0.01 |

## 9. Decisions and open items
- Round 3 prompts A3/B3 (standalone post, one reason, explicit reasoning self-check) replace the round-2 A2/B2 posts, which read as logically odd; only prompt3 results are analysed.
- LLM rubric v4 adds a logic-coherence check (`q_logic`): incoherent posts can only be reserves.
- Topics carried forward: PHONE, HIRE, FACE, PLEX, ORGAN.
- Final choice is human: pick one text per cell from `shortlist_review.md` (recommended first), save as `final_selection.csv`, rerun §10.
- Validate the LLM annotation against two human coders on a subset.