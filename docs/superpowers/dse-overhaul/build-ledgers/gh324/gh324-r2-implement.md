# gh324 r2 — judge a trial before it cleans up (D1a)

## Executive summary
- STATUS: DONE_WITH_CONCERNS. Head `3aa7d9e2`, rebased onto develop `2ed07425` (was `22a84995`); range-diff: all 4 commits `=`. Not pushed.
- 11 scenarios now judge before cleanup: your 8, plus G-S8 (reset), G-S77 (Escape) and G-S342 two panes (pane detach).
- Fixed a bug of my r1: a second cell failing with the SAME words got no picture (seen in real Obsidian, G-S342 rv + lp).
- LIMIT: the picture is the trial's END state. A value recorded mid-trial shows whatever the trial's later steps left. G-S83 form (case 6) ends by closing the preview, so `gh324-6-after-2.png` looks as before.
- Gates: tsc, lint 0/1, lint:review 0/42, jest 16436 / 2, lifecycle 66/66, e2e 1049/1056 (7 known-bug), 564/564; `main.js` unchanged.

## Commits (on `2ed07425`)
| now | before rebase | subject |
|---|---|---|
| `52c5b432` | `8d8db6f3` | take the FAIL screenshot when the check fails |
| `26f01e6a` | `f9aae276` | docs |
| `064a7b6d` | `25106aaa` | judge a trial's record before it cleans up |
| `3aa7d9e2` | `e44d06b5` | a second cell with the same words gets its own screenshot |

range-diff (`evidence/gh324-r2-range-diff.txt`): `8d8db6f3 = 52c5b432`, `f9aae276 = 26f01e6a`, `25106aaa = 064a7b6d`, `e44d06b5 = 3aa7d9e2`.

## What moved, and how
- `judgeNow(judge, rec)` (in `lifecycle-fail-shots.mjs`, tested): runs the judging code, holds its throw, returns a function that re-throws it after the cleanup. So a judge that throws behaves as before: same cell reports it, same abort or next cell. No await, no sleep, no CDP call added.
- Each trial takes `judge` and runs it at the top of its `finally`, before the cleanup. G-S77: before the Escape. G-S8 `writeOnce`: before `t.reset`. G-S342 two panes: before `return`; the throw is re-raised outside the call site's per-cell `try`, where it was.
- Call sites pass the old judging code unchanged. `bad` is declared before the call (it was after).
- G-S91: `continue` became `rerun = true; return;` and the loop's `break` became `if (!rerun) break;`. Same condition, same `gaps` and `outcomes`.
- Stays after the cleanup: `r.modalsLeft` (G-S96, S99, S115; it is counted during the cleanup), and G-S115's `run ...` line that follows it (order kept). The first push for the cell has already taken the picture.

## Mechanical check of texts and conditions (develop `22a84995` harness vs head; `evidence/gh324-r2-texts.cjs`, output `-texts-tokens.txt`)
Token-stream compare (indentation ignored, every character inside strings and templates counted):
- push/expect/fail/Error argument texts: 1045 -> 1048. Differences: `'CDP socket closed'` +2 (`send`, `gate.abort`), `message` +1 (`t.fail`). All r1 plumbing. No check text changed.
- `if` / ternary conditions: 763 -> 766. Differences: `this.closed` +1, `process.env.DSE_LIFECYCLE_SHOT_LOG` +1 (r1), `!rerun` +1 (G-S91 above).
- Raw (not token) compare differed in one more item: G-S91's multi-line `outcomes.push`, re-indented only.

## Audit of all 66 scenarios
Method: a parser pass (`evidence/gh324-r2-audit.cjs`) over 66 scenarios and the trial helpers: every check site (1400, calls to checking helpers included) whose referenced values were recorded before a reset / open / detach / remove / Escape / modal close / plugin or pref toggle that precedes the check in source order. I then read the hits and the code around each non-obvious one. Output: `evidence/gh324-r2-audit-before.txt`, `-after.txt`. My first version missed assignments (`r = await ...`), which hid G-S342; fixed before the final pass.

Left after cleanup, and why:
| What | Where | Why it stays |
|---|---|---|
| Notices / page errors since a mark, after the closing cleanup | most scenarios | a log, not a page state |
| Note / registry checked after navigate-away, leaf close, plugin or adoption toggle, outside edit | G-S4, S6a-u, S6c, S6f, S7a/b, S14, S64 disable cases, S73 `leave` | that action IS the thing under test |
| `modalsLeft`, `a modal is left open`, `cleanup: ...` | G-S96, S99, S108, S112, S115, S97 | the check looks at the cleanup itself |
| final `problems.length === 0` assertion | all list scenarios | reuses the cell's picture |
| values judged after `gs342Trial` returns | G-S342 mouse and Space cells | its `finally` only removes page-side test hooks (and releases an already released write); nothing on screen changes |
| vacuity check on latencies | G-S59 | about timings |
| constants, selector strings, `mark()` values matched by the pass | several | not recorded state |

Not exhaustive by construction: the pass follows source order inside one function; a cleanup inside a helper it does not recognise, or a record kept in a page global and read after a cleanup, would not be flagged. I found none while reading.

## Limit that remains (needs your call if it matters)
`judge` runs on the finished record. In a multi-step trial, a value recorded at step 2 is judged after step N. Trials whose last step closes things: G-S83 form, G-S87, G-S91 (real click outside closes the preview). For them a wrong mid-trial VALUE still pictures a page without the preview. Unaffected: waits and throws inside the trial (picture at the moment), and the early `return rec` exits (judged right there, e.g. "the click closed the preview"). Closing this would mean checking at each step, which moves checks between steps, not just before the cleanup; not done.

## The bug fixed (`3aa7d9e2`)
r1 treated a failure text that repeats an earlier one as a re-report. A cell's `bad` text has no label, so two cells failing alike shared the first picture (`evidence/gh324-r2-p9-after-before-fix.log`, run at `25106aaa`: one `-FAIL.png` for two cells). Now a failure is reported again only when its text is WRAPPED, or repeated one level up (check -> one-cell list -> scenario list; a check repeating a scenario-list text is the one-entry final assertion). The retake-on-same-words rule of r1 is now part of this. Tests: the new one was red before the fix (2 pictures, 4 wanted).

## Break each rule once
20 breaks, each turned at least one test red (`evidence/gh324-r2-break-rules.log`), including the two new ones: "same words are always a re-report" (2 red), "judge throw not held back" (1 red).

## Proof in real Obsidian (same judged value broken in `f9aae276`'s harness and the new one; `evidence/`)
| n | Break | before (`-before-r2`) | after |
|---|---|---|---|
| 6 | G-S83 form lp typed text (+ rv wait) | host note, no preview | `6-after.png` hover preview + edit form; `6-after-2.png` UNCHANGED: host note, no preview (the trial itself closed it) |
| 7 | G-S115 (g) values | host note only | hover preview "Tracker", counter 6 |
| 8 | G-S96 block hover pane | preview and panes gone | edit form open over the hover preview and the second pane |
| 9 | G-S342 both two-pane cells | one pane | two panes, Ogre #2 both sides; `9-after.png` (rv) and `9-after-2.png` (lp) |
| 10 | G-S8 adoption on | note after the reset | `tall` scrolled to the tracker, Hero 15's turn taken |
| 11 | G-S83 stamina modal lp | host note, no preview | hover preview of the stamina note |

## Gates on `3aa7d9e2`
| Gate | Result | Log in `evidence/` |
|---|---|---|
| `npm run tsc` (incl. `tsc -p e2e`) | rc 0 | `gh324-r2-tsc.log` |
| `lint` | 0 errors, 1 warning | `gh324-r2-lint.log` |
| `lint:review` | 0 errors, 42 warnings | `gh324-r2-lintreview.log` |
| jest (fresh worktree, no shots cache) | 16436 passed, 2 skipped; 352 suites + 1 skipped | `gh324-r2-jest.log` |
| `--check-parts` | ok, 7 parts, 66 scenarios | `gh324-r2-parts.log` |
| build | `main.js` 39c8ccaa...a96978 (unchanged), `styles.css` 663a73e9...dd37 (the #356 value); same after lifecycle and e2e | `gh324-r2-sha.txt`, `-sha-after.txt` |
| full lifecycle (flock) | `done: 66/66 ok, 0 failed`, rc 0, 18:24:17 to 19:00:18, load 18.4 at start, 2.9 at end | `gh324-r2-lifecycle.log` |
| full e2e (flock) | `1049/1056 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, 113/113 specs, rc 0, 19:03:17 to 19:14:18 | `gh324-r2-e2e.log` |

## Green lifecycle: captures and outcomes
- 0 pictures taken (0 `shot-log` lines), no `temp dir kept`, TMPDIR left with only Node's compile cache.
- The `ok` lines of the 11 moved scenarios match round 1's green run at `f9aae276`: G-S77, S83, S87, S92, S96, S99, S115, S340, S342 identical; G-S8 and G-S91 identical except numbers. So the moved judging code ran in every cell.

## Not verified
- No CI run.
- A throwing judge in real Obsidian (jest on `judgeNow` only).
- Popouts; a hung real `captureScreenshot` (as r1).
- Shots, freeze, parity not run (D10). #356 changed `styles-source.css` and `visual-harness/entry.ts`, not this branch.

## dse-verify text that becomes wrong (owner's file)
As r1, with jest now +16 over the base (16437 / 1 with the shots cache inferred; 16436 / 2 measured fresh).

## Drive-by fixes
None.

## Follow-ups
- Mid-trial values in multi-step trials (the limit above).
- G-S1 leaves its modal open when it fails (r1, waiting for your decision).
