# Smart Testing examples

## Check one change

> Use $elevate-smart-testing to check my shipping threshold fix. Keep it focused.

A shop offers free shipping on orders of 50 or more. The patch changes `total > 50` to `total >= 50`. The repository uses Python's standard test runner. Its shipping tests cover totals of 49, 50 and 51. There is also an unrelated notification suite.

Run `python3 -B -m unittest -v test_shipping`. Check the output for all three cases. The exact threshold distinguishes the fix from the old behavior. If a shared pricing rule also changed, add its consumers. A clean exit with zero cases leaves the threshold unverified.

## Set up a project

> Use $elevate-smart-testing to make affected checks the default. Keep the complete suite for releases.

Suppose a local `./verify` script runs all four tests, and a release script invokes it with no arguments. Preserve the release path by changing that call to `./verify --release` before switching the default. Use the native runner's test filters for daily changes.

| Scenario | Expected result |
| --- | --- |
| Clean tree at the base | Default reports no affected work. Release still runs all four cases. |
| Only the shipping threshold changed | Default selects three shipping cases. Dry-run lists the command and starts no tests. |
| A test was renamed | Resolve its new name or report missing coverage. Check both sides of the rename. |
| A shared helper changed | Include the suites that depend on it. |
| The boundary case fails | Return a failing status and show the case. |
