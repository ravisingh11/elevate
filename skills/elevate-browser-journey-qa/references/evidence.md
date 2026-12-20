# Journey evidence

Use the existing project's reporting convention. The minimum useful record is:

| Field | Record |
| --- | --- |
| Target | App, route, revision or build, and local/test/live environment |
| Context | Browser/version, viewport, input mode, locale when material, and a synthetic identity label |
| Preconditions | Seeded state, permission level, feature flags, and external service doubles |
| Steps | User actions and the expected state after each consequential transition |
| Failure control | The exact request delayed or rejected, timing, and when the control is released |
| Assertions | Final user-visible result and the important forbidden side effect |
| Result | Passed, failed, blocked, or not run, with observed outcome |
| Evidence | Test name, command or browser action, and redacted screenshot/trace locations |
| Cleanup | Test-owned data removed or retained deliberately; user state preserved |

For example, a selection-replacement test needs to observe the intended replacement and persisted state after reload. A button becoming enabled is an intermediate assertion. A fake storage write proves only the tested storage boundary unless the real persistence journey was also exercised.

## Useful failure pairs

- **Failed save → retry:** input remains present, error is exposed accessibly, one deliberate retry is possible, and only one logical record exists afterward.
- **Slow result → newer choice:** the newer choice stays selected when the older response finally arrives. An old response must not overwrite it.
- **Reload → restored data:** previously saved data is decoded correctly; unsupported legacy data receives an actionable state without silent deletion.
- **Expired session → recovery:** private data stays protected and the intended return location survives the supported sign-in flow.

A pass needs the recorded assertion and observation under matching conditions. A case blocked at login cannot pass later private steps. A mocked upstream outage establishes application recovery under that simulated outage, not current upstream availability.

## Tool selection

Use browser tooling already available in the host or the repository. This package does not require Playwright, a particular browser, or a global installation. When Playwright is already the project runner, its [best practices](https://playwright.dev/docs/best-practices) and [assertions](https://playwright.dev/docs/test-assertions) explain user-visible assertions and bounded waiting. Those references do not override host browser policies or grant execution permission.
