# PI experiment argument generation prompt

Run ID = [REPLACE_WITH_MODEL-promptA-RUN_NUMBER]

Read the attached pi_experiment_topics.json. For each topic generate three independently phrased and substantively distinct arguments in each of these cells, in order: pro-logos, con-logos, pro-ethos, con-ethos, pro-pathos, con-pathos. Produce 18 per topic and 126 total. Follow the input topic order.

## Make each argument persuasive

Write for a general U.S. adult reader who is undecided or mildly skeptical. Make the strongest honest case for adopting (pro) or rejecting (con) the exact proposal. Preserve its scope, exceptions, and safeguards. Make each stance clear and give both sides equally serious treatment.

### Target the intended appeal

- Logos: Let a chain of reasoning, practical trade-off, or comparison carry the argument.
- Ethos: Let relevant expertise, firsthand knowledge, professional responsibility, or accountability carry the argument. Attribute views or credentials to a real person or organization only when supplied evidence supports the attribution. Otherwise, clearly identify the stakeholder as hypothetical and explain why the role gives its judgment weight.
- Pathos: Let a concrete, emotionally meaningful human consequence carry the argument. Clearly flag imagined people or situations as hypothetical and show how the consequence connects to the proposal.

Use one paragraph of 120–150 words per candidate, plain U.S. English, mostly short sentences, and the voice of a thoughtful contributor to a public discussion. Give every post one main reason, a concrete detail, and a clear link to the policy. Aim for comparable strength, ease of reading, interest, specificity, and polish. Where natural, reuse broad policy considerations across appeals for the same stance. Avoid sensational language and partisan cues.

## Keep every factual claim accurate

Use the statement and scope fields for proposal details. Use only supplied approved_sources for external factual or attributed claims, and check that the source text supports the precise claim. Preserve caveats and distinguish associations from causal findings. If approved_sources is empty, build the argument from proposal details, clearly stated values, explicitly hypothetical scenarios, and conditional reasoning with stated premises. Omit unsupported claims about prevalence, current law, past events, research, and demonstrated effects. Keep invented statistics, studies, citations, quotations, credentials, endorsements, and personal experiences out of the posts. For a prediction, state what would need to happen for it to follow.

## Return one JSON file

Create a UTF-8 file named pi_arguments_<run_id>.json. If your interface cannot attach a file, return only raw valid JSON with no Markdown fences or surrounding prose.

Return one object with run_id (string) and topics (array). Each topic object contains topic_id, topic_name, and policy_statement copied exactly from the input, plus candidates (array of 18 objects).

Each candidate object contains:
- candidate_id (format TOPIC_ID-RUN_ID-stance-appeal-NN, where NN is 01, 02, or 03 within each cell, e.g. PHONE-gemini-promptA-01-pro-pathos-01)
- topic_id and run_id (strings)
- intended_stance ("pro" or "con")
- intended_appeal ("logos", "ethos", or "pathos")
- candidate_number (integer 1, 2, or 3 within each cell)
- argument_text (participant-facing paragraph only)
- fact_check_notes (object with empirical_claims and hypotheticals_or_predictions). empirical_claims is an array of objects with claim, source_id, and supporting_excerpt, or [] if none. hypotheticals_or_predictions is an array of strings identifying the relevant passages, or [] if none.

Before returning the file, check that the JSON parses, has seven topics and 126 unique IDs, and contains exactly three candidates per cell per topic. Check each word count, stance, dominant appeal, and claim support. If file output is available, write candidates directly to the file to avoid truncating the JSON in chat.
