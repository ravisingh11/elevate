# Elevate Skills

Focused skills from [Elevate](https://binomial.network) for software review, quality, documentation and release preparation.

## Skills

| Skill | Purpose |
| --- | --- |
| [elevate-api-contract-auditor](skills/elevate-api-contract-auditor/SKILL.md) | Review API contracts and producer–consumer compatibility. |
| [elevate-app-store-launch-studio](skills/elevate-app-store-launch-studio/SKILL.md) | Prepare launch copy, media plans and store materials from local assets. |
| [elevate-app-store-readiness-review](skills/elevate-app-store-readiness-review/SKILL.md) | Review app source, release artifacts and store evidence. |
| [elevate-bug-hunter](skills/elevate-bug-hunter/SKILL.md) | Find bugs, challenge findings and propose focused fixes. |
| [elevate-code-review](skills/elevate-code-review/SKILL.md) | Review changes for defects, regressions and compatibility issues. |
| [elevate-commit-message-enforcer](skills/elevate-commit-message-enforcer/SKILL.md) | Check commit messages against conventions and their changes. |
| [elevate-config-drift-auditor](skills/elevate-config-drift-auditor/SKILL.md) | Compare configuration values, precedence and environment differences. |
| [elevate-data-model-migration-review](skills/elevate-data-model-migration-review/SKILL.md) | Review schema changes, migrations, backfills and rollback plans. |
| [elevate-dependency-remediation](skills/elevate-dependency-remediation/SKILL.md) | Plan focused dependency updates and verification. |
| [elevate-dependency-risk-review](skills/elevate-dependency-risk-review/SKILL.md) | Assess dependency changes, compatibility and maintenance risks. |
| [elevate-docs-sync](skills/elevate-docs-sync/SKILL.md) | Bring documentation into line with implementation. |
| [elevate-frontend-regression-review](skills/elevate-frontend-regression-review/SKILL.md) | Review UI changes for layout, interaction and accessibility regressions. |
| [elevate-full-product-review](skills/elevate-full-product-review/SKILL.md) | Review a product across behavior, architecture and delivery. |
| [elevate-github-actions-hardening](skills/elevate-github-actions-hardening/SKILL.md) | Review workflow permissions, inputs and execution boundaries. |
| [elevate-ios-release-qa](skills/elevate-ios-release-qa/SKILL.md) | Review iOS release test coverage and candidate evidence. |
| [elevate-ios-testflight-release-cycle](skills/elevate-ios-testflight-release-cycle/SKILL.md) | Organize candidate, testing and distribution evidence from local exports. |
| [elevate-license-compliance](skills/elevate-license-compliance/SKILL.md) | Review supplied dependency licenses and distribution requirements. |
| [elevate-linked-app-architecture-review](skills/elevate-linked-app-architecture-review/SKILL.md) | Review contracts and boundaries between connected app components. |
| [elevate-linked-app-diagnose](skills/elevate-linked-app-diagnose/SKILL.md) | Trace integration failures through local source and logs. |
| [elevate-linked-app-handoff](skills/elevate-linked-app-handoff/SKILL.md) | Prepare an implementation handoff with contracts and acceptance criteria. |
| [elevate-linked-app-implementation-slice](skills/elevate-linked-app-implementation-slice/SKILL.md) | Define focused changes across connected app components. |
| [elevate-linked-app-tdd](skills/elevate-linked-app-tdd/SKILL.md) | Design regression-first changes for connected app behavior. |
| [elevate-multi-tenant-readiness](skills/elevate-multi-tenant-readiness/SKILL.md) | Review tenant isolation and cross-account access boundaries. |
| [elevate-observability-gap-review](skills/elevate-observability-gap-review/SKILL.md) | Identify gaps in logs, metrics, traces and failure diagnosis. |
| [elevate-onboarding-doc-builder](skills/elevate-onboarding-doc-builder/SKILL.md) | Create practical project onboarding documentation. |
| [elevate-refactor-safety-check](skills/elevate-refactor-safety-check/SKILL.md) | Review refactoring scope, behavior preservation and verification. |
| [elevate-release-readiness](skills/elevate-release-readiness/SKILL.md) | Assess release evidence, dependencies and rollback plans. |
| [elevate-repo-admin-hygiene](skills/elevate-repo-admin-hygiene/SKILL.md) | Review repository administration from supplied settings exports. |
| [elevate-repo-bootstrap](skills/elevate-repo-bootstrap/SKILL.md) | Plan a consistent project structure and local development setup. |
| [elevate-ruleset-governance](skills/elevate-ruleset-governance/SKILL.md) | Review repository rules and change-control configuration. |
| [elevate-security-audit-lite](skills/elevate-security-audit-lite/SKILL.md) | Perform a focused source review for security issues. |
| [elevate-spec-driven-development](skills/elevate-spec-driven-development/SKILL.md) | Turn requirements into specifications, plans and acceptance tests. |
| [elevate-test-gap-finder](skills/elevate-test-gap-finder/SKILL.md) | Identify missing tests and propose decisive regression cases. |
| [elevate-testflight-feedback-triage](skills/elevate-testflight-feedback-triage/SKILL.md) | Group and prioritize feedback from local tester exports. |

## Focused review guides

The following skills provide standalone references and worked examples for reviewing supplied evidence:

| Skill | Use it when | Expected output |
| --- | --- | --- |
| [API Contract Auditor](skills/elevate-api-contract-auditor/SKILL.md) | An API or client change may affect compatibility across deployment versions | Producer–consumer comparison, affected rollout combinations, proposed fixture checks and explicit evidence gaps |
| [Dependency Remediation](skills/elevate-dependency-remediation/SKILL.md) | A dependency needs a scoped upgrade or vulnerability repair | Dependency-path assessment, lifecycle and override risks, proposed verification and rollback plan |
| [Ruleset Governance](skills/elevate-ruleset-governance/SKILL.md) | Branch or tag protections need review | Effective-policy assessment, before/after proposal, bypass considerations and verification requirements |

Worked examples: [API compatibility](skills/elevate-api-contract-auditor/references/worked-examples.md) · [Dependency review](skills/elevate-dependency-remediation/references/worked-examples.md) · [Repository protections](skills/elevate-ruleset-governance/references/worked-examples.md). These use fictional evidence and distinguish supported findings from missing information.

These guides preserve their review-only scope. They analyze supplied local evidence and propose changes; they do not install dependencies, execute candidate code, probe live APIs or apply GitHub settings. A proposal is not proof that a repair or protection is effective.

See [validation](VALIDATION.md) for the review summary and known limitations, and [tests](tests/README.md) for package checks and review scenarios. The recorded model evaluation covers these named skills, not every package in this repository.

## Migration from Binomial

The former `binomial-` skill names are now `elevate-`. Install the renamed folders and update any saved commands or references. The former [Binomial repository](https://github.com/ravisingh11/binomial) remains available for existing links.

## Installation

Download this repository or clone it:

```sh
git clone https://github.com/ravisingh11/elevate.git
```

Copy the complete folder for each skill you want into your assistant's skill directory. Keep its bundled references, scripts and license together. Select the skill by name and provide the local files or task context it needs.

## License

Copyright (c) 2026 Binomial. Released under the [MIT License](https://github.com/ravisingh11/binomial/blob/main/LICENSE). [Source credits](https://github.com/ravisingh11/binomial/blob/main/SOURCE_NOTICES.md).
