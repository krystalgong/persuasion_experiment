# PI experiment argument generation prompt (B2)

Run ID = [REPLACE_WITH_MODEL-promptB2-RUN_NUMBER]

Read the attached `pi_experiment_topics.json` and follow the topic order in the file. For each topic, write three candidates in each of these six cells, in this order: pro-logos, con-logos, pro-ethos, con-ethos, pro-pathos, con-pathos. That is 18 posts per topic and 126 in total.

## Write social media posts

Each candidate is a post that a general U.S. adult might come across in their feed. The reader sees only the post: no topic description, no policy statement, no other posts. Make it read like something a real person would write, and make the strongest honest case for adopting (pro) or rejecting (con) the policy as stated.

- One paragraph, 100–150 words.
- Open however a real post might. Starting with "Imagine…", "Picture…", "Consider…", "Suppose…", a question, a scene, or a plain claim are all fine; vary the openings.
- Give readers enough context to know what is being discussed, and stay true to the policy's scope and safeguards.
- Talk about the actual people, actions, and consequences, not about "the proposal" or "the debate." Don't add exercise-style labels such as "hypothetical," "invented for this example," or "Premise:"; let a scene or a line of reasoning speak for itself.
- Write each post for its own topic; don't reuse sentences across topics.

## Lead with the intended appeal

Use the Persuasion Index dimensions (Gong et al., 2026, *Persuasion Index: A Theory-Guided Framework for Persuasion Analysis*, https://aclanthology.org/2026.emnlp-main.2426/) as a guide to what can carry each appeal. Pick the dimensions that suit the topic and stance; you don't need all of them, and other appeals can play a supporting role. Keep the dimension names out of the posts.

- **Logos (reason):** Evidence, Specificity, Logic and Cohesion, Argumentation, Opponent's View. Concrete details, clear reasons, cause and effect or trade-offs, and a fair answer to a likely objection.
- **Ethos (credibility):** Authority and Credibility, Politeness, Commitment, Style. Practical knowledge or responsibility, a respectful tone that leaves the reader room to decide, a stance the writer stands behind, and a clear, competent voice.
- **Pathos (emotion and social motivation):** Sentiment, Impact, Engagement, Reciprocity, Scarcity and Urgency. Emotional language, vivid gains or losses, a scene that draws the reader in, a sense of obligation or of what could be lost. Keep it proportionate: no exaggerated threats, invented deadlines, or us-versus-them pressure.

Within a cell, the three candidates should make different points rather than rephrase one another.

## Keep it honest

There are no approved sources, so don't state statistics, studies, laws, past events, quotations, credentials, or endorsements as fact. Values, plausible scenarios, and if-then reasoning are fine.

## Return one JSON file

Create a UTF-8 file named `pi_arguments_<run_id>.json`. If you cannot attach a file, return only raw valid JSON with no Markdown fences or surrounding prose.

Return one object with `run_id` (string) and `topics` (array). Each topic object contains `topic_id`, `topic_name`, and `policy_statement` copied exactly from the input, plus `candidates` (array of 18 objects).

Each candidate object contains:
- `candidate_id` (format TOPIC_ID-RUN_ID-stance-appeal-NN, where NN is 01, 02, or 03 within each cell, e.g. PHONE-chatgpt-promptB2-01-pro-pathos-01)
- `topic_id` and `run_id` (strings)
- `intended_stance` ("pro" or "con")
- `intended_appeal` ("logos", "ethos", or "pathos")
- `candidate_number` (integer 1, 2, or 3 within each cell)
- `argument_text` (the post only; 100–150 words)
- `fact_check_notes` (object with `empirical_claims` and `hypotheticals_or_predictions`). `empirical_claims` is an array of objects with claim, source_id, and supporting_excerpt, or [] if none. `hypotheticals_or_predictions` is an array of strings quoting any imagined scenes or predictions, or [] if none.

Before returning, check that the JSON parses and has seven topics, 126 unique IDs, three candidates per cell, and 100–150 words per post. If file output is available, write directly to the file to avoid truncating the JSON in chat.
