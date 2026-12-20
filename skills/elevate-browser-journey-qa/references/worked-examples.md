# Worked examples

These are fictional inputs and expected reasoning, not executed test results.

## Obsolete saved selection

**Request:** Verify a fix for a selection dialog that offers a current source for an old saved item. The local app and existing browser runner are available. Use a synthetic saved selection; repair is in scope.

**Fixture:** The dialog begins with old item A. Its check returns replacement B. Before the replacement confirmation finishes, the test changes the selection to C. The old confirmation then resolves with B.

**Decisive result:** C remains selected and survives reload; B is not silently saved. The pending state ends. In a separate ordinary case, choosing the displayed replacement B deliberately persists B after reload.

**Good output:** A reproducible failure on the original build, a regression asserting the final selected identity and persisted state, the owning-code fix, and the same journey passing on the changed build. Bound each observation to its build. If only a DOM fixture ran, say so and leave the real browser journey unverified.

## Failed save followed by retry

**Request:** Exercise saving a profile in the test environment, including one failed request and keyboard recovery.

**Fixture:** A synthetic profile starts with nickname `Sample`. The user changes it to `New sample`; the first save returns a simulated 503. On one deliberate retry, the endpoint accepts the operation. The test backend exposes the resulting logical records.

**Decisive result:** The edited value remains after the first failure, the error is announced through the application's supported accessible state, focus remains usable, and retry produces one logical saved result. Reload shows `New sample`.

**Good output:** Separate records for failure/recovery and reload, the actual keyboard and viewport coverage, and whether the backend was real or doubled. Repeatedly clicking save until a response succeeds would conceal a duplicate-write defect.

## Browser unavailable and a misleading screenshot

**Request:** Confirm that checkout works. Only source and a screenshot of an order confirmation are supplied; there is no permitted browser runner or test account.

**Good output:** Inspect the supplied source and screenshot as limited evidence, propose a synthetic checkout journey with payment-service doubles, and mark checkout not run. The screenshot lacks build and transaction provenance, so it cannot establish a completed purchase or a current passing journey. Do not install a driver, use a real payment method, or reset the user's browser as an assumed prerequisite.
