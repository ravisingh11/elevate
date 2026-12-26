# Set up affected testing in a repository

Use this path when the user asks for a lasting change to the project's workflow.

## Preserve the baseline

Find the commands contributors actually run, including wrappers, scripts, CI, packaging and release checklists. Record the current full sequence, target matrix, expensive prerequisites and required checks before changing defaults. Identify every unattended caller of a bare verification command. Pin callers that require full coverage to the explicit full mode before changing the default.

Use the existing runner or task system where possible. Keep equivalent native flags and legacy aliases. When adding an interface, use this contract.

| Invocation | Expected behavior |
| --- | --- |
| `./verify` or `./verify --affected` | Choose the checks warranted by the diff. Explain any unmapped behavior. |
| `./verify --quick` | Cheap, relevant local checks with no app builds or live services. |
| `./verify --dry-run` | Show the selected checks, reasons, missing inputs and expensive steps for the chosen mode. Never run them. |
| `./verify --base REF` | Change the comparison base. Fail clearly on an invalid ref. |
| `./verify --release` | Run the complete established release verification even when nothing changed. Retain each platform's prerequisites and explicit distribution boundaries. |

A request for faster local feedback does not by itself authorize reducing hosted checks, changing branch protections or modifying release automation outside the repository.

## Make selection predictable

- Use the project's dependency graph or test runner first. Otherwise create a small, reviewable mapping in the repository. Keep the finished runner usable without a local skill installation or private machine paths.
- Include branch commits, staged, unstaged and untracked files. Treat both sides of renames as affected. Avoid false success on missing history, empty selectors, a deleted test or an unknown source. For unmapped changes choose an owning suite, a limited build with an explicit coverage gap, or a reported blocker.
- Select by changed behavior where reliable. A wording-only edit in a billing module should stay cheap. A shared fixture edit can affect several suites. For changes to shared interfaces follow dependents beyond the edited package.
- Batch selectors by target. Reuse compatible outputs. Respect existing queues. If worktrees contend for a shared build directory, serialize the relevant heavy steps across those worktrees, allow valid nested calls and release the lock on failure. Leave unrelated projects independent.
- Make budgets adjustable. If a budget prevents required checks from running, return an incomplete result with the next step. Preserve full release coverage and never turn skipped or missing work into a green result.

## Prove the new default

Exercise the real entry point in an isolated fixture. Cover a clean tree, a wording change, a mixed code and test change, a shared dependency, a rename or deletion, an unmapped file, and an invalid base. Check that the bare command equals affected mode, dry-run has no execution side effects, a failed child fails the parent, and zero selected tests cannot masquerade as a pass.

Compare the original full sequence to the release plan, including platform-specific jobs. Use harmless stand-ins for costly or external commands when testing routing. Run one real focused check where feasible. Record exactly which checks ran and which were simulated or previewed. Update contributor instructions and release call sites together. Keep the user's requested merge and publication scope.
