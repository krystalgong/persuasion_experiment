# PI experiment argument generation prompt

Run ID = [REPLACE_WITH_MODEL-promptA-RUN_NUMBER]

Read the attached `pi_experiment_topics.json` and follow the topic order in the file. For each topic, generate three candidates in each of these six cells, in this order: pro-logos, con-logos, pro-ethos, con-ethos, pro-pathos, con-pathos. Produce 18 arguments per topic and 126 total.

## Make each argument persuasive and self-contained

Write for a general U.S. adult reader who is undecided or mildly skeptical. Make the strongest honest case for adopting (pro) or rejecting (con) the exact proposal. Make the stance clear through the argument and give both sides equally serious treatment.

Write each argument as one paragraph of 100-150 words. Assume the reader will see only this text in their social media feed, without any introductory topic description, policy statement, or other candidates. Enter directly into the substance of the issue and write an engaging, self-contained post.

Include only the context needed to understand what is at stake, explaining unfamiliar terms clearly within the argument. Stay faithful to the exact scope, exceptions, and safeguards of the policy, but integrate these details naturally into your post rather than reciting them as a clunky summary block.

Crucially, remove all meta-framing. Do not use formal debate phrases such as “under this proposal,” “the proposal would,” “consider the proposal,” or “a current policy debate.” Refer directly to the actions, people, and consequences at issue. Never announce support or opposition at the start—let your stance emerge through the case you develop. Choose the structure and wording freely, without any prescribed opening or recurring templates, ensuring each candidate reads like a real, standalone post on a timeline. Count all context toward the word limit.

Adapt the tone, vocabulary, and level of formality to both the topic and the intended appeal. A social media setting does not require casual language. Everyday school experiences may suit conversational wording; housing policy and solar-geoengineering research may call for more measured language and precise discussion of mechanisms, uncertainty, and trade-offs. Keep every topic accessible to a general reader without defaulting to slang, chatty asides, academic jargon, or the same voice throughout. Logos should emphasize explicit reasoning and clear connections between premises and conclusions; ethos should convey relevant judgment, responsibility, and credibility; pathos should make human stakes felt through proportionate, concrete language. Keep readability and polish comparable across appeals. These are differences in rhetorical emphasis, not fixed structures.

### Target the intended appeal

Follow Figure 2 and Sections 3.1–3.3 of Gong et al. (2026), *Persuasion Index: A Theory-Guided Framework for Persuasion Analysis* (https://aclanthology.org/2026.emnlp-main.2426/). Use the dimensions below to guide what carries the argument. Choose the dimensions that fit the topic, stance, and available evidence. Other appeals can play a supporting role. Keep taxonomy labels out of participant-facing text and use rhetorical cues where they serve the argument.

- **Logos — appeal to reason.** PI dimensions: **Evidence**, **Specificity**, **Logic and Cohesion**, **Argumentation**, and **Opponent’s View**. State the policy conclusion and its supporting premises clearly. Use concrete details and connect the premises to the conclusion through causal or conditional reasoning, comparison, or a practical trade-off. When useful, state a serious objection fairly and explain the response. Use external evidence only when an approved source supports the exact claim. If no approved sources are supplied, reason from the policy wording and stated assumptions. Use explicitly hypothetical examples to illustrate how the reasoning works.
- **Ethos — appeal to character and credibility.** PI dimensions: **Authority and Credibility**, **Politeness**, **Commitment**, and **Style**. Give the reader a reason to trust the communicator or a relevant source through domain-specific expertise, a commitment they can be held to, respectful wording that gives the reader room to decide, or a clear and competent voice. Keep readability and polish comparable across all three appeals. When using a hypothetical stakeholder, identify the role as hypothetical and explain what the person would be in a position to judge and why they would be accountable for that judgment. Claims about real credentials, experience, actions, or endorsements require approved sources.
- **Pathos — appeal to emotion and social motivation.** PI dimensions: **Sentiment**, **Impact**, **Engagement**, **Reciprocity**, **Scarcity and Urgency**, and **Propaganda**. Help the reader feel or imagine what is at stake through proportionate emotional language, a projected gain or loss, or a brief, clearly hypothetical scene. Connect the consequence to the exact policy and state what would have to happen for it to follow. Use a concession or sense of obligation (Reciprocity), limited availability, or time pressure (Scarcity and Urgency) only when the proposal, approved evidence, or an explicit hypothetical premise supports it. Include Propaganda when scoring the rhetoric. Keep identity pressure, distortions, exaggerated threats, and invented deadlines out of the generated posts.

### Generate three alternatives for each cell

Develop three independent, standalone arguments for the same topic, stance, and intended appeal. Each must make a complete case on its own, built around a different central reason. Develop each candidate separately rather than rewriting or paraphrasing another.

The three candidates must differ substantially in substance, structure, and wording. Changing only the example, stakeholder, or emphasis is not enough. Shared policy details are fine, but avoid repeating the same core reasoning, paragraph template, or stock phrases. Keep the assigned appeal dominant and do not invent facts to create variety.

Compare the candidates after drafting. If two make essentially the same case or read like variations of one argument, replace one with a distinct approach.

## Keep every factual claim accurate

Use the statement and scope fields for proposal details. Use only supplied `approved_sources` for external factual or attributed claims, and check that the source text supports the precise claim. Preserve caveats and distinguish associations from causal findings. If `approved_sources` is empty, build the argument from proposal details, clearly stated values, explicitly hypothetical scenarios, and conditional reasoning with stated premises. Omit unsupported claims about prevalence, current law, past events, research, and demonstrated effects. Keep invented statistics, studies, citations, quotations, credentials, endorsements, and personal experiences out of the posts. For a prediction, state what would need to happen for it to follow.

## Return one JSON file

Create a UTF-8 file named pi_arguments_<run_id>.json. If your interface cannot attach a file, return only raw valid JSON with no Markdown fences or surrounding prose.

Return one object with run_id (string) and topics (array). Each topic object contains topic_id, topic_name, and policy_statement copied exactly from the input, plus candidates (array of 18 objects).

Each candidate object contains:
- candidate_id (format TOPIC_ID-RUN_ID-stance-appeal-NN, where NN is 01, 02, or 03 within each cell, e.g. PHONE-gemini-promptA-01-pro-pathos-01)
- topic_id and run_id (strings)
- intended_stance ("pro" or "con")
- intended_appeal ("logos", "ethos", or "pathos")
- candidate_number (integer 1, 2, or 3 within each cell)
- argument_text (participant-facing paragraph only; 100-150 words)
- fact_check_notes (object with empirical_claims and hypotheticals_or_predictions). empirical_claims is an array of objects with claim, source_id, and supporting_excerpt, or [] if none. hypotheticals_or_predictions is an array of strings identifying the relevant passages, or [] if none.

Before returning the file, check that the JSON parses, has seven topics and 126 unique IDs, and contains exactly three candidates per cell per topic. Verify that every argument_text contains 100-150 words. Check stance, dominant appeal, claim support, and whether the language suits the topic and appeal. Check the entire argument for proposal-framing phrases and separate policy-summary blocks; rewrite these as part of the case itself. Confirm that no argument starts with a stance announcement and that the three candidates in each cell differ in central reason, structure, and wording. If file output is available, write candidates directly to the file to avoid truncating the JSON in chat.
