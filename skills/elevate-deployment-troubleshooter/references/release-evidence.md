# Release evidence matrix

| Link | Minimum evidence | Common false conclusion |
| --- | --- | --- |
| Intended source | Repository, immutable revision, relevant tree/diff, target environment | The latest branch head must be live |
| Trigger | Build ID or a bounded history query, matching source, branch and environment | No build in a truncated list means no build exists |
| Build | Actual source, outcome, artifact or version ID, first causal failure | Successful compilation means upload and promotion succeeded |
| Serving | Active deployment, immutable versions, traffic and route bindings | The most recently uploaded version receives all traffic |
| Canonical behavior | Observed route/content/assets or browser assertions, time and environment | A successful preview proves the canonical hostname works |

Distinguish missing evidence from an observed mismatch. A redacted source annotation is useful only if it binds the immutable serving version to the actual repository and revision. If a provider cannot expose that link, retain artifact evidence and report the source as unresolved.

## Stale content

Check response and cache headers, requested URL, redirects, HTML asset references, service workers where applicable, and whether mixed versions receive traffic. Requesting fresh HTML while retaining an old content-versioned module is different from a fresh artifact rendering old data. Inspect these boundaries before proposing a cache purge.

Use bounded requests that preserve the application's caching contract. Do not add cache-bypass routes or weaken authenticated response caching to make a probe succeed. Redact cookies, authorization headers and private response bodies from receipts.

## Recovery record

Record the causal correction, intended source/environment, existing publisher, active or pending build disposition, one bounded recovery action, abort condition, expected observable result, and previous known-good version when available. Reconcile a timed-out mutation by reading provider state before retrying; a lost response can hide a successful start or promotion.

If the deployed application uses database changes or irreversible external effects, state what a code rollback will and will not repair. Keep traffic changes, data restoration and credential rotation as distinct operations with their own scope.

## Provider reference

[Cloudflare Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/) documents one source-connected publisher. Use the actual provider's current build, version and traffic model for the project rather than assuming every platform follows this example.
