---
name: elevate-scheduled-job-reliability
description: "Diagnose missed, late, duplicated, or stale scheduled jobs and verify their recovery. Use for cron tasks, recurring data refreshes, background queues, retries, and freshness alerts."
---

# Scheduled Job Reliability

Follow one logical job from its intended schedule to a durable, fresh result. Separate a scheduler that never dispatched, a runner that never started, failing job code, and a successful job whose result was never published.

## Define success and scope

Identify the job, owner, repository or service, schedule, timezone, expected input window, output, and maximum acceptable age. Inspect the existing scheduler, runner, concurrency, and retry configuration. Use supplied exports or authorized provider reads; disclose unavailable history and its observation period. Do not infer a current failure solely from an old log.

Record scheduled-for, queued, started, finished, and output-checked times as distinct timestamps with offsets. Preserve the provider's timezone semantics. A fixed UTC schedule is not a year-round local wall-clock schedule. Check DST transitions, overdue windows, and catch-up behavior when they affect the task; do not rewrite schedules based on the execution host's timezone.

## Locate the failed stage

Build a short timeline for the affected run or missing occurrence:

1. **Dispatch:** Did the active schedule apply to this branch, job, and time? Was it disabled, filtered, or missed?
2. **Admission:** Was a run queued and a worker assigned? Read provider annotations for permissions, quota, billing, runner capacity, or policy blocks. A zero-step run is not evidence that application code failed.
3. **Execution:** Find the first consequential failure, including upstream timeouts, partial writes, exhausted retries, and process termination. Preserve the underlying cause instead of reporting only the final exit code.
4. **Commit and publication:** Did a durable checkpoint or output update happen? Did validation, merging, publication, cache propagation, or a downstream consumer fail afterward?
5. **Freshness:** Does the actual output cover the expected data window within its age budget? A green run that republishes old input is still stale.

Read [reliability checks](references/reliability-checks.md) for retries, leases, and a test matrix. Use only checks relevant to the job's delivery semantics.

## Repair and verify

When repair is requested, change the smallest causal component. Preserve intentional disabled schedules, branch restrictions, credentials, and operating limits. A provider account block may require its owner's action rather than a workflow rewrite. Do not change billing or enable unrelated jobs.

Before replaying work, identify its logical run key, side effects, idempotency or deduplication mechanism, active runs, and resume point. A manual replay, backfill, queue drain, or scheduler change must be within the user's authorization. Reuse an existing authorized recovery path. Stop when a duplicate side effect is possible, the repair no longer matches the request, or a configured retry/time budget is exhausted; report the remaining decision.

Use a synthetic or isolated run to check the relevant failures when possible: duplicate delivery, worker crash after a write, upstream outage, stale lock, or a late result. Then verify the requested live run and durable output only where that operational action is authorized. Configuration review and local tests do not establish that tomorrow's automatic run will occur.

## Deliver

Report expected versus observed timing and output age, the failed stage, evidence, causal repair, relevant test results, and recovery limits. Distinguish code fixed, local replay passed, provider accepted, output fresh, and a later scheduled run observed. Read [worked examples](references/worked-examples.md) for pre-runner failure, crash recovery, and timezone drift.
