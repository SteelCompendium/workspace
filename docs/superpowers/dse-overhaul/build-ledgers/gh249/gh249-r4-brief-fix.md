# gh249 r4: fix round (on `1c4eb710`)

Findings from `gh249-r3-review.md` to fix, verbatim:

> **L1, `src/elements/negotiation/view.ts:340` (sidebar only):** Failure: "reset" is still announced falsely if Reset is chosen while an earlier save is in flight and being refused. I saw it 2/2, but only with that save slowed to 40 and 300 ms. Fix: capture `const model = this.model` before `resetData()`, then use `if ((await this.persist()) && !this.undoIsStale(model)) new Notice(...)`. This fixed it 2/2 and lost no true Notice. I did not run jest with the guard, and it needs one test.
> **L3, `view.ts:334` (comment only):** a dropped write does not always show "not saved". A rejected write shows no Notice, only a console error. "Not saved" is also limited to one per note per 5 s.

The guard diff: `/tmp/claude-1000/s/281410877227/scratchpad/gh249-r3-p7x3/gh249-r3-d5-guard.diff`.

- L1: apply the guard; one jsdom test, red without it (the model is replaced by an outside refresh between Reset and a write that reports true: "not saved" shown, no "reset" Notice), plus check that the existing true-Notice tests stay green. If `undoIsStale`'s doc comment no longer describes its callers, extend it by a clause.
- L3: make the comment true and short.
- Out of scope: L2 (ledger D4), I1, everything else in r3.

Fetch first; if develop moved, rebase and give the new base sha. Then tsc (both projects), lint, `lint:review`, full jest, build, the negotiation e2e folder. New commit(s), no amend. Record sha256 of `main.js` and `styles.css` from a build of the final head, then remove both built files. Report `gh249-r4-fix.md`, same return contract.
