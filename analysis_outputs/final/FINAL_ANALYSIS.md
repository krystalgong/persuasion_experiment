# Final argument set: comparability and competitiveness

Generated 2026-12-02 21:02 by `final_argument_analysis.ipynb` from `arguments.txt`. Topics: PHONE, HIRE, FACE, PLEX, DST. Judge: `gpt-6.1-terra` (blinded; ratings ×3; pairwise in both orders). Reference pool for scaling: 539 screened candidates in these topics.

## Sources

| model | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| chatgpt | 0 | 2 | 0 | 0 | 0 | 0 |
| claude | 1 | 1 | 1 | 1 | 2 | 1 |
| gemini | 4 | 2 | 4 | 4 | 3 | 4 |

Cramér's V source × condition: model 0.44, prompt 0.38.

## Manipulation check

Stance recognised 30/30; dominant appeal recognised 24/30; logic coherent 28/30.

| appeal | logos | ethos | pathos |
|---|---|---|---|
| logos | 10 | 0 | 0 |
| ethos | 6 | 4 | 0 |
| pathos | 0 | 0 | 10 |

## Comparability

Per-topic range ÷ tolerance (> 1 = outside tolerance):

| topic_id | word_count | fk_grade | mean_sentence_len | mean_word_len | rare_word_share | tc_mattr | tc_lexical_density | tc_dep_distance |
|---|---|---|---|---|---|---|---|---|
| PHONE | 1.0 | 5.95 | 2.92 | 2.88 | 0.46 | 2.07 | 1.6 | 1.06 |
| HIRE | 2.67 | 7.65 | 4.51 | 4.72 | 1.14 | 1.69 | 2.84 | 1.51 |
| FACE | 1.53 | 6.41 | 4.88 | 3.23 | 0.47 | 1.73 | 2.17 | 1.78 |
| PLEX | 0.87 | 4.46 | 3.5 | 3.31 | 0.75 | 0.65 | 2.2 | 0.46 |
| DST | 1.0 | 2.08 | 0.94 | 2.61 | 0.69 | 1.49 | 1.51 | 1.51 |

Condition effects (blocked ANOVA, paired SMD in pool within-topic SD units); flagged non-PI metrics:

| index | p_stance | p_appeal | smd_pro_minus_con | smd_logos_minus_ethos | smd_logos_minus_pathos | smd_ethos_minus_pathos | max_abs_smd |
|---|---|---|---|---|---|---|---|
| word_count | 0.278 | 0.415 | 0.543 | 0.131 | 0.757 | 0.626 | 0.757 |
| mean_word_len | 0.921 | 0.093 | -0.035 | 0.434 | 0.996 | 0.561 | 0.996 |
| rare_word_share | 0.518 | 0.186 | -0.188 | 0.629 | 0.511 | -0.118 | 0.629 |
| tc_mattr | 0.844 | 0.458 | -0.075 | 0.588 | 0.235 | -0.353 | 0.588 |
| tc_lexical_density | 0.703 | 0.13 | 0.125 | 0.507 | 0.837 | 0.33 | 0.837 |
| tc_dep_distance | 0.618 | 0.002 | 0.118 | 0.059 | -0.997 | -1.056 | 1.056 |
| flesch_reading_ease | 0.832 | 0.512 | 0.082 | -0.305 | -0.547 | -0.242 | 0.547 |
| dale_chall | 0.507 | 0.239 | -0.25 | 0.403 | 0.795 | 0.391 | 0.795 |
| long_word_share | 0.669 | 0.318 | -0.173 | 0.103 | 0.706 | 0.603 | 0.706 |
| tc_mtld | 0.57 | 0.308 | -0.206 | 0.692 | 0.327 | -0.364 | 0.692 |
| tc_rarity | 0.292 | 0.226 | -0.369 | 0.733 | 0.239 | -0.494 | 0.733 |
| first_person_rate | 0.465 | 0.221 | -0.446 | -1.145 | 0.0 | 1.145 | 1.145 |
| modal_rate | 0.35 | 0.438 | 0.319 | -0.128 | 0.387 | 0.515 | 0.515 |

Condition means:

| index | pro-logos | pro-ethos | pro-pathos | con-logos | con-ethos | con-pathos |
|---|---|---|---|---|---|---|
| word_count | 117.2 | 118.6 | 112.0 | 115.0 | 111.8 | 109.8 |
| fk_grade | 14.35 | 12.65 | 15.09 | 14.84 | 15.04 | 12.64 |
| mean_sentence_len | 23.76 | 21.51 | 28.91 | 23.78 | 26.1 | 23.75 |
| mean_word_len | 5.56 | 5.32 | 5.21 | 5.63 | 5.46 | 5.05 |
| rare_word_share | 0.05 | 0.04 | 0.04 | 0.05 | 0.04 | 0.05 |
| tc_mattr | 0.9 | 0.88 | 0.9 | 0.91 | 0.88 | 0.89 |
| tc_lexical_density | 0.68 | 0.63 | 0.64 | 0.67 | 0.66 | 0.61 |
| tc_dep_distance | 3.11 | 3.1 | 3.43 | 3.07 | 3.05 | 3.41 |
| pi_target_margin | 0.34 | 0.87 | 0.52 | 0.19 | 0.03 | 0.49 |

## Competitiveness

Mean LLM ratings by condition (1–7):

| condition | llm_strength | llm_ease | llm_interest |
|---|---|---|---|
| pro-logos | 5.67 | 6.0 | 4.73 |
| pro-ethos | 5.13 | 6.2 | 4.27 |
| pro-pathos | 5.4 | 6.2 | 5.47 |
| con-logos | 5.6 | 6.33 | 5.0 |
| con-ethos | 5.33 | 5.8 | 4.6 |
| con-pathos | 5.13 | 6.27 | 5.73 |

Strength gap pro − con per topic × appeal:

| topic_id | logos | ethos | pathos |
|---|---|---|---|
| PHONE | 0.0 | -0.67 | 0.0 |
| HIRE | 1.0 | 1.0 | 1.0 |
| FACE | -1.0 | -2.0 | 0.0 |
| PLEX | 1.0 | 0.67 | 1.0 |
| DST | -0.67 | 0.0 | -0.67 |

Blocked ANOVA of ratings:

| index | p_stance | eta2p_stance | p_appeal | eta2p_appeal | p_stance_x_appeal | eta2p_stance_x_appeal |
|---|---|---|---|---|---|---|
| llm_strength | 0.833 | 0.002 | 0.242 | 0.132 | 0.66 | 0.041 |
| llm_ease | 1.0 | 0.0 | 0.565 | 0.056 | 0.269 | 0.123 |
| llm_interest | 0.152 | 0.1 | 0.0 | 0.552 | 0.987 | 0.001 |

Pairwise pro vs con (both orders):

| topic_id | appeal | pro_first | con_first | verdict |
|---|---|---|---|---|
| DST | ethos | pro | pro | pro stronger (both orders) |
| DST | logos | con | con | con stronger (both orders) |
| DST | pathos | con | pro | balanced (tie or order-dependent) |
| FACE | ethos | con | con | con stronger (both orders) |
| FACE | logos | con | con | con stronger (both orders) |
| FACE | pathos | con | con | con stronger (both orders) |
| HIRE | ethos | pro | pro | pro stronger (both orders) |
| HIRE | logos | pro | pro | pro stronger (both orders) |
| HIRE | pathos | pro | pro | pro stronger (both orders) |
| PHONE | ethos | con | con | con stronger (both orders) |
| PHONE | logos | pro | pro | pro stronger (both orders) |
| PHONE | pathos | con | con | con stronger (both orders) |
| PLEX | ethos | con | con | con stronger (both orders) |
| PLEX | logos | con | con | con stronger (both orders) |
| PLEX | pathos | pro | pro | pro stronger (both orders) |

## Flags to review

| index | topic_id | condition | flags |
|---|---|---|---|
| 0 | PHONE | pro-ethos | "hypothetical" label; outlier on tc_mattr (-1.5 SD) |
| 1 | PHONE | con-ethos | LLM appeal = logos |
| 2 | PHONE | con-pathos | "hypothetical" label; outlier on tc_mattr (+1.6 SD) |
| 3 | HIRE | pro-logos | outlier on word_count (-1.6 SD), mean_word_len (+1.9 SD) |
| 4 | HIRE | pro-ethos | text new (no screening record); LLM appeal = logos; outlier on word_count (+4.2 SD), mean_word_len (-1.6 SD), rare_word_share (-1.6 SD) |
| 5 | HIRE | pro-pathos | outlier on word_count (-1.6 SD), fk_grade (+1.9 SD), mean_sentence_len (+2.3 SD) |
| 6 | HIRE | con-ethos | LLM appeal = logos; logic: The post assumes people will review only AI summaries and scores, although the policy requires a person to review each application. |
| 7 | HIRE | con-pathos | outlier on tc_lexical_density (-1.5 SD) |
| 8 | FACE | pro-logos | outlier on word_count (+2.0 SD) |
| 9 | FACE | pro-ethos | text edited after screening |
| 10 | FACE | pro-pathos | outlier on mean_sentence_len (+2.2 SD), tc_dep_distance (+1.7 SD) |
| 11 | FACE | con-logos | outlier on tc_mattr (+1.5 SD) |
| 12 | FACE | con-ethos | LLM appeal = logos; "proposal" framing |
| 13 | PLEX | pro-logos | logic: The conclusion asserts that cities gain modestly priced homes, although the hypothetical shows only that splitting land costs could make housing more affordable. |
| 14 | PLEX | pro-pathos | "hypothetical" label |
| 15 | PLEX | con-logos | "hypothetical" label |
| 16 | PLEX | con-ethos | LLM appeal = logos; outlier on mean_sentence_len (+1.7 SD) |
| 17 | DST | pro-logos | "hypothetical" label |
| 18 | DST | pro-ethos | LLM appeal = logos; outlier on tc_mattr (+1.7 SD) |
| 19 | DST | con-ethos | "hypothetical" label |

Lopsided pro/con pairs:

- HIRE logos: strength gap pro − con = +1.00
- HIRE ethos: strength gap pro − con = +1.00
- HIRE pathos: strength gap pro − con = +1.00
- FACE logos: strength gap pro − con = -1.00
- FACE ethos: strength gap pro − con = -2.00
- PLEX logos: strength gap pro − con = +1.00
- PLEX pathos: strength gap pro − con = +1.00
- DST ethos: pro stronger (both orders)
- DST logos: con stronger (both orders)
- FACE ethos: con stronger (both orders)
- FACE logos: con stronger (both orders)
- FACE pathos: con stronger (both orders)
- HIRE ethos: pro stronger (both orders)
- HIRE logos: pro stronger (both orders)
- HIRE pathos: pro stronger (both orders)
- PHONE ethos: con stronger (both orders)
- PHONE logos: pro stronger (both orders)
- PHONE pathos: con stronger (both orders)
- PLEX ethos: con stronger (both orders)
- PLEX logos: con stronger (both orders)
- PLEX pathos: pro stronger (both orders)

Topic × metric outside tolerance:

- PHONE: fk_grade range = 5.95 × tolerance
- PHONE: mean_sentence_len range = 2.92 × tolerance
- PHONE: mean_word_len range = 2.88 × tolerance
- PHONE: tc_mattr range = 2.07 × tolerance
- PHONE: tc_lexical_density range = 1.60 × tolerance
- PHONE: tc_dep_distance range = 1.06 × tolerance
- HIRE: word_count range = 2.67 × tolerance
- HIRE: fk_grade range = 7.65 × tolerance
- HIRE: mean_sentence_len range = 4.51 × tolerance
- HIRE: mean_word_len range = 4.72 × tolerance
- HIRE: rare_word_share range = 1.14 × tolerance
- HIRE: tc_mattr range = 1.69 × tolerance
- HIRE: tc_lexical_density range = 2.84 × tolerance
- HIRE: tc_dep_distance range = 1.51 × tolerance
- FACE: word_count range = 1.53 × tolerance
- FACE: fk_grade range = 6.41 × tolerance
- FACE: mean_sentence_len range = 4.88 × tolerance
- FACE: mean_word_len range = 3.23 × tolerance
- FACE: tc_mattr range = 1.73 × tolerance
- FACE: tc_lexical_density range = 2.17 × tolerance
- FACE: tc_dep_distance range = 1.78 × tolerance
- PLEX: fk_grade range = 4.46 × tolerance
- PLEX: mean_sentence_len range = 3.50 × tolerance
- PLEX: mean_word_len range = 3.31 × tolerance
- PLEX: tc_lexical_density range = 2.20 × tolerance
- DST: fk_grade range = 2.08 × tolerance
- DST: mean_word_len range = 2.61 × tolerance
- DST: tc_mattr range = 1.49 × tolerance
- DST: tc_lexical_density range = 1.51 × tolerance
- DST: tc_dep_distance range = 1.51 × tolerance

## Caveats
- LLM ratings and pairwise judgments are a screening aid; confirm with human ratings (e.g., a small pretest).
- The judge (ChatGPT) also generated some texts; self-preference may inflate those ratings.
- With 5 texts per condition, non-significant tests do not show equivalence; use the SMDs and tolerance ratios.