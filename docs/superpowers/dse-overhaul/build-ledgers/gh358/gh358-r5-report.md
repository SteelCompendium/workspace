# GH358 r5 report (implementer A): rebase onto `29829577`

## Executive summary
- Status DONE. `gh358` rebased onto origin/develop `29829577`, no conflicts, HEAD `fa4dc3e2`, 12 commits, tree clean, no process running, not pushed.
- `range-diff`: all 11 rebased commits are `=`.
- No new text from #342 describes a deleted thing as existing.
- r4 NIT-1 fixed (`fa4dc3e2`, README only).
- tsc clean; lint 0 / 1; lint:review 0 / 42; jest 16274 passed / 2 skipped, 350 suites + 1 skipped (as expected); build ok.
- `main.js` 1453375 (`6ce7fa8b...`, `29829577` built in scratch) -> 1450837 bytes, `224c5897...`; `styles.css` equal, `9209e985...`.
- Not run: lifecycle, e2e, shots, freeze, parity.

## Range-diff (`2a920d51..9030f837` against `29829577..4728f068`)
```
 1:  4516ef60 =  1:  4611e1a5 test: compare initiative parsing with recorded results, not the old parser (#358)
 2:  be4e13f2 =  2:  9476d2a4 test: build initiative models through the live parse path (#358)
 3:  86e85472 =  3:  6a0a5286 refactor: delete parseEncounterData, the old initiative parser (#358)
 4:  6d696c4b =  4:  a2df40c5 refactor: move extractFirstDsBlock to its own file, delete ReferenceResolver (#358)
 5:  ea1d7458 =  5:  61be8ff3 refactor: delete the static parseYaml methods and the old schema validator (#358)
 6:  da76c6f8 =  6:  7208f10e refactor: delete registerElements and the unused LivePreviewBlockHost stub (#358)
 7:  68281332 =  7:  36ad457b docs: fix comments that described the deleted pre-framework code (#358)
 8:  4d1c475d =  8:  222f55aa docs: drop the deleted pre-framework code from the architecture doc (#358)
 9:  0678fcb4 =  9:  18099d77 docs: drop a stale parser reference in the encounter builder comment (#358)
10:  5d10ceae = 10:  69038d66 docs: drop the remaining comments and pointers into deleted code (#358)
11:  9030f837 = 11:  4728f068 test: check recorded key order and a creature's own name and image, correct stale wording (#358)
```
New on top: `fa4dc3e2` test: state plainly that other uses of the recorded bytes check no key order (#358).

## Step 3
Step G name grep over the whole tree (decision records, `docs/superpowers` and the recorded fixtures excluded): only past-tense hits, the same set as before the rebase. No added line in `2a920d51..29829577` names a deleted symbol. I read #342's added docs and source text; nothing there needs a change.

## Step 5
`package.json` and `package-lock.json` did not change between `2a920d51` and `29829577`; no `npm ci`.

## Gates at `fa4dc3e2` (no shots cache)
| gate | result |
|---|---|
| tsc | clean |
| lint | 0 errors / 1 warning |
| lint:review | 0 errors / 42 warnings |
| jest | 16274 passed / 2 skipped, 350 suites + 1 skipped, 3 snapshots (expected 16290 - 16; no test added this round) |
| build | `main.js` 1450837 bytes, `224c58978a00afa67cd910cb0ce382652118ae8197e03a141d730ab7db0571f2`; `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` |
| base build (`29829577`, scratch copy) | `main.js` 1453375 bytes, `6ce7fa8bf1bd43fb7783e46324184d105a6cdeded5445f5657d8af301f232bab`; `styles.css` same sha256 as the branch |

Diff `29829577..fa4dc3e2`: 72 files, +1948 / -1661.

## Drive-by fixes:
None.

## Follow-ups:
None new.

## Evidence (`/tmp/claude-1000/s/281410877227/scratchpad/gh358-r5-impl/`)
`range_diff_r5a.txt`, `gates_r5a.log`, `gate_{tsc,lint,lintreview,jest,build}_r5a.log`, `gate_jest_r5a.json`, `gate_main_r5a.js`, `basebuild_r5a.log`, `base_29829577_r5a/`, `d342_docs_src_r5a.diff`.
