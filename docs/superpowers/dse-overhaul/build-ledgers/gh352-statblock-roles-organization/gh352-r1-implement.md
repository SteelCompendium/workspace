# gh352 implement report (r1, r3, r4)

## Executive summary
- Fix is done: `CHAMPION`, `COMPANION`, `RETAINER` added to `ORGANIZATIONS` in `src/model/StatblockConfig.ts`.
- Head `bb88d9b0` = two commits (`1dd498fb`, `bb88d9b0`) on origin/develop `24f96596`. Not pushed, no trailers.
- Rebase was conflict-free; range-diff shows both patches unchanged (`=`).
- Static gates on `bb88d9b0` (fresh clone): tsc ok; lint 0/1; lint:review 0/42; jest 15936 passed / 2 skipped; build ok.
- Lifecycle 65/65: parts 1-6 on the pre-rebase base `ceb80e08`, part 7 on `bb88d9b0`.
- PENDING: the full e2e.
- Not reproduced in Obsidian; shots, freeze and parity not run (D3).

## Commits
| sha (rebased) | was | content |
|---|---|---|
| `1dd498fb` | `03aa82d8` | the three names, two source comments, the test-file comment, tests, changelog |
| `bb88d9b081128edbdde41ac8099dfba406a83a49` | `4cf683b2` | r3: changelog wording, `docs/statblock.md` organization lists (two lines), "alone" test over all nine names |

Files: `src/model/StatblockConfig.ts`, `test/unit/model/statblockConfig.test.ts`, `test/unit/model/statblockHeader.test.ts`, `CHANGELOG.md`, `docs/statblock.md`.
No logic change beyond the set. The loop comment no longer says "exactly": the SDK reader also trims, drops empty parts and warns on a second role, and the shim does none of that.

## Tests (red, then green)
- Red on unfixed code: 7 failed / 19 passed of 26. The header case received "Harrier", expected "Retainer Harrier".
- Green with the fix: 26/26. After r3: 32/32.

## Static gates

### `03aa82d8` on `ceb80e08` (r1)
tsc exit 0; lint 0 errors / 1 warning; lint:review 0 / 42; jest 15920 passed / 2 skipped (347 suites + 1 skipped); build exit 0, `main.js` `de5ec5f66bb3414a542e33375bf36c02d0e0e0ba116c335e21aa84300919bc74`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`. Load 11 to 32.

### `bb88d9b0` on `24f96596` (r4, fresh scratch clone, `DSE_TOKEN_MAP_PATH` set)
| Gate | Result |
|---|---|
| `npm ci` | exit 0 |
| tsc | exit 0 |
| lint | exit 0, 0 errors / 1 warning |
| lint:review | exit 0, 0 errors / 42 warnings |
| jest | exit 0, 15936 passed / 2 skipped (347 suites + 1 skipped), 162.5 s; as expected (15923 + 13) |
| build | exit 0 |
| `main.js` sha256 | `c5e5959818c40347a45803340734a1257a278473dde6a3a221b829a83389be9b` |
| `styles.css` sha256 | `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (baseline) |

`main.js` differs from r1 because SC-740 changed `src/` under the branch. Load 4 to 22, part 7 running alongside.

## Lifecycle and e2e (script PID 2351133, one host-lock hold each)
| Gate | Head when it started | Result | Start load (1 min) |
|---|---|---|---|
| part 1 | `03aa82d8` | 21/21 | 29.7 |
| part 2 | `4cf683b2` | 16/16 | 2.3 |
| part 3 | `4cf683b2` | 9/9 | 3.9 |
| part 4 | `4cf683b2` | 4/4 | 2.1 |
| part 5 | `4cf683b2` | 7/7 | 1.0 |
| part 6 | `4cf683b2` | 4/4 | 2.6 |
| part 7 | `bb88d9b0` (started 17:24:29, rebase done 17:23:19) | 4/4 | 5.5 |
| e2e | not started | PENDING | |

Parts 1-6 ran without SC-740 (`src/elements/roll/model.ts`, `src/framework/roll/parse.ts`). They were not re-run on the rebased head. r3 changed no `src/`, so `4cf683b2` and `03aa82d8` build from the same sources; the hashes on `4cf683b2` itself were not measured.

## Artifacts
All in `/tmp/claude-1000/s/281410877227/scratchpad/gh352-r1-impl-k7q2/`:
- r1: `jest-red.log`, `jest-green.log`, `tsc.log`, `lint.log`, `lint-review.log`, `jest.log`, `build.log`, `build-sha.log`, `static-head.log`, `jest-head.log`, `build-head.log`
- r3: `jest-r3.log`
- r4: `r4-head.log`, `r4-{npmci,tsc,lint,lint-review,jest,build}.log` and `.exit`, `r4-build-sha.log`, clone `gh352-r4-clone/`
- Heavy gates: `<gate>.log`, `<gate>.exit`, `<gate>.head`; `heavy.done` when all have run

## Not verified
- The e2e result.
- The bug and the fix in a real Obsidian by hand.
- Shots, freeze, parity.

Drive-by fixes: none.

Follow-ups: none needing a ticket. Recorded in the ledger already: L2 (two organizations in one list, last wins) accepted; I2 (comment in the encounter view lists six organizations) dropped.

## Owner addendum: e2e result
Full e2e on `bb88d9b0`: `OBSIDIAN-E2E done: 1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, exit 0, 17:42 to 17:51, load 5 to 6, one run.
