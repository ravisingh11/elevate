# Elevate

**44 agent skills for planning changes, finding defects, reviewing software, testing real workflows, writing documentation, and preparing releases.**

Give your coding assistant a repeatable way to approach a specific engineering task. Each Elevate skill sets out what to inspect, how to assess the evidence, and what a useful result should contain. Choose a skill for the job in front of you, supply the relevant files, and get findings or changes you can check.

[Get started](#get-started) · [Choose a skill](#choose-a-skill) · [Practical examples](#practical-examples) · [All 44 skills](#all-44-skills) · [Validation](#validation-and-tests) · [Contributing](CONTRIBUTING.md)

## Get started

### 1. Get the collection

Clone the repository and enter its directory:

```sh
git clone https://github.com/ravisingh11/elevate.git
cd elevate
```

You can also download the repository as a ZIP from GitHub. The packages are ordinary folders containing Markdown instructions and supporting files.

### 2. Install one skill

Start with [Test Gap Finder](skills/elevate-test-gap-finder/SKILL.md) to identify missing checks around a change. From the cloned repository, copy its complete folder to your assistant's skill location.

For a personal Codex installation:

```sh
mkdir -p "$HOME/.agents/skills"
cp -R skills/elevate-test-gap-finder "$HOME/.agents/skills/"
```

For a personal Claude Code installation:

```sh
mkdir -p "$HOME/.claude/skills"
cp -R skills/elevate-test-gap-finder "$HOME/.claude/skills/"
```

These examples assume the destination does not already contain that skill. For an existing installation, follow [Updating installed skills](#updating-installed-skills).

Keep the folder's `SKILL.md`, `LICENSE`, and any bundled references, scripts, or metadata together. Copying only `SKILL.md` can leave the instructions pointing to missing resources.

### 3. Give it a concrete task

In Codex, mention the installed skill explicitly:

```text
$elevate-test-gap-finder

Review the authentication changes in this working tree and the supplied test results.
Find the three most consequential missing tests. For each, give the input,
expected behavior, and assertion that would catch a regression. Report in chat.
```

In Claude Code, use `/elevate-test-gap-finder` followed by the same request.

### Installation locations

Choose a project location to share a skill with a repository, or a personal location to use it across your local projects.

| Assistant | Project location | Personal location | Explicit invocation |
| --- | --- | --- | --- |
| Codex | `.agents/skills/<skill-name>/` | `~/.agents/skills/<skill-name>/` | `$elevate-test-gap-finder` |
| Claude Code | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` | `/elevate-test-gap-finder` |

The resulting path should end in `<skill-name>/SKILL.md`. Project paths are relative to the target project, rather than this collection's root.

See the official [Codex skills guide](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skills guide](https://code.claude.com/docs/en/skills) for host discovery and invocation details. Other assistants supporting the [Agent Skills format](https://agentskills.io/) may accept these bundles; check their installation instructions and supported metadata. Compatibility with every host has not been evaluated here.

## Choose a skill

Start with the outcome you need. You can install individual skills without installing the whole collection.

| Your situation | Start here | Useful result |
| --- | --- | --- |
| A change needs review before it lands | [Code Review](skills/elevate-code-review/SKILL.md) | Introduced defects, supported triggers, and focused corrections |
| A feature behaves incorrectly and the cause is unclear | [Bug Hunter](skills/elevate-bug-hunter/SKILL.md) | Candidate bugs challenged against source and available evidence |
| You need to know what the tests miss | [Test Gap Finder](skills/elevate-test-gap-finder/SKILL.md) | Missing cases with observable outcomes and decisive assertions |
| A feature is too ambiguous to implement confidently | [Spec-Driven Development](skills/elevate-spec-driven-development/SKILL.md) | Requirements, design, tasks, and linked acceptance criteria |
| A client or SDK may break after an API change | [API Contract Auditor](skills/elevate-api-contract-auditor/SKILL.md) | Compatibility analysis across producer and consumer versions |
| A dependency advisory needs a considered repair | [Dependency Remediation](skills/elevate-dependency-remediation/SKILL.md) | A scoped proposal with verification and rollback requirements |
| Setup instructions have drifted from the implementation | [Docs Sync](skills/elevate-docs-sync/SKILL.md) | Documentation corrections grounded in current repository files |
| A candidate release needs a ship decision | [Release Readiness](skills/elevate-release-readiness/SKILL.md) | An artifact-bound assessment with unresolved release gaps |
| A UI fix needs verification across a whole user flow | [Browser Journey QA](skills/elevate-browser-journey-qa/SKILL.md) | Reproducible journey tests, recovery assertions, and actual browser results |
| A recurring job is late, duplicated, or publishing stale data | [Scheduled Job Reliability](skills/elevate-scheduled-job-reliability/SKILL.md) | A causal timeline, focused repair, and durable output/freshness checks |
| A merged fix is absent or the wrong version is serving | [Deployment Troubleshooter](skills/elevate-deployment-troubleshooter/SKILL.md) | Source-to-serving evidence and bounded recovery through the owning pipeline |
| A page, request, query, or job is too slow | [Performance Profiler](skills/elevate-performance-profiler/SKILL.md) | A measured bottleneck and comparable before/after results |
| An agent or prompt change needs a repeatable comparison | [Agent Evaluation](skills/elevate-agent-evaluation/SKILL.md) | Frozen cases, outcome/tool assertions, and complete results with time/cost coverage |

For a broader assessment, use [Full Product Review](skills/elevate-full-product-review/SKILL.md). For a known problem, a focused skill usually gives you a more useful starting point.

## How to ask for useful work

A good request names the task, the evidence, the boundaries, and the desired output. Include what you already know so the assistant can spend its effort on the uncertainty that matters.

```text
Skill: elevate-api-contract-auditor
Task: Assess whether the proposed response change remains compatible with the mobile client.
Evidence: The before/after schema, client decoder, fixtures, and dated test report.
Scope: Read the supplied files and results; produce a proposal.
Output: Findings ordered by impact, affected version combinations,
        evidence gaps, and the smallest decisive contract checks.
```

Useful context includes:

- **The exact target:** repository, working-tree change, comparison revisions, app version, or release artifact.
- **Expected behavior:** acceptance criteria, supported clients, and important failure or recovery cases.
- **Available evidence:** relevant source, schemas, sanitized logs, screenshots, manifests, or dated result exports.
- **The requested action:** assessment, proposed edits, authorized local implementation, or a written handoff.
- **The deliverable:** a short findings list, a change proposal, a local document, or scoped edits.

Use synthetic examples or redacted exports for sensitive systems. Identify missing evidence explicitly; an old service export or a test definition cannot establish a current runtime result.

## Practical examples

The paths below are illustrative. Replace them with the files and artifacts from your project. Use the appropriate explicit invocation for your assistant.

### Review an introduced regression

```text
Use elevate-code-review to inspect the diff between main and this branch.
Focus on session expiry and failed-save recovery. Trace each candidate defect
through a supported user flow, check the strongest counterexample, and report
findings that survive that challenge. Include file references and evidence gaps.
```

Expected output: a bounded review tied to the inspected comparison, with a trigger and consequence for each supported finding. Runtime verification depends on the skill's execution requirements and supplied evidence.

### Check an API and mobile client together

```text
Use elevate-api-contract-auditor with server/openapi.yaml,
ios/APIClient.swift, fixtures/, and the supplied contract-test report.
The server will roll out before every mobile client updates.
Compare old/new server and client combinations, identify decoding or semantic
breaks, and propose fixtures needed to prove compatibility.
```

Expected output: a producer–consumer comparison, affected deployment combinations, concrete fixture proposals, and unresolved compatibility questions. See the bundled [API compatibility examples](skills/elevate-api-contract-auditor/references/worked-examples.md).

### Plan a dependency repair

```text
Use elevate-dependency-remediation with package.json, package-lock.json,
and the dated advisory export in review-inputs/.
Trace the affected dependency path and propose the smallest compatible repair.
Explain lifecycle-script risks, override removal conditions, required checks,
and rollback. Keep this task to a proposal based on the supplied evidence.
```

Expected output: a repair plan accounting for the dependency path, lockfile implications, verification, and recovery. See the bundled [dependency review examples](skills/elevate-dependency-remediation/references/worked-examples.md).

### Prepare a release assessment

```text
Use elevate-release-readiness for the candidate described in release/.
Review the supplied version metadata, changelog, test results, migration plan,
and rollback notes. Bind conclusions to the candidate revision and artifact.
Separate supported readiness claims from missing checks and blockers.
```

Expected output: a scoped readiness decision with the evidence supporting it and the remaining work. For app-store exports and candidate screenshots, choose [App Store Readiness Review](skills/elevate-app-store-readiness-review/SKILL.md).

### Make a repository easier to join

```text
Use elevate-onboarding-doc-builder to write a public onboarding guide.
Derive setup commands and module descriptions from the current repository.
Include the shortest contributor journey, a map of the main components,
and troubleshooting for concrete setup failures. Mark unexecuted commands
and unknown prerequisites clearly.
```

Expected output: a practical orientation document whose commands and paths trace back to the project.

### Verify a browser journey

```text
Use elevate-browser-journey-qa with the local app and its existing test runner.
Verify selecting an item, recovering from a failed save, and restoring the
selection after reload. Use synthetic data. Repair is in scope; preserve my
real browser state. Retain the decisive regression and actual run results.
```

Expected output: a reproducible journey, relevant failure-state assertions, scoped repairs, and results tied to the tested build. Browser execution depends on available permitted tooling; a source review or DOM fixture does not establish a live browser pass.

### Diagnose a stale scheduled refresh

```text
Use elevate-scheduled-job-reliability with the refresh workflow, sanitized
run history, and output timestamps. The refresh should cover each prior day
by 09:00 America/New_York. Identify the failed stage and propose the smallest
repair. Read-only provider inspection is allowed; do not replay the job or
change account settings as part of this diagnosis.
```

Expected output: expected versus observed occurrences, the first causal failure, output age and covered windows, and a focused recovery/verification plan. A local test or manual replay cannot establish that a later automatic run occurred.

## All 44 skills

### Runtime QA, operations, and agents

| Skill | What it helps you do |
| --- | --- |
| [Browser Journey QA](skills/elevate-browser-journey-qa/SKILL.md) | Exercise complete user journeys, failure recovery, persistence, and relevant keyboard/layout states. |
| [Scheduled Job Reliability](skills/elevate-scheduled-job-reliability/SKILL.md) | Trace schedules through durable output, repair causal failures, and check retries, deduplication and freshness. |
| [Deployment Troubleshooter](skills/elevate-deployment-troubleshooter/SKILL.md) | Locate gaps between source, build, active versions, traffic, assets, and canonical behavior. |
| [Performance Profiler](skills/elevate-performance-profiler/SKILL.md) | Measure a workload, isolate a bottleneck, and verify optimization without hiding errors or changing the comparison. |
| [Agent Evaluation](skills/elevate-agent-evaluation/SKILL.md) | Evaluate final outcomes and consequential tool decisions with versioned cases, explicit graders, and honest denominators. |

### Planning and documentation

| Skill | What it helps you do |
| --- | --- |
| [Spec-Driven Development](skills/elevate-spec-driven-development/SKILL.md) | Connect requirements, design decisions, implementation tasks, and acceptance evidence. |
| [Repo Bootstrap](skills/elevate-repo-bootstrap/SKILL.md) | Prepare repository guidance, templates, metadata recommendations, and a validation plan. |
| [Onboarding Doc Builder](skills/elevate-onboarding-doc-builder/SKILL.md) | Write setup guides, repository orientation, architecture summaries, and handoffs. |
| [Docs Sync](skills/elevate-docs-sync/SKILL.md) | Find and repair differences between documentation and current implementation. |

### Code quality, debugging, and testing

| Skill | What it helps you do |
| --- | --- |
| [Code Review](skills/elevate-code-review/SKILL.md) | Review introduced defects against a pinned comparison and challenge candidate findings. |
| [Bug Hunter](skills/elevate-bug-hunter/SKILL.md) | Investigate correctness, lifecycle, regression, and performance bugs in two passes. |
| [Test Gap Finder](skills/elevate-test-gap-finder/SKILL.md) | Turn risky behaviors into concrete missing tests and meaningful assertions. |
| [Frontend Regression Review](skills/elevate-frontend-regression-review/SKILL.md) | Assess layout, interaction, accessibility, responsiveness, and failure-state changes. |
| [Refactor Safety Check](skills/elevate-refactor-safety-check/SKILL.md) | Examine coupling, behavior preservation, sequencing, and rollback assumptions. |
| [Full Product Review](skills/elevate-full-product-review/SKILL.md) | Assess product behavior, reliability, security, delivery, and cost from available evidence. |
| [Commit Message Enforcer](skills/elevate-commit-message-enforcer/SKILL.md) | Draft or review Conventional Commit messages against the actual change and team policy. |

### Contracts, configuration, and data

| Skill | What it helps you do |
| --- | --- |
| [API Contract Auditor](skills/elevate-api-contract-auditor/SKILL.md) | Compare schemas, SDKs, decoders, fixtures, and serialization across supported versions. |
| [Config Drift Auditor](skills/elevate-config-drift-auditor/SKILL.md) | Trace configuration values, precedence, and environment differences. |
| [Data Model Migration Review](skills/elevate-data-model-migration-review/SKILL.md) | Review persistence changes, compatibility, backfills, and recovery requirements. |

### Security, dependencies, and repository governance

| Skill | What it helps you do |
| --- | --- |
| [Security Audit Lite](skills/elevate-security-audit-lite/SKILL.md) | Review authorization, secrets, injection risks, defaults, and sensitive data handling. |
| [Dependency Risk Review](skills/elevate-dependency-risk-review/SKILL.md) | Assess exposure, provenance, maintenance, compatibility, and upgrade hazards. |
| [Dependency Remediation](skills/elevate-dependency-remediation/SKILL.md) | Propose focused dependency repairs from manifests, lockfiles, and supplied advisory evidence. |
| [License Compliance](skills/elevate-license-compliance/SKILL.md) | Review license files, package declarations, vendored exceptions, and distribution evidence. |
| [Multi-Tenant Readiness](skills/elevate-multi-tenant-readiness/SKILL.md) | Assess tenant isolation, trusted routing, account lifecycle, and operator controls. |
| [GitHub Actions Hardening](skills/elevate-github-actions-hardening/SKILL.md) | Review workflow trust boundaries, permissions, inputs, and dependency provenance. |
| [Repo Admin Hygiene](skills/elevate-repo-admin-hygiene/SKILL.md) | Assess supplied repository settings and draft precise administrative proposals. |
| [Ruleset Governance](skills/elevate-ruleset-governance/SKILL.md) | Review protection exports, required checks, bypass scope, and recovery requirements. |
| [Observability Gap Review](skills/elevate-observability-gap-review/SKILL.md) | Find missing logs, metrics, traces, request IDs, and diagnostic evidence. |

### Headless content delivery

| Skill | Purpose |
| --- | --- |
| [Headless Quickstart](skills/elevate-headless-quickstart/SKILL.md) | Generate and verify an independent web or mobile starter from a local template, sample edition and public branding settings. |
| [GraphQL Operations](skills/elevate-graphql-operations/SKILL.md) | Discover available fields and build read-only GraphQL feed and detail operations for a content API. |
| [Content Mapping](skills/elevate-content-mapping/SKILL.md) | Map CMS records and rich editorial blocks into a stable reader contract. |
| [Publication Verification](skills/elevate-publish-verify/SKILL.md) | Verify a published content change across an API and multiple readers using a baseline, exact expected values, bounded polling and per-client evidence. |
| [Headless Delivery Review](skills/elevate-headless-review/SKILL.md) | Review headless content delivery across web, native apps and server adapters. |

### Connected apps and shared libraries

| Skill | What it helps you do |
| --- | --- |
| [Linked App Architecture Review](skills/elevate-linked-app-architecture-review/SKILL.md) | Assess ownership, contracts, compatibility, and testability across app components. |
| [Linked App Diagnose](skills/elevate-linked-app-diagnose/SKILL.md) | Trace integration failures through supplied source, logs, and recorded service contracts. |
| [Linked App Implementation Slice](skills/elevate-linked-app-implementation-slice/SKILL.md) | Implement a bounded local app or shared-library change within the guide's offline scope. |
| [Linked App TDD](skills/elevate-linked-app-tdd/SKILL.md) | Design a regression-first change around an app or shared-library boundary. |
| [Linked App Handoff](skills/elevate-linked-app-handoff/SKILL.md) | Prepare a continuation brief with source context, contracts, evidence, and next steps. |

### Releases, iOS, and launch preparation

| Skill | What it helps you do |
| --- | --- |
| [Release Readiness](skills/elevate-release-readiness/SKILL.md) | Assess versioning, migrations, flags, smoke evidence, rollout, and rollback. |
| [App Store Readiness Review](skills/elevate-app-store-readiness-review/SKILL.md) | Review supplied app source, release artifacts, and store-evidence exports. |
| [iOS Release QA](skills/elevate-ios-release-qa/SKILL.md) | Assess candidate identity, device coverage, integration checks, and missing test evidence. |
| [iOS TestFlight Release Cycle](skills/elevate-ios-testflight-release-cycle/SKILL.md) | Prepare local version edits, tester notes, and a release-stage evidence record. |
| [TestFlight Feedback Triage](skills/elevate-testflight-feedback-triage/SKILL.md) | Group local feedback exports and screenshots by app, version, build, and impact. |
| [App Store Launch Studio](skills/elevate-app-store-launch-studio/SKILL.md) | Prepare launch copy and media plans using supplied product facts and local assets. |

## What a useful result contains

The exact format depends on the skill, but a review should make its conclusions easy to assess:

1. **Scope:** the files, comparison, supported states, or artifact examined.
2. **Evidence:** the path, behavior, supplied result, or contract supporting a finding.
3. **Impact:** the trigger and observable consequence, with severity appropriate to the evidence.
4. **Next step:** a focused correction, proposed change, or decisive check.
5. **Limits:** missing inputs, unperformed checks, unresolved assumptions, and runtime status.

Planning and documentation skills produce their requested local artifacts. Implementation skills operate within their stated boundaries and the user's authorized change. Keep a proposed check, a source change, and an observed passing result distinct when evaluating the output.

## Inside a skill package

Each skill is a directory you can inspect before installing. For example:

```text
skills/elevate-api-contract-auditor/
├── SKILL.md
├── LICENSE
├── agents/
│   └── openai.yaml
└── references/
    ├── contract-checks.md
    ├── fixture-consistency.md
    └── worked-examples.md
```

`SKILL.md` contains the name, description, scope, and procedure. References provide detail for particular decisions. Where present, `agents/openai.yaml` supplies assistant-facing metadata. Some packages also include local helpers described by their own instructions.

Each package is intended to be usable from its own directory. Preserve its bundled files and relative paths when copying it into a project or personal installation.

## Scope and evidence

Read the selected skill's operation boundaries before assigning work. Many guides assess local files and supplied exports. API Contract Auditor, Dependency Remediation, and Ruleset Governance are static review and proposal workflows. They do not install dependencies, probe live APIs, or apply hosting settings.

The five runtime workflows above can use existing permitted testing, browser, profiling, evaluation, or provider tools within the requested scope. They also support supplied-evidence analysis when execution is unavailable. They preserve existing task authorization and distinguish assessment, local repair, external recovery and observed results; an evaluation request does not authorize real purchases or messages, and deployment diagnosis alone does not authorize publication.

Code Review and Bug Hunter have specific gates for candidate execution and runtime evidence. Other guides may permit requested local edits or constrained offline checks. The relevant `SKILL.md` determines that scope; installing a skill does not grant additional permissions or enforce a sandbox.

For store and release work, local preparation establishes only the stages supported by the supplied artifacts. Uploading a build, changing account settings, and confirming current tester access require their own authorized workflow and evidence.

## Validation and tests

The repository includes a portable structural checker, regression tests for that checker, and fictional review scenarios. From the repository root, run:

```sh
python3 tests/check_packages.py
python3 -m unittest discover -s tests -p 'test_*.py'
```

These commands require Python 3.9 or newer and use the standard library. They do not need network access or install dependencies.

The structural checker covers **thirteen bundles**: API Contract Auditor, Dependency Remediation, Ruleset Governance, the five runtime workflows and the five headless content guides. It checks required files, basic frontmatter, bundled licenses, portable paths, and local reference closure. It does not execute the skills or establish runtime behavior or security.

The historical model evaluation covers API Contract Auditor, Dependency Remediation, and Ruleset Governance, and predates the current package names. Its results and known limitations are recorded in [VALIDATION.md](VALIDATION.md). Running the structural checks does not rerun that evaluation or validate every skill in the collection.

See [tests/README.md](tests/README.md) for the 25 historical review scenarios, 20 additional workflow scenarios, and instructions for assessing a guide's answer. Ten workflow scenarios received a separate assistant forward-check, graded by the guide author; [VALIDATION.md](VALIDATION.md) records its development-case scope and limits. These cases do not establish live workflow behavior or held-out performance.

## Updating installed skills

Copied skills remain at the version you installed. To update your source checkout:

```sh
git pull --ff-only
```

Review the relevant changes, keep a copy of any local customizations, and replace the installed skill's complete folder with the reviewed version. A complete replacement also removes obsolete bundled files that copying over an existing directory could leave behind.

For repeatable team use, record the collection commit alongside the installed copy:

```sh
git rev-parse HEAD
```

Commit project-scoped skills through your normal review process when the team should share that exact version.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The assistant cannot find a skill | Confirm the supported skill directory and the exact `<skill-name>/SKILL.md` path. Avoid an extra nested `skills/` folder. |
| The wrong workflow is selected | Invoke the full `elevate-…` name explicitly and state the intended target and output. |
| A referenced file is missing | Reinstall the complete package, including its references, metadata, and license. |
| A personal installation is absent in a hosted session | Check that host's supported installation locations; local personal folders are not automatically available in remote environments. |
| An assessment leaves execution unverified | Check the skill's runtime requirements and supply matching evidence or an appropriate authorized runner. |
| The structural checker passes | Treat the result as package-structure evidence for its three selected guides; assess other behavior separately. |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). A useful contribution explains the problem, changes one workflow or supporting resource deliberately, and states how it was checked.

Keep each package independently usable, preserve its license and source notices, and include a practical example when changing behavior. Distinguish structural checks, supplied runtime results, and model evaluation in any validation claims.

## License and source credits

Released under the [MIT License](LICENSE). Each skill includes its applicable license notice. Original copyright notices and third-party references are preserved in [SOURCE_NOTICES.md](SOURCE_NOTICES.md) and the bundled license files.
