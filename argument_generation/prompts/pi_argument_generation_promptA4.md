# PI Experiment Ethos Generation Prompt A4

Run ID = [REPLACE_WITH_MODEL-promptA4-RUN_NUMBER]

Read the attached pi_experiment_topics.json and follow its topic order. For each topic, write three pro-ethos posts followed by three con-ethos posts. Number candidates 1–3 within each condition. Generate six posts per topic and 42 posts across the seven topics.

## Write a post a reader can follow

Write one paragraph of 120–150 words for a general U.S. adult reading the post on its own. Use plain words and ordinary sentences. After one read, the reader should be able to say what the writer wants, why, and what the person in the role knows about the decision.

Give the reader enough context to understand the policy and the point at issue. Bring in the relevant provision where it matters to the argument. Keep the rest of the policy in the background.

## Let the role carry the argument

Before drafting, choose a role by asking what this person knows from doing the work that a reader might miss. Choose one specific detail that shows why their judgment matters. A title or a statement of responsibility adds little on its own.

Give the most space to the work and to the detail the person knows how to interpret. State one reason for the assigned stance and keep the inference brief. The reader should be able to follow the reason from that detail to the policy judgment in one step. Leave out extra benefits, objections, and predictions once the reader has enough to understand the position.

Open with a concrete part of the work in plain present tense. Keep staged hypothetical openings and emotional narration out of the post. Describe the role in the third person. First person is fine for expressing an opinion. Keep invented people, quotes, credentials, biographies, and firsthand claims out of the text.

## Stay within the policy and the evidence

Use policy_statement and neutral_definition_and_scope for the policy's actual terms. Distinguish what the policy permits from what it requires. Present a comparison rule as an alternative unless the input establishes that it is already in place.

The reason for the stance should hold under what the policy actually requires. A log, second reviewer, or audit can illustrate a practice someone could choose. If the case only works with that extra practice, choose a different reason.

Show why the point favors or opposes the policy as written. A pro post needs one reason the permission is worth giving. A con post needs one reason the stated safeguard falls short. Make uncertain consequences conditional where needed.

Use approved_sources for external facts and attributions. With no approved sources, describe the policy, the work the role involves, and the conditions in the post. Claims about how often something happens or what a policy usually causes require support.

## Draft and check the six posts

Before drafting, write three short reasons for each side. Check that they identify different benefits or costs. Changing the example or job title alone leaves the same reason in place.

Keep the pro and con posts comparable in how specifically they describe the work. Give each post an opening and ending that fit its own point. The stance can appear wherever it becomes clear.

Read each draft on its own. Retell the position and reason in one sentence. Then identify the one detail the person understands through the work. If that detail could be removed without changing how the reader weighs the reason, revise the post. If the strongest part of the draft is a long chain of reasoning or an emotional scene, simplify it and bring the work detail back into focus.

## Return one JSON file

Return pi_arguments_<run_id>.json in the existing experiment format. If file output is unavailable, return raw valid JSON. Keep planning and revision notes out of the output.

The top-level object contains run_id and topics. Each topic contains topic_id, topic_name, and policy_statement copied exactly from the input, plus a candidates array.

Each candidate contains:

- candidate_id in TOPIC_ID-RUN_ID-stance-ethos-NN format, with NN set to 01, 02, or 03
- topic_id and run_id
- intended_stance set to "pro" or "con"
- intended_appeal set to "ethos"
- candidate_number set to 1, 2, or 3 within the condition
- argument_text containing only the finished post
- fact_check_notes with empirical_claims and hypotheticals_or_predictions arrays, following the existing schema

Verify that the JSON parses and contains seven topics, 42 unique candidate IDs, and three posts per condition per topic. Keep each post within 120–150 words.