# SC-738 r1-merge report

## Executive summary

- Final HEAD `9d7073e2fc145e0ca7bdb9129c305ad6800422e6`, `HEAD^{tree}` `94abee38046b679478ecc569a3144decedc93f8d` (dse worktree branch `pr-intake-2026-12-15`, 9 squash commits on `bd07269a`, status clean).
- 9 of 10 PRs squash cleanly in the brief's order. **#309 CONFLICTS** (with #308's squash) and was skipped; reverse order (#309 then #308) conflicts too. Cause: #308 moved `slugConditionKey` out of `src/elements/conditionDisplay.ts` into `src/utils/Conditions.ts`; #309 edits it at the old place.
- Battery on `9d7073e2` (9 PRs, no #309): tsc clean, lint clean, `lint:review` 0 errors / 41 warnings, build OK (`require("fs")` count 0), jest 15531 passed / 1 skipped, lifecycle 63/64 (only G-S112 = SC-719), e2e `1014/1029 ok, 0 failed, 15 known-bug, coverage: 564/564 pairs`, shots 656, freeze 280/280, parity 0 / 0 / 24.
- `main.js` sha256 `06527260a69487b3a7b92fc994c2353f79d6eddd087d152363838955988e0f82`, `styles.css` sha256 `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536` (both differ from 7.0.1 baseline: expected, see deltas; styles.css moves only because of #300's `styles-source.css` +34 lines).
- No gate failed because of a PR. No PR code edited, nothing committed beyond the 9 squash commits, no push, no tag, no tracker call.
- Footgun hit: global `~/.gitconfig` has `merge.ff=false`, which makes `git merge --squash` die ("cannot combine --squash with --no-ff"). I passed `-c merge.ff=true` per invocation (no config edited).

## Merge table (order as run)

Author of each squash commit = PR commit author; committer = repo git config (Scott Tomaszewski); messages `<PR title> (#<n>)`, no trailers (0 matches for co-authored/claude/session in `bd07269a..HEAD` bodies).

| PR | Head | Result | Squash commit | Tree after |
|---|---|---|---|---|
| #304 | 2d39cea318d7495845be0ec0a8a28cdf53f3d4b7 | clean | 0f00fc534d3ad014829b15bfaa12f7058153561b | 5e85b7969048a09bd268658afb634d742536ae4e |
| #302 | 5ebe709f820cd108946c6f0dcb9612f0474fcafa | clean | 659b78d71f831f7f53efd904ab38cf569eb569ee | 0cc06429f17494a95ec981a040ea6851ddcb7e41 |
| #301 | cb63558d5e0b9e1e594267c96600bda899f64ff3 | clean | 1683500ba995140a11cfbc9d32e50d1cba5c5aa7 | 45080c8dcc273b64b06da44a1097853c2e48f8e1 |
| #305 | 7f4afca76c8dffd363375199b4fc2f5620e0b0b8 | clean | 5a67e4f2763df60900dbfb698b82c4c9d930ac52 | 1df3d998fb6632df14efca84862b3e4be73eb928 |
| #303 | bf864c4a93834c8a6050f0be6c3b16e3e4a5012a | clean | 1a5001c44d203a0c41e7b20e55efedd2733981db | 611a040b80a77dea78aadaf701829d12a1306bda |
| #306 | 1ab7cd1a659bb2c35581032fe870d11cd1f49f00 | clean | ad4ede5f5667c32bf94e5c4e48e8bc30a3ff6884 | d4e2aa870c22b48b2fc8f7f338bbf219d16bf6cf |
| #307 | 475b11dd9d6cfd3e4bf0f436684fd8fd1cf976fb | clean | 383e18ffa5f5431ea694fe473e3f9c9ddbac68cc | f6684e4f796e504dcc62f628e75b54a119bfdbfa |
| #308 | 6a2c5b029d90a8f6d89ec91b244be44efae671d5 | clean | 8843d709abde6924e87507afbff99d8342d7ce8b | adc28f78ea3fec7fb9af5aa0ab54515ebdb9e2a9 |
| #309 | 223809f8ed6bdd8a145594ffc96a498645415a22 | **CONFLICT, skipped** (`git reset --hard HEAD`) | - | unchanged (adc28f78...) |
| #300 | 7087d45426c06daba8c72ddfeff19493162565a9 | clean | 9d7073e2fc145e0ca7bdb9129c305ad6800422e6 | 94abee38046b679478ecc569a3144decedc93f8d |

All ten ref shas match the ledger table. #300 and #308 both touched `src/elements/initiative/model.ts` and `docs/initiative-tracker.md`: auto-merged cleanly.

### #309 conflict (squash onto the chain after #308)

`git merge --squash refs/pr/309` output: `CONFLICT (content): Merge conflict in src/elements/conditionDisplay.ts` (`test/unit/model/conditionDisplay.test.ts` auto-merged). Status `UU src/elements/conditionDisplay.ts`. Hunk (HEAD side empty because #308 deleted the function there; #309 side re-adds the whole edited function):

```
@@@ -21,3 -21,35 +21,38 @@@ export function titleCaseConditionKey(k
  		.join(' ');
  }
++<<<<<<< HEAD
++=======
+ 
+ /** The longest slug this function will ever return (SC-186 fix-round LOW-2) ... */
+ const MAX_SLUG_LENGTH = 64;
+ 
+ /** Typed custom-condition text -> a lowercase `Condition.key` slug (SC-186 fix-round
+  *  LOW-2, issue #114). NFKD separates ... NFC ... Unicode letters and numbers ... */
+ export function slugConditionKey(text: string): string {
+ 	const slug = text
+ 		.normalize('NFKD')
+ 		.replace(/[̀-ͯ]/g, '')
+ 		.normalize('NFC')
+ 		.toLowerCase()
+ 		.replace(/[^\p{L}\p{N}]+/gu, '-')
+ 		.replace(/^-|-$/g, '');
+ 	if (slug.length <= MAX_SLUG_LENGTH) return slug;
+ 	return Array.from(slug).slice(0, MAX_SLUG_LENGTH).join('').replace(/-$/, '');
+ }
++>>>>>>> refs/pr/309
```

Full diff: `.../sc738-r1-merge/conflict-diff-309.txt`. After #308, `slugConditionKey` lives at `src/utils/Conditions.ts:18` (imported by `src/views/ConditionsModal.ts:58` from `@utils/Conditions`; its test now imports it from `src/utils/Conditions` in `test/unit/model/conditionDisplay.test.ts`). #309's base is `main` (merge-base `1c7300bd`), so #309 also would need its function edits re-applied in `Conditions.ts`; even a git-clean resolution would silently resurrect the function in `conditionDisplay.ts` as a second copy. Needs a contributor rebase onto develop, or an owner decision.

### Alt order (#309 then #308) on throwaway `sc738-alt` from `bd07269a`

#309 squashes cleanly onto develop (commit `970346c9`). Then `git merge --squash refs/pr/308` **CONFLICTS** in `src/elements/conditionDisplay.ts` (modify/delete shape: HEAD side keeps #309's edited function, #308 side deletes it; `test/unit/model/conditionDisplay.test.ts` auto-merged). Same file, same root cause; reverse order does not help. Branch deleted (`git branch -D sc738-alt`), worktree back on `pr-intake-2026-12-15` at `9d7073e2`. Conflict diff: `.../alt-conflict-diff.txt`.

## Gates on `9d7073e2` vs baseline `bd07269a`

| Gate | Baseline | Measured | Delta / explanation |
|---|---|---|---|
| `npm ci` | - | rc 0 | - |
| tsc (`npm run tsc`, incl. `-p e2e`) | clean | clean, rc 0 | - |
| lint | clean | clean, rc 0 | - |
| `lint:review` | 0 err / 41 warn | `41 problems (0 errors, 41 warnings)` | none |
| production build | `require("fs")` 0 | `check-no-fs-eval OK`, `grep -c 'require("fs")' main.js` = 0 | - |
| `main.js` sha256 | `53d6b11f...afd96` | `06527260a69487b3a7b92fc994c2353f79d6eddd087d152363838955988e0f82` | expected, source changed in all 9 PRs |
| `styles.css` sha256 | `cd9f2a2b...49d1` | `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536` | #300 adds 34 lines to `styles-source.css` (statblock link styling); no other PR touches CSS. Freeze did not move (see below) |
| jest, fresh tree (before shots) | 15481 / 2 skipped (15482/1 minus the shots-cache effect) | 15530 passed / 2 skipped, 337 suites passed + 1 skipped, rc 0 | +49 |
| jest, after shots | 15482 / 1 skipped | **15531 passed / 1 skipped**, rc 0 | +49 |
| lifecycle (7 parts, union) | 63/64 (G-S112 = SC-719) | **63/64**: parts 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 2/3. Only failure G-S112, same CRLF message as SC-719 (part 7, rc 1) | none |
| e2e (full, under `flock /tmp/dse-full-gate.lock`) | `1008/1024 ok, 0 failed, 16 known-bug, 560/560` | **`OBSIDIAN-E2E done: 1014/1029 ok, 0 failed, 15 known-bug, coverage: 564/564 pairs`** | +5 tests, +6 ok, -1 known-bug, +4 pairs (below) |
| shots | 656 | 656 files, rc 0 | none |
| freeze | 280/280 | `freeze OK (280/280 frozen print PNGs byte-identical ...)` | none, no rebaseline |
| parity | 0 / 0 / 24 | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0 | none |

Host load at start of e2e was 0.33; lifecycle part 1 ran at load ~20 and still passed.

### Delta by PR

Jest +49 (each PR's added `it`/`test` lines in `test/`, `test.each` expanded):

| PR | Jest delta | Notes |
|---|---|---|
| #304 | +1 | `test/unit/prefs/catalog.test.ts` |
| #302 | +1 | `compendiumSearchModal.test.ts` (+1; two other files edit assertions only) |
| #301 | +2 | `characteristics.test.ts` +1, `characteristicsGrid.test.ts` +1 |
| #305 | +3 | 4 added, 1 renamed (`roll-parse.test.ts`), `roll.test.ts` +1, `feature-roll.test.ts` +1 |
| #303 | +13 | 9 added `test(` lines across `counter-serialize.test.ts` and `counter.test.ts`, one of them a 5-row `test.each` (+4 on expansion) |
| #306 | +1 | `montage-matrix.test.ts` |
| #307 | +1 | `scaffold.test.ts`; 3 serialize tests edited |
| #308 | +7 | `Conditions.test.ts` +4, `conditions-modal.test.ts` +2, others edited |
| #300 | +20 | `initiative-statblock-link.test.ts` (398 lines), `e2eCensus.test.ts` adds 2 tests (20 added `it`/`test` lines in total across the PR's test files) |
| Sum | 49 | matches 15482 -> 15531 |

(Per-PR split derived from the diffs, not from per-commit jest runs; the sum equals the measured total exactly.)

e2e: new tests INIT-SB01..INIT-SB04 (#300, `e2e/specs/initiative/statblock-link.e2e.ts`) and MONT-S22 (#306) = +5 total; CTR-Q01 (#303) turned from `knownBug('SC-674')` into a plain `it`, so +1 ok, -1 known-bug, total unchanged. 1008+5+1 = 1014 ok; 16-1 = 15 known-bug; 1024+5 = 1029. Pairs 560 -> 564: #300 adds 4 pairs (`init.statblock` click and Enter, `sedit.statblock`, `pool.statblock`; manifest edits in `e2e/manifest/{initiative,stamina-edit-modal,minion-pool-modal}.ts`); #306 only adds S22 to existing pairs.

Lifecycle scenario count unchanged at 64 (no PR touches `obsidian-lifecycle.mjs`).

## Evidence artifacts (all absolute)

Scratch dir `D=/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc738-r1-merge`:

- `D/merge-table.txt` (final merge table + commit log), `D/merge-<n>.log`, `D/commit-<n>.log`, `D/msg-<n>.txt`, `D/merge.sh`
- `D/conflict-diff-309.txt`, `D/conflict-status-309.txt`, `D/alt.log`, `D/alt-308.log`, `D/alt-conflict-diff.txt`
- Gate logs `D/log-<name>.txt` with `D/rc-<name>.txt`, `D/start-/end-<name>.txt`: `npmci`, `tsc`, `lint`, `lintreview`, `build`, `jest` (fresh), `jest2` (after shots), `lc1`..`lc7`, `e2e`, `shots`, `freeze`, `parity`; helper scripts `D/gate.sh`, `D/wait.sh`
- e2e coverage output: `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements/e2e/.out/coverage.json`
- Kept lifecycle temp dir with the G-S112 failure screenshot (mine): `/tmp/dse-obsidian-lifecycle-IuZear`
- Worktree: `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements` at `9d7073e2` (clean; `main.js`/`styles.css` present but gitignored, built from this HEAD)

## Drive-by fixes

None.

## Follow-ups

1. #309 (non-Latin condition keys) cannot merge onto develop as submitted: it edits `slugConditionKey` in `src/elements/conditionDisplay.ts`, which #308 relocated to `src/utils/Conditions.ts`. If #308 is accepted, #309 needs a contributor rebase that re-applies its `\p{L}\p{N}` / NFC / code-point-clamp change in `Conditions.ts` (and updates its tests' import). If #309 is accepted instead of #308 the two cannot both land without that rebase either way. #309 also targets `main`, not `develop`.
2. `~/.gitconfig` `merge.ff=false` breaks `git merge --squash` for anyone reproducing this (worth a line in dse-verify or the land-stack skill: use `-c merge.ff=true`).
3. Lifecycle part 7's G-S112 still fails (SC-719, known); no change.
