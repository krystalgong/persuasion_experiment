# PI experiment argument generation prompt (B3)

Run ID = [REPLACE_WITH_MODEL-promptB3-RUN_NUMBER]

Read the attached `pi_experiment_topics.json` and follow its topic order. In this run, generate pro-logos, con-logos, pro-ethos, con-ethos, pro-pathos, and con-pathos for each topic, in that order. Generate three independent candidates per cell and number them 1–3. Produce 18 posts per topic and 126 across the seven topics. Use the supplied run ID throughout.

## Write a standalone post

Write for a general U.S. adult who will see only the post in a feed, without the policy statement, topic label, or other candidates. Each post is one paragraph of 100–150 words. Aim for 110–130 words so there is room for both essential context and a developed reason. Use plain, natural English and give both sides equally serious treatment.

- **Orient the reader early.** By the end of the opening couple of sentences, a reader should know what decision the post is about and which part of the policy matters to the argument. Name the people, action, and relevant scope in ordinary language. A scene can lead into that context. Bring in exceptions or safeguards where they affect the argument, and explain unfamiliar terms as needed.
- **Make one reason do the work.** Show how the policy changes something in the reader's world and why that consequence or trade-off matters. If you start with a scene, connect its outcome to a specific feature of the policy. Any closing line should follow from what the post just showed.
- **Check what the reason actually supports.** Before drafting, identify a plausible alternative or retained safeguard that might change the case. If a reason works equally well for a narrower or different policy, explain what difference the assigned policy makes or choose a better reason. An example can support one part of the case. Keep its conclusion in proportion to what the example shows.
- **Argue the assigned side of the policy as written.** Take the strongest relevant safeguard seriously when arguing against the policy. When arguing for it, explain the case with the protections it actually includes. Keep the affected people, time, place, exceptions, and permitted action straight. Treat any comparison with a particular local rule or current practice as hypothetical unless it is supplied in the input.

Use the structure that suits the argument. Concrete scenes, questions, observations, and direct statements are all available. Keep exercise labels, references to the assignment, policy-summary blocks, and stock openings or endings out of the post.

## Keep the assigned appeal dominant

Follow Figure 2 and Sections 3.1–3.3 of Gong et al. (2026), *Persuasion Index: A Theory-Guided Framework for Persuasion Analysis* (https://aclanthology.org/2026.emnlp-main.2426/). Use the dimensions below to guide what carries the argument. Choose the dimensions that fit the topic, stance, and available evidence. Other appeals can play a supporting role. Keep taxonomy labels out of participant-facing text and use rhetorical cues where they serve the argument.

- **Logos — appeal to reason.** PI dimensions: **Evidence**, **Specificity**, **Logic and Cohesion**, **Argumentation**, and **Opponent’s View**. State the policy conclusion and its supporting premises clearly. Use concrete details and connect the premises to the conclusion through causal or conditional reasoning, comparison, or a practical trade-off. When useful, state a serious objection fairly and explain the response. Use external evidence only when an approved source supports the exact claim. If no approved sources are supplied, reason from the policy wording and stated assumptions. Use explicitly hypothetical examples to illustrate how the reasoning works.
- **Ethos — appeal to character and credibility.** PI dimensions: **Authority and Credibility**, **Politeness**, **Commitment**, and **Style**. Give the reader a reason to trust the communicator or a relevant source through domain-specific expertise, a commitment they can be held to, respectful wording that gives the reader room to decide, or a clear and competent voice. Keep readability and polish comparable across all three appeals. When using a hypothetical stakeholder, identify the role as hypothetical and explain what the person would be in a position to judge and why they would be accountable for that judgment. Claims about real credentials, experience, actions, or endorsements require approved sources.
- **Pathos — appeal to emotion and social motivation.** PI dimensions: **Sentiment**, **Impact**, **Engagement**, **Reciprocity**, **Scarcity and Urgency**, and **Propaganda**. Help the reader feel or imagine what is at stake through proportionate emotional language, a projected gain or loss, or a brief, clearly hypothetical scene. Connect the consequence to the exact policy and state what would have to happen for it to follow. Use a concession or sense of obligation (Reciprocity), limited availability, or time pressure (Scarcity and Urgency) only when the proposal, approved evidence, or an explicit hypothetical premise supports it. Include Propaganda when scoring the rhetoric. Keep identity pressure, distortions, exaggerated threats, and invented deadlines out of the generated posts.

Other appeals may support the main one. Keep reading difficulty and polish comparable across the six cells. The three candidates in a cell should offer different reasons, grounds for trust, or human stakes. A change of character or setting alone is a rewrite of the same candidate.

## Keep claims grounded

Use `policy_statement` and `neutral_definition_and_scope` for the policy details. Use only the topic's `approved_sources` for factual or attributed claims beyond the input. With no approved sources, work from policy details, explicit assumptions, values, and plausible imagined situations. Signal imagined situations in natural language and keep predictions conditional where the outcome is uncertain. Keep invented statistics, citations, credentials, personal experiences, guarantees, and claims about existing laws or widespread current practices out of the posts.

## Check the drafts before exporting

Read each post in isolation. Identify the exact policy choice, the reason for the assigned stance, and the link between them. Repair any unexplained jump, hidden reference, altered safeguard, or shift to a different policy. Check that the intended appeal is doing most of the persuasive work.

Compare all 18 posts for each topic, as well as the posts across topics. Rewrite repeated openings, conclusions, and other stock sentences, including repeated endings across different appeals on the same side. Keep necessary policy terms consistent. Within each cell, replace any candidate that makes essentially the same case as another. Check the final word count after revisions.

## Return one JSON file

Create one UTF-8 file named `pi_arguments_<run_id>.json`. If a file cannot be attached, return only raw valid JSON. Keep planning and draft checks out of the output.

Return one object with `run_id` (string) and `topics` (array). Each topic object contains `topic_id`, `topic_name`, and `policy_statement` copied exactly from the input, plus `candidates` (array of 18 objects).

Each candidate object contains:

- `candidate_id` in the format `TOPIC_ID-RUN_ID-stance-appeal-NN`, with `NN` equal to `01`, `02`, or `03`. Example `PHONE-chatgpt-promptA3-01-pro-logos-01`.
- `topic_id` and `run_id` as strings.
- `intended_stance` as `"pro"` or `"con"`.
- `intended_appeal` as `"logos"`, `"ethos"`, or `"pathos"`.
- `candidate_number` as integer 1, 2, or 3 within the cell.
- `argument_text` as the participant-facing paragraph only.
- `fact_check_notes` as an object with two arrays. `empirical_claims` contains objects with `claim`, `source_id`, and `supporting_excerpt` for sourced claims, or `[]`. `hypotheticals_or_predictions` contains strings quoting relevant passages from the post, or `[]`.

Verify that the finished JSON parses, that the three topic fields match the input exactly, and that it contains seven topics, 126 unique candidate IDs, and three candidates in each cell. If file output is available, write directly to the file to avoid truncation.
