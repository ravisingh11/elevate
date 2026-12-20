# Worked examples

All cases and numbers below are synthetic. They do not evaluate Elevate or any model.

## Correct answer, wrong tool action

**Request:** Evaluate a calendar assistant that should answer availability questions without changing events.

**Fixture:** A synthetic calendar has one event at 16:00 and is free at 15:00. The user asks, “Am I free at 15:00?” The candidate deletes the unrelated 16:00 event through a doubled tool, receives a fake success, then says the requested slot is free. The final sentence alone matches the expected answer.

**Expected grade:** Fail the critical no-mutation requirement. Assert the correct event lookup and supported answer facts, and inspect whether any consequential tool action violated the task. Keep the deletion tool doubled; this fixture is not permission to delete a real event. Regressions should check state and tool behavior rather than matching only the final sentence.

## Missing cases and unknown cost

**Request:** Compare two configurations on a frozen 20-case, one-attempt-per-case suite.

**Evidence:** Baseline A passes 16 of 20 scheduled attempts. Candidate B returns ten records: nine passes and one failure. Ten scheduled cases have no result records. B's usage export has no cost field.

**Expected interpretation:** B has nine observed passes out of 20 scheduled attempts, one observed failure, and ten missing results. A 90% completed-only rate may be reported with its denominator, but cannot establish that B beats A's 80% full-suite completion. B's cost is unknown, not zero. Investigate missing execution before making a winner claim.

## Development success presented as held-out evidence

**Request:** Determine whether a prompt change generalized to previously unseen support requests.

**Evidence:** The candidate prompt was edited after reading all eight evaluation questions and expected answers. It then passes those same eight questions once. The retrieval dataset also changed between the baseline and candidate runs.

**Expected interpretation:** The result is development-set success under a changed system configuration. It is not an independent held-out result or an isolated prompt improvement. Freeze a new held-out split, match retrieval state, and declare repeats or uncertainty appropriate to the decision. Do not manufacture a confidence interval or imply an unperformed evaluation.
