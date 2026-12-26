# gh324 r4 — fix round

Read `gh324-r3-review.md` in full, then the owner rulings on r3 at the end of `gh324-decisions.md`. Same worktree, on top of `3aa7d9e2`. Fetch first; if develop is no longer `2ed07425`, rebase and give the new base.

1. **MEDIUM 1**: apply `evidence/gh324-r3-fix.diff`. Read it critically: if you see a case it gets wrong, say so instead of applying it silently. Remove what it makes dead (`swallowed`, unused levels or fields, comments that describe the old rule). Add the jest test the review asks for: two phases, the same words, a cleanup before each push; red on `3aa7d9e2`. Also keep covered: a wait swallowed on purpose, then a real failure with the same words: the picture written is the real one.
2. **LOW 1 to 3**: correct the README sentences as prescribed, short and plain.
3. **LOW 4**: tests for overlapping holds, a file write error, `push` keeping every item. Break each rule once: red.
4. **Nits**: indent the judge body at `obsidian-lifecycle.mjs:3699-3707`; wrap the long line in `.repo-docs/ci-cd.md`.
5. Real Obsidian: G-S42 with `park()`'s wait forced to fail, as in the review: the (d) picture shows both panes. The same for G-S52 (c), which the review did not run. Copy the PNGs to `evidence/gh324-r4-*.png` and look at them.
6. Gates on the final commit, exit codes written to files: tsc, lint, `lint:review`, jest, `--check-parts`, build + the two sha256, full lifecycle under the lock (all 66). Full e2e only if develop moved.

Nothing else. Report `gh324-r4-fix.md`, same rules as r1.
