# Reliability checks

## Identify the logical operation

Choose a stable run key from the job and input window, not a unique delivery attempt ID. Two deliveries for the same window should converge on one logical effect where the product requires that behavior. Retries, checkpoints, and deduplication must survive process restarts. Name the actual transaction or downstream idempotency boundary; a process-local flag is insufficient.

Check the crash window between a side effect and its acknowledgement or checkpoint. If an external effect cannot participate in the same transaction, describe the downstream idempotency key, reconciliation, or bounded manual recovery. Do not promise exactly-once execution from a scheduler's concurrency setting alone.

## Bound retries and overlapping work

- Distinguish transient failures from invalid inputs, denied permissions, and account blocks. Retry only when another attempt can help.
- Use bounded attempts or elapsed time, suitable backoff, and jitter where many workers might retry together. Preserve rate limits and upstream retry guidance.
- Check whether cancelling a run loses work. A schedule's newest occurrence may not safely replace unfinished older windows.
- A lease needs an owner, expiry, renewal rule, and protection against an expired worker committing after a successor takes over. An expiry alone does not stop the old worker.
- Resume from a durable checkpoint. A poison item should have an explicit terminal or quarantine path when skipping it is allowed, with a visible incomplete result.

## Decide what to test

| Failure | Decisive observation |
| --- | --- |
| Same window delivered twice | One logical effect or the documented duplicate-tolerant result |
| Crash after durable effect, before acknowledgement | Restart reconciles or deduplicates without losing the effect |
| Temporary upstream outage | Bounded retry, visible failure, then recovery at the correct checkpoint |
| Worker outlives its lease | Old worker cannot overwrite the successor's committed progress |
| Successful run with old input | Freshness check rejects or reports the stale data window |
| Schedule delayed or skipped | Late/missing window is detected and follows the agreed catch-up policy |

A freshness signal should report the last successful logical window and the data's observed or effective timestamp, not merely the process start time. Record the alert threshold, owner, and expected response; test the stale condition with synthetic time rather than changing a production clock.

## Provider semantics

Read the actual provider configuration and current documentation before changing syntax or timezone handling. [GitHub scheduled workflow documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) describes its branch and scheduling behavior. [Cloudflare Cron Triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/) describes a different scheduler. Neither is a universal contract for every queue or cron service.
