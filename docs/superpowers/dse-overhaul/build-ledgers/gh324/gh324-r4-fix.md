# gh324 r4 — fix round for the r3 review

## Executive summary
- STATUS: DONE. Head `9e399530` on `3aa7d9e2`; develop still `2ed07425` (no rebase). Not pushed.
- MEDIUM 1: reviewer's diff applied after checking it; it is right. Seen in real Obsidian: G-S42 (d) and G-S52 (c) pictured one pane before, two panes now.
- LOW 1-3: README sentences corrected. LOW 4: tests added. Both nits done.
- Gates: tsc, lint 0/1, lint:review 0/42, jest 16441 / 2, check-parts, lifecycle 66/66; `main.js` and `styles.css` unchanged.
- One cost of the fix to note (below): swallowed pictures with the SAME words now stay in the 40-picture store.

## Commits
- `24e1176f` test(lifecycle): a repeated failure is pictured at its check, not after the phase cleans up (#324)
- `9e399530` docs(lifecycle): when a FAIL screenshot comes later or is missing (#324)

## MEDIUM 1
Applied `evidence/gh324-r3-fix.diff` with `patch`; then removed the one comment sentence that described the old final-assertion rule. Dead after it: nothing else (levels 0/1/2 are all still read: `level > at`, and `pick()` tests level 0; the `swallowed` splice is gone with the diff).

Cases I checked before applying: swallowed then real (listed or aborting) -> only the real picture; one-entry final assertion -> one extra picture, not written; two phases, same words -> a picture at each check; two cells, same words -> unchanged.

The cost: before, a swallowed check's picture was dropped when the same words failed again, so it never piled up. Now it stays (not written) and counts against the 40. It takes 40 swallowed checks in one scenario to matter. The harness swallows three cleanup waits, none in a loop, and the green run takes 0 pictures. Not changed.

Tests (`lifecycleFailShots.test.ts`, 21 -> all pass):
- new: two phases, same words, a driven cleanup before each push. Red on `3aa7d9e2` with exactly the review's order (`cleanup B` before `capture 2`): `evidence/gh324-r4-jest-red-on-3aa7d9e2.log`.
- new: a swallowed wait, then a real failure with the same words, listed and not listed: the second picture is written.
- changed: the one-entry final-assertion test now expects 2 captures, 1 picked (also red on the old code); title says "writes no second picture".

## LOW 1 to 4, nits
- README (FAIL screenshots bullet): for an error that is not a check the picture is taken when a list receives it, which can be after that cell's cleanup; `no shot of the failing state` also means the picture itself failed.
- README (Writing a scenario): clean up through `t.reset` or `t.ev`, never with `fs`.
- New tests: two overlapping holds; a file write error does not escape; `push` keeps every item, with and without a recorder.
- Adoption-off judge body indented (`diff -w` of the harness is empty); `ci-cd.md` line wrapped.

## Break each rule once
25 breaks, each turned at least one test red (`evidence/gh324-r4-break-rules.log`), including: first of two overlapping holds releases; the old final-assertion exception put back; each half of the new `pick()` rule; push keeps only the first item; push loses items without a recorder; a write error escapes.

## Real Obsidian (`park()`'s wait forced to fail; `evidence/gh324-r4-<id>-<before|after>-FAIL*.png`, logs `gh324-r4-p-<id>-<side>.log`)
| Scenario | Picture | before (`3aa7d9e2`) | after (`9e399530`) |
|---|---|---|---|
| G-S42 (d) | `FAIL-4` | ONE pane: `embhost` only | TWO panes: `embhost` and `embtracker` |
| G-S52 (c) | `FAIL-3` | ONE pane: `lpembhostend` | TWO panes: `lpembhostend` and `lpembtracker` |

All four runs: exit 1, same message both sides. G-S52 has six failing phases; the cap writes five.

## Gates on `9e399530`
Exit codes: `evidence/gh324-r4-exit-codes.txt` (all 0).

| Gate | Result | Log in `evidence/` |
|---|---|---|
| `npm run tsc` (incl. `tsc -p e2e`) | rc 0 | `gh324-r4-tsc.log` |
| `lint` | rc 0; 0 errors, 1 warning | `gh324-r4-lint.log` |
| `lint:review` | rc 0; 0 errors, 42 warnings | `gh324-r4-lintreview.log` |
| jest (fresh worktree, no shots cache) | rc 0; 16441 passed, 2 skipped; 352 suites + 1 skipped | `gh324-r4-jest.log` |
| `--check-parts` | rc 0; 7 parts, 66 scenarios | `gh324-r4-parts.log` |
| build | rc 0; `main.js` 39c8ccaa...a96978, `styles.css` 663a73e9...dd37, both unchanged, also after the lifecycle | `gh324-r4-sha.txt`, `-sha-after.txt` |
| full lifecycle (flock) | rc 0; `done: 66/66 ok, 0 failed`; 20:04:56 to 20:40:20, load 0.65 to 1.28 | `gh324-r4-lifecycle.log` |

The green lifecycle took 0 pictures, re-ran nothing, and kept no scratch dir (TMPDIR left with Node's compile cache only).
`ok` lines against r2's green run: 56 identical, 9 identical except numbers, 1 differs: G-S63 (b) reads `raw fence in the embed while off: 1 (the fallback may rebuild once)`, r2 read `0 (no rebuild allowed)`. r1's run (`f9aae276`) read 1. It is what Obsidian leaves drawn while the plugin is off; the scenario allows both.

## Not verified
- No CI run. Full e2e not repeated (bundle and `e2e/` same as `3aa7d9e2`, develop unmoved); r2's run: 1049/1056, 0 failed.
- LOW 1-3 are documentation only; their behaviour was forced by the reviewer, not again by me.

## dse-verify
Jest is now +21 over the base: 16441 / 2 measured fresh (16442 / 1 with the shots cache is inferred).

Drive-by fixes: none. Follow-ups: none.
