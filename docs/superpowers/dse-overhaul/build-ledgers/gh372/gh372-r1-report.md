# GH372 r1 implementer report

## Executive summary
- DONE. Commit `53d5ae53` on `gh372`, base `a1e7fc3b` (rebase onto origin/develop did not move it). Not pushed.
- A finished montage folds to `complete · s/limit` (uses `montageTallies`); a live one is unchanged.
- jest 16450 passed / 2 skipped (base 16439 / 2, +11 new). Red on base: 9 of the 11.
- tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings.
- e2e montage chrome spec 8/8; `MONT-C08` red with `definition.ts` reverted.
- `styles.css` sha256 unchanged; `main.js` changed. Screenshot saved. No existing assertion changed.

## Commit
`53d5ae53` fix(montage): the folded line of a finished montage says "complete" (#372)

Files: `src/elements/montage/definition.ts`, `test/dom/framework/chromeRollout.test.ts`, `test/dom/elements/montage.test.ts`,
`e2e/specs/montage/chrome.e2e.ts`, `docs/gm-trackers.md`, `docs/common-element-fields.md`, `CHANGELOG.md`.

In `chromeRollout.test.ts` the table comment "appears exactly once" became "at least once", because montage now has four rows.
No manifest or census change was needed for `MONT-C08`.

## Red on base (tests written first)
`gh372-r1-jest-focus-red-base.log`: 9 failed, 189 passed, 198 total.
- Failed: `montage/done`, `montage/failed`, out of rounds, typed past the end, success limit mid-round, failure limit mid-round,
  no title, drawn already folded, the line follows the model.
- Green on base as intended (live line unchanged): `montage/mid`, the last round still in play.

## Jest accounting (16439 -> 16450)
- `chromeRollout.test.ts` +3: `montage/mid`, `montage/done`, `montage/failed`.
- `montage.test.ts` +8: six table rows, drawn already folded, End round / Reopen.
- 2 tests / 1 suite skipped, as on base.

## Gates
| gate | result |
|---|---|
| tsc | rc 0 |
| lint | 0 errors, 1 warning |
| lint:review | 0 errors, 42 warnings |
| jest | 352 suites passed, 1 skipped; 16450 passed, 2 skipped; 3 snapshots |
| build main.js | `64c6bf872fe569f921d5c3bd0bb38476a16b77643634c88ad75a91a8e7a057c7` |
| build styles.css | `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (equals base) |
| e2e at head (`--only=MONT-C01..C08`, all of the chrome spec) | 8/8 ok, 0 failed, E2E_RC=0 |
| e2e `MONT-C08`, `definition.ts` reverted | 0/1, rc 1 |

## Folded lines seen
- Real Obsidian at head: `Montage: Beat the Tide (complete · 3/5)` and `Montage: Cross the Ashfall (round 2 · 1/4)`.
- Real Obsidian, `definition.ts` reverted: `Montage: Beat the Tide (round 3 · 3/5)`.
- jsdom at head: `Montage: Cross the Gap (complete · 3/6)`, `... (complete · 6/6)`, `... (round 2 · 3/6)`, `Montage (complete · 3/6)`,
  `Montage: Cross the Ashfall Wastes (complete · 6/6)`, `Montage: Hold the Ferry Landing (complete · 3/6)`,
  `Montage: Cross the Ashfall Wastes (round 3 · 5/6)`.

## Screenshot
`gh372-r1-folded-exhausted-53d5ae53.png`, from a separate `MONT-C08` run with a temporary one-line `saveScreenshot` patch.
The spec was restored with `git checkout` afterwards; the tree is clean and the rebuilt hashes match the table.

## Evidence
All in `/tmp/claude-1000/s/281410877227/scratchpad/gh372-r1-impl/`.

## Drive-by fixes:
None.

## Follow-ups:
None.
