# Worked examples

These are fictional cases. Their outcomes illustrate the workflow and are not production or model evaluation results.

## Run blocked before a worker starts

**Request:** Find why a daily metrics job stopped updating. Read-only provider inspection is allowed; changing billing is not requested.

**Evidence:** The active default-branch schedule matches the expected date. A run exists for each missing day, but every run has zero started steps and no assigned worker. Provider annotations say the account's spending limit prevents runner admission. The last published observation is four days old.

**Conclusion:** Admission is blocked; there is no execution evidence supporting a job-code defect. Report the affected output window and age, the account-level reason without private account details, and the owner action needed. Leave workflow code unchanged. A manual dispatch through the same blocked runner would not prove recovery.

**Verification after the owner resolves the block:** Observe an authorized run reaching execution, validating and publishing a new observation, then compare its durable observation timestamp and covered window with the freshness budget. A later scheduled run provides distinct evidence of automatic recovery.

## Crash after an effect, before a checkpoint

**Request:** Repair duplicate weekly statements in a test environment. Two attempts use the same week but different delivery IDs.

**Evidence:** Attempt A writes statement `week-17/account-sample`, then crashes before recording success. Attempt B uses its delivery ID as a new statement key and writes the same statement again.

**Repair direction:** Key the logical statement by its business identity and window, preserve the uniqueness or downstream idempotency boundary, and reconcile the committed write after restart. A global process mutex cannot protect separate workers or a crash.

**Decisive regression:** Interrupt between the write and acknowledgement, retry the same logical week, and observe one durable statement with correct content. Do not run this experiment against real billing or send customer statements.

## UTC schedule mistaken for local wall-clock time

**Request:** Explain why a refresh intended for 09:00 in `America/New_York` shifts seasonally. The supplied provider configuration explicitly interprets its fixed 14:00 schedule in UTC.

**Conclusion:** 14:00 UTC corresponds to 09:00 in New York's standard time and 10:00 in its daylight time. The configuration does not implement the stated year-round wall-clock requirement. Verify the actual provider's supported timezone or calendar mechanism before proposing a correction, and define what should happen around ambiguous or skipped local times.

**Checks:** Evaluate representative winter and summer occurrences using the intended IANA timezone; preserve one logical input window per intended occurrence. A successful manual run does not check the schedule interpretation.
