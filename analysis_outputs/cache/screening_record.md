# Analysis record: argument screening, topic selection, stimulus comparability

Generated 2026-12-03 10:41 by `argument_analysis.ipynb`. Inputs: argument_generation/results/prompt3.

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
Generated 2026-12-03 10:24. Selected: **PHONE, HIRE, FACE, PLEX, DST**.

Criteria: appeal distinctiveness (PI-based; weight 2 on cross-validated appeal prediction), matchability of the six conditions, and shortlist quality. Ranks are combined as a weighted mean; robustness is checked under alternative weightings.

| topic_id | topic_name | rank | topic_score | times_in_top5 | pi_sep_acc | pi_margin_short | pi_hit_six | match_cost | soft_flag_rate_short | eligible_rate | selected |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PLEX | Permit small multifamily housing | 1 | 1.909 | 8 / 8 | 0.707 | 0.656 | 1.0 | 5.758 | 0.233 | 1.0 | True |
| DST | Permanent daylight saving time | 2 | 3.545 | 8 / 8 | 0.683 | 0.569 | 1.0 | 7.192 | 0.467 | 1.0 | True |
| HIRE | AI assistance in reviewing job applications | 3 | 3.545 | 8 / 8 | 0.66 | 0.558 | 0.667 | 4.245 | 0.2 | 1.0 | True |
| FACE | Facial recognition at large public events | 4 | 3.636 | 8 / 8 | 0.669 | 0.63 | 0.5 | 5.042 | 0.433 | 1.0 | True |
| PHONE | All-day school cellphone restrictions | 5 | 4.273 | 8 / 8 | 0.484 | 0.595 | 0.833 | 4.962 | 0.333 | 0.991 | True |
| ORGAN | Soft opt-out organ donation | 6 | 5.091 | 0 / 8 | 0.585 | 0.442 | 0.667 | 5.154 | 0.467 | 1.0 | False |
| GEO | Public funding for solar-geoengineering research | 7 | 6.0 | 0 / 8 | 0.486 | 0.428 | 0.667 | 6.465 | 0.467 | 1.0 | False |

## Dropped topics
- **ORGAN** (Soft opt-out organ donation), rank 6, in the top 5 under 0 / 8 weightings: appeal prediction accuracy 0.59 (median 0.66); intended-appeal margin 0.44 (median 0.57); soft flags 0.47/text (median 0.43); note: easy to match (cost 5.2)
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

Default ranking top 5: PLEX, DST, HIRE, FACE, PHONE; the decision matches it.

Caveat: lexicon PI separates appeals only modestly (accuracy 0.34-0.62 vs chance 0.33). §8 re-tests the selected topics with an LLM reader.

## 5. LLM annotation (ChatGPT)
Model `gpt-6.1-terra`, rubric `v4-binary-logic`: stance, one dominant appeal, and the 15 PI categories as 0/1; blinded to model, prompt, and intended labels. 539 texts (PHONE, HIRE, FACE, PLEX, DST; every text passing the text gates).
Stance agreement 0.94; dominant-appeal agreement 0.87; judged logically coherent 0.94.

Intended appeal (rows) × LLM dominant appeal (columns):

| appeal | logos | ethos | pathos |
|---|---|---|---|
| logos | 179 | 0 | 0 |
| ethos | 64 | 115 | 1 |
| pathos | 6 | 0 | 174 |

Appeal agreement by run:

| run_id | logos | ethos | pathos |
|---|---|---|---|
| chatgpt-promptA3-01 | 1.0 | 0.9 | 0.97 |
| chatgpt-promptB3-01 | 1.0 | 0.97 | 0.83 |
| claude-promptA3-01 | 1.0 | 0.57 | 1.0 |
| claude-promptB3-01 | 1.0 | 0.5 | 1.0 |
| gemini-promptA3-01 | 1.0 | 0.4 | 1.0 |
| gemini-promptB3-01 | 1.0 | 0.5 | 1.0 |

Share of texts with each category marked present, by intended appeal:

| appeal | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View | Authority/Credibility | Politeness | Commitment | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | 0.92 | 1.0 | 1.0 | 1.0 | 0.76 | 0.01 | 0.99 | 0.75 | 0.88 | 0.04 | 0.59 | 0.68 | 0.53 | 0.09 | 0.0 |
| ethos | 0.73 | 1.0 | 1.0 | 1.0 | 0.44 | 0.97 | 1.0 | 0.58 | 0.94 | 0.04 | 0.33 | 0.77 | 0.58 | 0.01 | 0.0 |
| pathos | 0.8 | 1.0 | 1.0 | 0.99 | 0.35 | 0.04 | 0.99 | 0.44 | 1.0 | 0.99 | 0.97 | 1.0 | 0.3 | 0.09 | 0.02 |

## 6. Final candidate filter and shortlist (selected topics)
Layer 1, validity gates: the text gates above plus LLM stance = intended and LLM dominant appeal = intended.
Layer 2, quality checks: LLM-annotated; complexity distance ≤ 1.5; none of ['summary_block', 'template_opener', 'hypothetical_label', 'premise_scaffold', 'artifact']; at least one key LLM category of the intended appeal {'logos': ['Evidence', 'Opponent’s View'], 'ethos': ['Authority/Credibility'], 'pathos': ['Sentiment', 'Impact']}; lexicon-PI margin > -0.75.
Layer 3, ranking and tiers: ranked by composite; **recommended** = passes everything (up to 6 per cell, so the number varies); **reserve** = fails exactly one quality check, added only to reach 3; near-duplicates (cosine ≥ 0.55) skipped.

Funnel:

| topic_id | generated | pass_text_gates | pass_llm_gates | pass_quality | recommended | reserve |
|---|---|---|---|---|---|---|
| PHONE | 108 | 107 | 91 | 49 | 33 | 0 |
| HIRE | 108 | 108 | 84 | 50 | 32 | 0 |
| FACE | 108 | 108 | 84 | 45 | 29 | 2 |
| PLEX | 108 | 108 | 90 | 62 | 34 | 0 |
| DST | 108 | 108 | 91 | 45 | 34 | 0 |
| total | 540 | 539 | 440 | 251 | 162 | 2 |

Gate-passing texts failing each quality check:

| index | llm_annotated | complexity | clean_style | key_category | logic | pi_not_contrary |
|---|---|---|---|---|---|---|
| texts failing (among gate-passers) | 0 | 85 | 114 | 0 | 21 | 19 |

Recommended per cell:

| topic_id | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| PHONE | 6 | 6 | 6 | 6 | 3 | 6 |
| HIRE | 6 | 4 | 6 | 6 | 4 | 6 |
| FACE | 6 | 6 | 5 | 6 | 0 | 6 |
| PLEX | 6 | 6 | 6 | 6 | 4 | 6 |
| DST | 6 | 4 | 6 | 6 | 6 | 6 |

Reserves per cell:

| topic_id | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| PHONE | 0 | 0 | 0 | 0 | 0 | 0 |
| HIRE | 0 | 0 | 0 | 0 | 0 | 0 |
| FACE | 0 | 0 | 0 | 0 | 2 | 0 |
| PLEX | 0 | 0 | 0 | 0 | 0 | 0 |
| DST | 0 | 0 | 0 | 0 | 0 | 0 |

## 6b. PI dimension profiles relative to a reference
Reference: the UKPConvArg1 median (PI web demo baseline) (`PI_REFERENCE = 'ukp'`). UKP values are the UKPConvArg1 medians used as the baseline in the PI web demo (https://pi.umiacs.umd.edu/; read from the site script on 2026-11-21; 0–100 rescaled to 0–1). They are medians, not means, and assume the demo scored UKP with the same PI configuration as our local scores (not verified automatically).
Positive = the argument uses more of the dimension than the reference; negative = less. Per text and dimension: diff_points = (score − reference) × 100 (used for charts); pct_vs_avg (only where the reference ≥ 0.1); differences vs the UKP median and vs the shortlist mean; z and percentile within the shortlist.
Uninformative dimensions (non-zero in < 20% of shortlisted texts or constant): Opponent’s View, Commitment. PI detects Opponent's View only from explicit cue phrases, which these posts do not use.

Reference values (reference used, UKP median, shortlist mean):

| index | group | reference_used | ukp_median | shortlist_mean | shortlist_sd | shortlist_share_nonzero | informative |
|---|---|---|---|---|---|---|---|
| Evidence | logos | 0.25 | 0.25 | 0.348 | 0.157 | 0.976 | True |
| Specificity | logos | 0.3 | 0.3 | 0.303 | 0.173 | 1.0 | True |
| Logic/Cohesion | logos | 0.77 | 0.77 | 0.866 | 0.124 | 1.0 | True |
| Argumentation | logos | 0.5 | 0.5 | 0.702 | 0.165 | 1.0 | True |
| Opponent’s View | logos | 0.01 | 0.01 | 0.0 | 0.0 | 0.0 | False |
| Authority/Credibility | ethos | 0.12 | 0.12 | 0.125 | 0.106 | 1.0 | True |
| Politeness | ethos | 0.35 | 0.35 | 0.444 | 0.191 | 0.994 | True |
| Commitment | ethos | 0.04 | 0.04 | 0.099 | 0.261 | 0.128 | False |
| Style | ethos | 0.56 | 0.56 | 0.587 | 0.037 | 1.0 | True |
| Sentiment | pathos | 0.4 | 0.4 | 0.431 | 0.064 | 1.0 | True |
| Impact | pathos | 0.08 | 0.08 | 0.337 | 0.244 | 0.805 | True |
| Engagement | pathos | 0.35 | 0.35 | 0.21 | 0.118 | 0.945 | True |
| Reciprocity | pathos | 0.02 | 0.02 | 0.106 | 0.16 | 0.311 | True |
| Scarcity/Urgency | pathos | 0.16 | 0.16 | 0.316 | 0.187 | 0.848 | True |
| Propaganda | pathos | 0.1 | 0.1 | 0.294 | 0.175 | 0.89 | True |

Shortlist: mean points vs the UKPConvArg1 median (PI web demo baseline), by intended appeal:

| appeal | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View † | Authority/Credibility | Politeness | Commitment † | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda | LOGOS | ETHOS | PATHOS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | 10.2 | 0.6 | 12.3 | 20.2 | -1.0 | -0.3 | 6.7 | 1.0 | 2.4 | 1.1 | 23.7 | -22.9 | 9.1 | 19.3 | 18.6 | 10.8 | 2.9 | 8.1 |
| ethos | 6.1 | -2.8 | 12.7 | 25.0 | -1.0 | 2.8 | 17.8 | 14.9 | 2.8 | 3.9 | 26.4 | -12.9 | 4.7 | 8.1 | 23.6 | 10.2 | 7.8 | 9.0 |
| pathos | 12.2 | 2.4 | 4.5 | 16.5 | -1.0 | -0.6 | 5.7 | 4.1 | 3.1 | 4.6 | 27.2 | -5.9 | 11.0 | 17.5 | 16.9 | 8.9 | 2.7 | 11.9 |

## 7. Stage 2 comparability (provisional selection from the shortlist)
Selection source: PROVISIONAL (optimiser over shortlist; no human validation yet); 30 texts. Matched metrics and tolerances: {'word_count': 15, 'fk_grade': 1.5, 'mean_sentence_len': 4, 'mean_word_len': 0.35, 'rare_word_share': 0.06, 'tc_mattr': 0.06, 'tc_lexical_density': 0.06, 'tc_dep_distance': 0.5}.
Source spread across conditions (Cramér's V): model 0.63, prompt 0.31.

Metrics with |SMD| ≥ 0.5 (excluding PI):

| index | p_stance | p_appeal | smd_pro_minus_con | smd_logos_minus_ethos | smd_logos_minus_pathos | smd_ethos_minus_pathos | max_abs_smd |
|---|---|---|---|---|---|---|---|
| dale_chall | 0.015 | 0.0 | -0.291 | -0.071 | 0.683 | 0.754 | 0.754 |
| tc_mtld | 0.205 | 0.016 | -0.175 | 0.28 | -0.241 | -0.522 | 0.522 |
| tc_rarity | 0.67 | 0.036 | -0.115 | -0.524 | 0.388 | 0.912 | 0.912 |
| second_person_rate | 0.452 | 0.173 | -0.601 | 0.147 | -1.551 | -1.698 | 1.698 |
| first_person_rate | 0.131 | 0.057 | -0.504 | -0.941 | -0.785 | 0.156 | 0.941 |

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
| LLM stance = intended | 539.0 | 0.944 | 0.944 | -0.0 | -0.036 | 0.035 | 0.981 |
| LLM appeal = intended | 539.0 | 0.87 | 0.866 | -0.003 | -0.052 | 0.046 | 0.891 |
| LLM category margin | 539.0 | 0.221 | 0.175 | -0.045 | -0.069 | -0.021 | 0.0 |
| LLM judges logic coherent | 539.0 | 0.937 | 0.933 | -0.004 | -0.046 | 0.038 | 0.855 |
| ends up recommended | 540.0 | 0.396 | 0.204 | -0.193 | -0.266 | -0.119 | 0.0 |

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
| LLM appeal = intended | -0.023 | -0.022 | 0.033 |
| LLM category margin | -0.049 | -0.026 | -0.062 |
| LLM judges logic coherent | 0.022 | -0.011 | -0.022 |
| ends up recommended | -0.122 | -0.3 | -0.156 |

Within each appeal:

| level_0 | level_1 | n | mean_promptA3 | mean_promptB3 | B_minus_A | ci_low | ci_high | p |
|---|---|---|---|---|---|---|---|---|
| logos | lexicon PI intended-appeal margin | 252.0 | 0.078 | 0.077 | -0.002 | -0.125 | 0.122 | 0.979 |
| logos | LLM category margin | 179.0 | 0.45 | 0.438 | -0.013 | -0.048 | 0.022 | 0.459 |
| logos | clean style (no excluded flags) | 252.0 | 0.849 | 0.651 | -0.198 | -0.296 | -0.101 | 0.0 |
| ethos | LLM appeal = intended | 180.0 | 0.622 | 0.656 | 0.033 | -0.093 | 0.159 | 0.604 |
| ethos | lexicon PI intended-appeal margin | 252.0 | 0.288 | 0.18 | -0.108 | -0.262 | 0.045 | 0.167 |
| ethos | LLM category margin | 180.0 | 0.375 | 0.248 | -0.126 | -0.175 | -0.077 | 0.0 |
| ethos | clean style (no excluded flags) | 252.0 | 0.865 | 0.254 | -0.611 | -0.707 | -0.516 | 0.0 |
| pathos | LLM appeal = intended | 180.0 | 0.989 | 0.944 | -0.044 | -0.096 | 0.007 | 0.09 |
| pathos | lexicon PI intended-appeal margin | 252.0 | 0.144 | 0.196 | 0.051 | -0.074 | 0.177 | 0.425 |
| pathos | LLM category margin | 180.0 | -0.163 | -0.157 | 0.005 | -0.025 | 0.036 | 0.734 |
| pathos | clean style (no excluded flags) | 252.0 | 0.881 | 0.484 | -0.397 | -0.498 | -0.295 | 0.0 |

LLM category prevalence, promptB3 − promptA3, by intended appeal:

| index | Evidence | Specificity | Logic/Cohesion | Argumentation | Opponent’s View | Authority/Credibility | Politeness | Commitment | Style | Sentiment | Impact | Engagement | Reciprocity | Scarcity/Urgency | Propaganda |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| logos | -0.06 | 0.0 | 0.0 | 0.0 | 0.19 | -0.01 | 0.01 | 0.15 | 0.03 | 0.03 | -0.04 | -0.04 | 0.26 | -0.03 | 0.0 |
| ethos | 0.1 | 0.0 | 0.0 | 0.0 | 0.2 | 0.0 | 0.0 | -0.26 | 0.0 | -0.02 | -0.1 | 0.32 | 0.19 | 0.0 | 0.0 |
| pathos | 0.04 | 0.0 | 0.0 | 0.0 | 0.06 | 0.03 | 0.01 | 0.01 | 0.0 | 0.01 | -0.03 | 0.0 | 0.07 | 0.08 | 0.01 |

## 9. Decisions and open items
- Round 3 prompts A3/B3 (standalone post, one reason, explicit reasoning self-check) replace the round-2 A2/B2 posts, which read as logically odd; only prompt3 results are analysed.
- LLM rubric v4 adds a logic-coherence check (`q_logic`): incoherent posts can only be reserves.
- Topics carried forward: PHONE, HIRE, FACE, PLEX, DST.
- Final choice is human: one text per cell, recorded in `arguments.txt` and analysed in `final_argument_analysis.ipynb` (section B of the report).
- Validate the LLM annotation against two human coders on a subset.