# GH358 r6 review (reviewer B): rebase check + full battery on `fa4dc3e2`, base `29829577`

## Executive summary
- Verdict: PASS on `fa4dc3e2`. CRITICAL 0, HIGH 0, MEDIUM 0, LOW 0, NIT 0.
- Delta: PASS, no findings. The 11 old commits are `=` in `range-diff`; one new commit, `fa4dc3e2`, README only, fixes r4 NIT-1.
- All gates run on this head, each matches the expected number, one run each, no red and no rerun: jest 16274 / 2, lifecycle 66/66 (`G-S61`, `G-S342` ok), e2e 1039/1046 with 7 known-bug, shots 656, freeze 320/320, parity 0 / 0 / 24.

## Delta
- **`range-diff 2a920d51..9030f837 29829577..gh358`:** commits 1-11 `=`, commit 12 new. Author and messages carry no AI attribution.
- **`fa4dc3e2`:** 2 lines in `test/fixtures/initiative/recorded/README.md`: "Other uses of `bytes` do not check key order". True.
- **`.repo-docs/architecture.md`:** every line #342 added is still there; our diff against `29829577` holds only our removals and rewordings, as reviewed in r2. True against the code.
- **#342's 12 files:** no added line names a deleted symbol.
- **Behaviour against `29829577`:** without comments, 17 changed source files are comment-only; the rest only remove code or change the import to `@utils/firstDsBlock`. Bundles: no added code except the moved `SccResolver` text. My build of the base: `6ce7fa8b...`, 1453375 bytes, as r5 reported.
- **Jest accounting, my own runs:** base 16292 tests, branch 16276, difference -16, in the 8 expected files. Every test name stored in the recorded fixtures exists. (My base copy skips 4, not 2: two token-map tests need a workspace file that is not next to the copy.)

## Gates (`fa4dc3e2`, one run each)
| gate | result | expected |
|---|---|---|
| tsc (with `-p e2e`) | clean | clean |
| lint | 0 errors / 1 warning | 0 / 1 |
| lint:review | 0 errors / 42 warnings; base copy of `29829577` also 42 | no more than base |
| jest, no shots cache | 16274 passed / 2 skipped, 350 suites + 1 skipped | same |
| build | `main.js` `224c58978a00afa67cd910cb0ce382652118ae8197e03a141d730ab7db0571f2`, 1450837 bytes; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` | same |
| lifecycle | 66/66, 0 failed: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 5/5. `G-S61` ok, `G-S342` ok, no rerun | 66/66 |
| shots strict (private HOME, 1.15.1 asar) | 656, `shots strict: OK` | 656 OK |
| freeze | 320/320, no baseline change | 320/320 |
| parity (after shots) | 0 / 0 / 24 | 0 / 0 / 24 |
| e2e full | `1039/1046 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` | 1039/1046, 7 known-bug, 564/564 |

State: no process of mine left in the worktree, tree clean on `fa4dc3e2`; built `main.js`, `styles.css` and `visual-harness/dist` removed.

## Logs
`/tmp/claude-1000/s/281410877227/scratchpad/gh358-r2-review/r6/`: `gate_{tsc,lint,lintreview,jest,build,lc1..lc7,shots,freeze,parity,e2e}.log`, `gate_jest.json`, `sums.txt`, `base_jest.{log,json}`, `acct.txt`, `base_lintreview.log`, `strip.log`, `norm.diff`, `build_{base,branch}.log`.
