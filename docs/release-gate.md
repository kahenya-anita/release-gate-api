# Release gate

A release ships only when every rule below is met. One blocker means the release is on hold.

## Rules

1. A failing test in a file the release diff changes is a blocker. It cannot be skipped.
2. A failing test outside the release diff can be waived only if a fresh run passes with no code change, and the reason is written down.
3. `/health` and `/posts/42/status` must return `200` in under 0.5 seconds.
4. Re-running the workflow until it turns green is not a fix.
5. One blocker means hold.

## Terms

- **Release diff:** the files that differ between `main` and the release branch.
- **Fresh run:** a new workflow run on the same commit, with no change to the code.
- **Waiver:** a written note naming the test, the cause of the failure, and the run that passed.

## Decision

The decision is recorded in `docs/release-decision.md` once every rule has been checked.
