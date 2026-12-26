# GraphQL Operations

## Request

Add a byline to feed cards and detail.

## Expected handling

Check whether the author is a nullable object or a list. Reuse the selection and verify the anonymous case.

## Counterexample

A successful HTTP response contains errors and a null story. Report partial execution and do not mark the detail query as verified.
