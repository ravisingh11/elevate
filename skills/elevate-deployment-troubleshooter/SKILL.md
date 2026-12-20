---
name: elevate-deployment-troubleshooter
description: "Trace a missing, failed, stale, or partial deployment from source through build and active traffic to live behavior. Use when a merged fix is absent, a release serves the wrong version, or a deployment needs causal diagnosis and bounded recovery."
---

# Deployment Troubleshooter

Find the first broken link between intended source and the behavior users receive. A merged commit, a green build, an uploaded artifact, and a serving production version are different observations.

## Identify the intended release

Establish the repository, source revision, environment, app or service, canonical route, expected change, and owning publication pipeline. Read the project's release instructions before running a deployment helper. Inspect relevant commands as source: a command named `deploy` may also refresh data, change services, or export another project.

Use supplied receipts or authorized provider reads. With local-only evidence, diagnose the supported parts and leave current provider state unverified. Preserve private configuration; inspect binding names and reviewed metadata rather than dumping secrets or complete environments.

## Trace the release chain

Use [the release evidence matrix](references/release-evidence.md) to record:

1. **Source:** The intended revision and tree, actual merged revision, repository and branch. A branch head or commit message alone is not the deployed source.
2. **Trigger:** Whether the connected pipeline created a build for that source and environment. Check branch/path filters, integration state, and admission failures before changing build code.
3. **Build:** The exact build ID, checked-out revision, commands, first consequential error, output artifact and any upload or promotion result. Keep preview and production results separate.
4. **Serving state:** The active deployment and immutable versions, traffic percentages, routes and source evidence for every version receiving traffic. A newer uploaded version may receive none.
5. **Live result:** The canonical response, relevant content or behavior, imported assets, redirects and cache state. Test the actual route; a preview URL does not establish canonical routing.

If production serves a descendant of the tested source, check ancestry and the relevant diff. Do not replace actual source evidence with the expected SHA. Match generated assets to the artifact that was published; a separate local rebuild need not produce identical bytes.

## Recover through the owning pipeline

When correction is requested, repair the causal component and run relevant checks. Before any authorized retry or promotion, re-read active and queued builds and confirm the exact target. Reuse the normal publisher; do not compete with a pending automatic build by uploading separately. An absent trigger may justify one bounded start through the existing pipeline when that operational action is authorized; record the reason and target.

Do not bypass failed checks, switch hosting, remove protection, change credentials, purge broad caches, or overwrite active traffic as an assumed debugging step. Rollback needs an identified known-good artifact and an assessment of data/schema compatibility. Source rollback alone cannot reverse a destructive migration. Stop recovery when the target changes, the operating limit is reached, or an unrelated system would need mutation.

## Verify and deliver

After recovery, re-read the provider outcome and serving versions, then verify the requested canonical behavior. For UI changes, use an available permitted browser flow; if only HTTP or asset checks ran, state that limit. Preserve cache and public/private separation while checking stale responses.

Return the failed link, evidence, correction, build/deployment/version IDs, actual source, traffic, canonical checks, remaining gaps, and known rollback target where relevant. Read [worked examples](references/worked-examples.md) for a missing trigger, partial traffic and stale assets. Deployment diagnosis does not itself authorize a production change.
