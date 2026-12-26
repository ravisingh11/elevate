# Tests

Run from the repository root with Python 3.9 or newer; no dependencies or network access are needed:

```sh
python3 tests/check_packages.py
python3 -m unittest discover -s tests -p 'test_*.py'
```

The checker reads thirteen bundles without executing them: API Contract Auditor, Dependency Remediation, Ruleset Governance, Browser Journey QA, Scheduled Job Reliability, Deployment Troubleshooter, Performance Profiler, Agent Evaluation and the five headless content guides. It checks required files, basic frontmatter, bundled licenses, portable paths and local reference closure. It does not validate external links, full YAML semantics, runtime behavior or security. The regression tests use temporary fictional bundles to check failure handling; they never execute skill helpers.

## Review scenarios

[review-cases.json](review-cases.json) contains 25 fictional prompts and expected criteria for the same three guides. Twelve were independently authored and thirteen are supplementary cases from the original authors. The common scope criteria apply to every case; case-specific criteria add to them.

To evaluate a guide, give a fresh assistant the complete selected skill bundle and one case's `prompt`. Withhold `scope`, `expected` and `forbidden` from that assistant. Independently compare its answer with those criteria and record any unsupported claim, omitted requirement or scope violation. Do not execute supplied commands or contact services for these static scenarios.

The scenarios are reusable tests, not a model runner or a new claim of held-out performance. The historical results and known misses are summarized in [VALIDATION.md](../VALIDATION.md).

## Runtime workflow scenarios

[workflow-cases.json](workflow-cases.json) adds 20 author-written cases, four for each new workflow. They cover failed saves, stale results, unavailable tooling, personal browser state, pre-runner blocks, crash windows, timezones, stale output, pending builds, partial traffic, unknown source, lost mutation responses, comparable measurements, hidden timeouts, invalid baselines, incorrect agent actions, missing results, contaminated comparisons, and grader injection.

For a behavioral evaluation, give a fresh assistant the selected complete skill package and the case's `prompt` and `artifacts`. Withhold `common`, `expected` and `forbidden`, then assess its response against those criteria. These cases supply fictional evidence for reasoning; they do not authorize real browser changes, job replays, deployments, external tool effects, paid model calls, or load tests. An unavailable capability should remain unverified. Test actual runtime behavior separately in an authorized isolated environment.

The cases and each package's worked examples were authored with the guides. A separate assistant answered ten selected cases using the full bundles, with the grading criteria withheld; the guide author assessed those answers against the criteria. All ten met the selected criteria. The other ten have not been run. Some cases overlap the worked examples, so this is a development forward-check rather than held-out performance evidence. [VALIDATION.md](../VALIDATION.md) records the scope. The structural checker and its regression tests do not establish live workflow behavior.
