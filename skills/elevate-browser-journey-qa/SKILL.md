---
name: elevate-browser-journey-qa
description: "Exercise complete browser user journeys and turn observed failures into reproducible regression tests. Use for end-to-end QA, retry and persistence bugs, keyboard flows, or verification of a UI fix."
---

# Browser Journey QA

Test whether a person can finish a task across screens, requests, and saved state. Prefer an observable outcome such as a saved selection surviving reload over an assertion about an implementation detail. For a source-only UI assessment, explain that browser verification remains outstanding.

## Establish the journey

Identify the selected app, route, build or revision, intended outcome, test identity, and allowed environment. Read the relevant existing tests and runner configuration. Use the project's installed runner or an available browser tool, following that tool's own rules. Inspect commands before execution; installing a runner, using another environment, or contacting another service is separate work when outside the request. If browser execution is unavailable, produce the test plan and assess supplied evidence without inventing a run.

Define a short state sequence with a decisive final assertion. For example: select a skill, open the selection, replace an obsolete source deliberately, reload, and check that the replacement persists. Record which state changes are expected and which must never occur.

## Exercise the important transitions

- Begin with an isolated test account or browser context when available. Preserve the user's real selections, cookies, and stored data; do not clear their browser to create a fixture.
- Establish the normal journey, then select failures relevant to its state: delayed or failed requests, one deliberate retry, cancellation, reload, back navigation, expired authentication, or older saved data. Use a test runner's network controls only in an environment where interception is supported and permitted.
- Wait for a meaningful visible or accessible state with a bounded deadline. Prefer accessible roles and names or stable test IDs. Arbitrary sleeps and global network silence do not prove readiness, particularly for apps that poll.
- Assert effects as well as presentation. A successful retry should produce one saved result; a cancelled or superseded request must not overwrite newer state. A loading message must eventually resolve to a result or a usable error.
- Check the keyboard path and the narrow or wide layout relevant to the change. Record actual browser, viewport, and input coverage; desktop emulation does not establish physical device or screen-reader coverage.

Keep third-party identity, purchases, messages, and other external side effects outside a synthetic journey unless the user has authorized that exact action. A blocked sign-in is a coverage gap, not permission to bypass authentication. Use test doubles for external services when appropriate and label that boundary.

## Fix and retain the regression

When repair is requested, reproduce the failure, change the owning code, and run the smallest meaningful regression and the original journey again. Put a durable test in the project's existing test suite when supported. Preserve the failing assertion; do not make the test pass by deleting the recovery case or weakening the outcome.

Use [the evidence format](references/evidence.md) for a runnable case and its result. Read [worked examples](references/worked-examples.md) for stale selection, failed save, and unavailable browser cases.

## Deliver

Return the journey outcome, any changed files, reproduction steps, decisive assertions, relevant screenshots or traces, and remaining gaps. Report each case as passed, failed, blocked, or not run, bound to its build and environment. A screenshot, a passing mock, or an HTTP success alone does not prove the whole journey worked. Keep secrets and personal browser state out of artifacts.
