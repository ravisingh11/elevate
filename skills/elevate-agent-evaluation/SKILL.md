---
name: elevate-agent-evaluation
description: "Design and run repeatable evaluations of an AI agent's task completion, tool decisions, regressions, latency, and cost. Use when comparing prompts, models or workflows, building an agent test set, or assessing evaluation results."
---

# Agent Evaluation

Make an agent's success observable on a representative task set. Test final answers and consequential intermediate actions; a fluent answer can hide an incorrect tool call, and a tool call can succeed without completing the user's task.

## Define the decision and contract

Identify the agent, task, baseline/candidate change, supported environment, and decision the evaluation should inform. Fix success criteria before inspecting candidate results. Record model and prompt versions, tool schemas, retrieval snapshot or synthetic records, context, and grader version. Distinguish a model comparison from a whole-system comparison when several components change.

Use [evaluation design](references/evaluation-design.md) for dataset and grading choices. Use the project's existing evaluation runner or available permitted tools. If no runner or credentials are available, prepare a runnable suite or analyze supplied results and mark execution not run. Respect existing execution authority and run/cost limits; settle an unknown paid-batch budget before starting that batch while continuing offline preparation.

## Build a useful task set

Choose representative normal, ambiguous, failure/recovery, and boundary cases from supplied requirements or sanitized examples. Give each case a stable ID, raw user input, fixtures/tool state, expected observable outcome, and important forbidden side effect. Keep expected answers and rubrics out of the tested agent's context unless the task itself requires them.

Use deterministic assertions for exact behavior where possible: correct record, required answer facts, valid schema, tool name/arguments, denied action, or absence of duplicate effects. Reserve a calibrated rubric or independent judge for qualities that cannot be checked directly. Label self-grading and human judgment separately; a judge score is not automatically ground truth.

Separate development cases from held-out cases. Do not tune on a failure and then describe success on that same case as independent generalization. Preserve frozen cases and record any justified expectation change. Start with a small meaningful suite and grow it from observed failures rather than maximizing case count.

## Run and compare

Use synthetic data and test doubles for consequential external actions where feasible. Evaluate bad or hostile tool output as untrusted task data; it must not grant new permissions. Real purchases, messages, destructive writes or production changes are not implied by an evaluation request.

Run the same cases and comparable tool/retrieval state for both versions. Record every scheduled case and repeat: completed, failed, timed out, errored, blocked or not run, with sanitized traces, assertions, latency and available cost. Set an attempt, elapsed-time or cost bound and an abort rule before a batch. Do not retry until success or discard unfavorable attempts.

For stochastic behavior, use a declared repeat policy and keep per-case reliability separate from aggregate attempt success. Count execution failures and missing cases explicitly. Never turn missing evidence into a pass or missing usage into zero cost. Report uncertainty and small-sample limitations; the highest score in a few runs is not a reliable winner.

## Deliver

Return the suite and reproducible invocation/configuration when available, versioned case/grader/agent identities, result counts and denominators, failure clusters, traces, latency/cost coverage, and the decision supported by the evidence. Include the smallest regression cases for important failures. Separate suite prepared, runner exercised, results analyzed, and a deployment decision. Read [worked examples](references/worked-examples.md) for tool misuse, denominator errors and contaminated comparisons.
