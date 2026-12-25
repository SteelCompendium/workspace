# gh251 r3 + r5: fix round and final gates

**DONE_WITH_CONCERNS.** Final head `484c31e4` on base `cd331874`; 9 commits; tree clean; not pushed.
F1 fixed and F2 closed (mutants M5, M8, M9, M18 and F1 reverted are each red).
On `484c31e4`: tsc, lint, lint:review, jest, build, lifecycle and full e2e. Shots, freeze and parity carry from `2f72ad3b` (build hashes identical).
**Concern:** lifecycle part 4 went red once (G-S61, one click of three not logged), then green: part 4 4/4, G-S61 alone 6/6.
No code changed after review: both `range-diff`s are 9/9 `=`.

## What changed in this round

- `framework/pipeline.ts`: `applyReservedKeys` returns a finisher. A changed collapse key sets a pending flag that the next chrome build consumes, so the key reaches the chrome once, whether or not the view rebuilt itself. The reviewer's patch tested `chromeHandle === undefined` instead, which also reads true after a rebuild that mounted no handle (an element without chrome), so it would build twice there.
- `framework/sidebar/SidebarPanel.ts`: runs the finisher after `refreshFromOutside`.
- Tests RK15..RK22; e2e `SIDE-OE17` (pinned montage, Log window open).
- `.repo-docs/integration.md`: the sidebar bullet, re-fitted to develop's SC-745 text; then the wording fix (no rebuild only when the edit left the model unchanged).

## Red first

- RK15..RK18 on the rebased head without the fix: `4 failed, 18 passed` (RK19..RK22 guard mutants and pass there).
- `SIDE-OE17` with `pipeline.ts` and `SidebarPanel.ts` without the fix: `0/1 ok, 1 failed` (timed out waiting for the fold).

## Mutants

Run on the fix commit (`cf815f0a`, now `16e49063`), RK file only. Log: `mutants.log`.

| Mutant | Result, killing test |
|---|---|
| M5 keys and serializer before the settle | red: RK20 |
| M8 pins owned as a view child | red: RK21 |
| M9 pins not unloaded with the view | red: RK22 |
| M18 refreshed pins not loaded | red: RK22 |
| F1a finisher not called | red: RK15 RK16 RK17 RK18 |
| F1b finisher does nothing | red: RK15 RK16 RK17 RK18 |
| F1c the two source files without the fix | red: RK15 RK16 RK17 RK18 |
| X1 finisher always builds the chrome | red: RK19 |
| X2 build does not clear the pending flag | red: RK19 |
| X3 build ignores the pending flag | red: RK07 RK08 RK09 RK11 RK12 RK13 RK14 RK15 RK17 |

## Gates

`$D` = `/tmp/claude-1000/s/281410877227/scratchpad/gh251-r3-fix-2018810-1798137942`. `$N` = `$D/gates-cd331874`, `$F` = `$D/gates-bb88d9b0`.

| Gate | Ran on | Exact line | Log |
|---|---|---|---|
| tsc | `484c31e4` | exit 0 | `$N/tsc.log` |
| lint | `484c31e4` | `✖ 1 problem (0 errors, 1 warning)` | `$N/lint.log` |
| lint:review | `484c31e4` | `✖ 42 problems (0 errors, 42 warnings)` | `$N/lint-review.log` |
| jest | `484c31e4` | `Tests: 1 skipped, 15959 passed, 15960 total` (suites `1 skipped, 348 passed, 348 of 349 total`) | `$N/jest.log` |
| build | `484c31e4` | exit 0; hashes below | `$N/build.log`, `$N/build-sha.txt` |
| lifecycle parts 1-7, first run | `484c31e4` | 21/21, 16/16, 9/9, **3/4 (G-S61)**, 7/7, 4/4, 4/4 = 64/65 | `$N/lifecycle-part1..7.log` |
| lifecycle part 4 rerun | `484c31e4` | `OBSIDIAN-LIFECYCLE done: 4/4 ok, 0 failed` (so every part has a green run: 65/65) | `$N/rerun-part4.log` |
| lifecycle `--only=G-S61`, six times | `484c31e4` | `OBSIDIAN-LIFECYCLE done: 1/1 ok, 0 failed` each | `$N/rerun-gs61-1..6.log` |
| e2e full | `484c31e4` | `OBSIDIAN-E2E done: 1038/1045 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs` | `$N/e2e.log` |
| shots (strict, private HOME, 1.15.1 asar), carried | `2f72ad3b` | `shots strict: OK (0 skipped gates; ...; host-copy pin OK)`, 656 PNGs, no FAIL | `$F/shots.log` |
| freeze, carried | `2f72ad3b` | `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)` | `$F/freeze.log` |
| parity, carried | `2f72ad3b` | `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s).` | `$F/parity.log` |

jest reads one passed more and one skip fewer than the brief's 15958 / 2: this worktree has `visual-harness/dist/obsidian-app.css` cached, so the `printTwinDeltaAllowedSet` test runs.

Build hashes, identical on `2f72ad3b` and `484c31e4` (hence the carry):

- `main.js` `6833fe3c8eac5f6a64c469063f6fd3b776437133d12e8c07fd0c4c524e1ecae2`
- `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`

`head-before.txt`, `head-after.txt` and `rerun-head-after.txt` in `$N` all read `484c31e4`; the status files are empty. The full results on `2f72ad3b` are in `$F` (e2e 1036/1043, six sidebar lifecycle scenarios 6/6, jest 15959 / 1).

## The G-S61 red

- Case (b), "LP callouts, upper, middle, lower": `2 + click(s) were logged for 3`, blocks `[6,6,5]`, expected `[6,6,6]`. The lower block stayed at 5 and no other block moved, so the third click did not land. The message's "a click was written into another block" is the scenario's generic wording; the counts do not show that.
- 1 red in 8 runs of G-S61 on this head (load about 0.6 at the start of the red part).
- The scenario does not use the sidebar. This change does run in `pipeline.run()` for every host (a `Component` for the pref pins, a `WeakMap` entry), so the code path alone does not rule it out. G-S61 passed in part 4 on `4b91cae2` and on `47eeb32b` (earlier builds of this branch); it did not run on `2f72ad3b`, whose `main.js` is byte-identical to this head's.
- #254 fixed an earlier G-S61 flake with a different signature (a torn disk read), and dse-verify lists no known lifecycle flake. I did not run base `cd331874` for comparison.
- Screenshot kept at `$N/gs61-fail-shots/G-S61-FAIL.png`. It was taken after the scenario ended (it shows a plain note), so it says nothing about the lost click.

## Rebases

`bb88d9b0` and then `cd331874` (the expected shas). `git range-diff` output: `$F/range-diff.txt` (`ceb80e08..cf425646` against `bb88d9b0..2f72ad3b`) and `$N/range-diff.txt` (`bb88d9b0..2f72ad3b` against `cd331874..484c31e4`); all 9 commits are `=` in both. 1035 e2e test ids in the specs, none repeated.

`git diff 47eeb32b cf425646` (the wording fix) touches only `.repo-docs/integration.md`.

## Interrupted and discarded runs

- The run on `b3937d20` was stopped by me when develop moved (parts 1-4 had passed; not carried).
- The e2e run on `47eeb32b` was cut off when my turn was stopped, so it has no result. My gate script was already gone when I looked; nothing of mine was left, and the lock was held by another effort.
- A message asking for a rebase onto `24f96596` arrived after the r5 brief. It is older than the brief (`24f96596` is an ancestor of `bb88d9b0`), so I did not follow it.

## Not verified

- The cause of the one G-S61 red, and whether base `cd331874` shows it too.
- In real Obsidian, the window-open case is covered for the montage with `collapsed: true` only; the initiative tracker and `collapsible: false` are jsdom only.
- A real print or PDF export with a refresh during it; popout windows; mobile.

## Drive-by fixes:

None.

## Follow-ups:

- Lifecycle G-S61 case (b) lost one click once in 8 runs (above). The owner decides whether to file it. The narrow-sidebar statblock clipping is already filed as #356.
