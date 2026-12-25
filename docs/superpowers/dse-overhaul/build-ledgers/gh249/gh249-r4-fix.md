# gh249 r4: fix round

## Executive summary
1. DONE. L1 and L3 fixed in `5c15674e` on top of `1c4eb710`. Base `b16117e2` (origin/develop had not moved). Tree clean, nothing pushed.
2. L1: the reset Notice now also needs `!this.undoIsStale(model)`; new jsdom test OM15, red before the guard.
3. jest 16347 passed / 2 skipped, tsc clean, lint 0 errors 1 warning, lint:review 0 errors 42 warnings, negotiation e2e 103/103, build exit 0.
4. Not run: full e2e, lifecycle, shots, freeze, parity; no real-Obsidian re-run of r3's slowed-save probe.

## Commit
`5c15674e24d09212b73239f9dd5a62ffbe28288b` fix(negotiation): no "reset" notice when the model was replaced before the write landed (#249)

## Change
- `src/elements/negotiation/view.ts` `resetNegotiation`: the reviewer's guard, as in `gh249-r3-d5-guard.diff`. Comment rewritten (L3): "reset" only on a successful write of the model that was reset; a failed write says nothing here, and the host may show "not saved" (rate limited per note) or only log.
- `src/framework/view.ts`: one added line in `undoIsStale`'s doc comment naming this caller.
- `test/dom/elements/negotiation-options-menu.test.ts`: OM15 (fake host; `refreshFromOutside` with a new model before the write reports true; expects the "not saved" Notice only).

## Measured
- OM15 before the guard: 1 failed, 14 passed (received "Negotiation reset to initial state", expected "not saved").
- After the guard: negotiation jest suites 744 passed, 11 suites; the earlier true-Notice tests (OM02, OM09, OM14 and the rest) stay green.
- Full gates at `5c15674e`: `npm run tsc` exit 0; lint 0 errors 1 warning; lint:review 0 errors 42 warnings; `npx jest` 16347 passed / 2 skipped / 16349 total, 351 suites passed, 1 skipped; `npm run e2e -- --element=negotiation` 103/103 ok, 0 failed, 0 known-bug; `npm run build` exit 0.
- Load average 6 to 11.

## Build hashes (`npm run build` at `5c15674e`; both files removed afterwards)
- `main.js` `0d732a7f1b3189bb9d2d84099ce9faec5fe9a89139e858521c49f18481a5100e`
- `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`

## Note
`undoIsStale` shows its "not saved" Notice without the rate limit. In r3's L1 sequence (an earlier save refused by the host) the user can therefore see "not saved" twice. Inferred from the code, not measured.

## Drive-by fixes
None.

## Follow-ups
None new.

## Artifacts
`/tmp/claude-1000/s/281410877227/scratchpad/gh249-r2-v9q4/logs/`: `jest-r4red.log`, `jest-r4green.log`, `r4-tsc.log`, `r4-lint.log`, `r4-review.log`, `r4-jest.log`, `r4-e2e.log`, `r4-build.log`, `r4-sha256.txt`. Script: `/tmp/claude-1000/s/281410877227/scratchpad/gh249-r2-v9q4/scripts/gh249_r4_gates.sh`.
