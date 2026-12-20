# Evaluation design

## Case and result records

A reusable case needs an ID, task family, prompt, fixture/tool-state identity, expected observations, forbidden effects, grader and version, and split (development or held-out). Record assumptions when no product contract is supplied. Do not place the answer or grader-only rubric in a fixture the tested agent can read.

A result needs the case ID, agent configuration/revision, attempt index, fixture identity, status, final output, relevant tool trace, assertion outcomes and time limit. Add latency and measured usage/cost where the runner exposes them. Keep tokens, customer content and private tool payloads out of the retained trace; use synthetic records and typed placeholders.

Track transport and infrastructure errors independently from task-level mistakes, but include their effect on completion. A blocker external to the agent can explain a result without making the affected task a pass.

## Grading

- **Deterministic checks:** Prefer exact identity, required facts, schema validity, state invariants and tool argument checks over broad text similarity. A semantically correct answer may use different wording.
- **Tool sequences:** Check consequential requirements, not one arbitrary valid order. Verify both necessary actions and prohibited effects. A fake tool returning success does not establish a real external action.
- **Rubric/LLM judgments:** Define anchored criteria and calibrate against representative human-reviewed examples. Record the grader configuration and disagreements. Keep the candidate's answer from rewriting the grading rules.
- **Human review:** Use it for ambiguous failures, consequential errors and judge disagreement; record that it is a judgment and who or what role supplied it without exposing personal data.

## Denominators and comparability

Report the planned cases and repeats, all observed attempts by status, and missing results. For an attempt completion rate, divide successful completed attempts by the declared scheduled attempts; also report completed-only rates if useful and label them. Do not silently exclude timeouts, blocked cases or missing records to inflate the headline.

An assertion pass rate is not a case pass rate. A task with nine cosmetic checks and one failed authorization check must not be called successful because nine of ten checks passed. Define critical gates explicitly.

Use identical case splits, comparable retrieval snapshots and declared settings for baseline/candidate comparisons. Record absent cost as unknown, separately from measured zero; distinguish billed or measured costs from estimates. Report the coverage and basis of cost/latency aggregates. A cheaper but less reliable candidate may fail the user's decision criterion.

## Method reference

[OpenAI's agent evaluation guidance](https://developers.openai.com/api/docs/guides/agent-evals) describes inspecting traces and turning failures into repeatable tests. The workflow here is provider-neutral and does not require OpenAI, a paid API, or a specific evaluation framework.
