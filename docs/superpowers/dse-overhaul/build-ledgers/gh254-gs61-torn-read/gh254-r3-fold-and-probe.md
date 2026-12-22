# gh254 r3 - fold into the fix, then the GitHub probe (implementer)

**Executive summary**
1. Fold committed: `4ecad2ad61fc2149d05b8dc2c5d1b28eb2d53ca0` on `gh254-gs61` (on `fffad471`, on `5eca7d82`; not pushed to that branch; G-S61 block only). Bundle unchanged (main.js `9485a85e...`, styles.css `0e8d6e3c...`).
2. Local: W4, green, X1, X2, X5, X6, T0, W1, W2, W3 as expected; T fails 9/9, but all by torn-run text (r1b: 4 torn-run + 5 counted-stale), inside the ledger's ruled T verdict. Gates clean, part 4/7 4/4.
3. GitHub run 51101279542 (attempt 1, sha `9812cebf`, success): 60 copies, **60 green, 0 red**; G-S61 ok 60/60.
4. **Old-rule reds: 8 of 60 copies** (9 cell-runs, A = 3..18; longest write 301 ms): the old rule would have failed them.
5. 540 cell-runs, 17 with torn frames, 70 torn frames, **all 70 explained** by a write in flight, U = 0, missed 0, read failures 0.
6. w-control: old 3/3 red by the torn-run rule only (9 phases each, N=24-25); new 3/3 green.
7. P(0 red in 60 | 2/31) = 0.018; 95 % upper bound on the remaining red rate = 4.9 %.
8. Note: `origin/develop` moved to `e0e7b92d` during the round (`obsidian-lifecycle.mjs` unchanged there). Probe branch `gh254-probe-1` left on origin.

## Part A - the fold

- `R.finish` records `R.unsettled = R.inFlight` instead of returning silently; `recStop` returns `unsettled` and `wErr`.
- `wrongCards`: two new texts beside the two #254 texts. Order: readErr, **wErr** ("the recorder's write wrapper failed (...), so its reference may be wrong"), missed, noWrite, **unsettled** ("a write of the note was still in flight when the recorder stopped, so its final check did not run"), then the unchanged ones.
- Recorder comment: the tear waits in `open(O_TRUNC)` on the previous write's write-back; a busy main thread only adds frames. No threshold, cap, sleep, retry or shared helper changed.
- W4 fault: a scratch copy of the probe harness with one replacement in `recStop`: `if (R.finish) R.finish();` -> `R.inFlight++; if (R.finish) R.finish();`.
- The `wErr` text has **no on-demand control** (none was asked for; it was not exercised).

### Local controls (pinned 1.15.1, `--only=G-S61`, one run each, head `4ecad2ad`)

| id | env | verdict | load at start |
|---|---|---|---|
| W4 | fault above | FAIL all 9 phases by the unsettled text | 16.4 |
| green | none | PASS | 8.7 |
| X1 | SC557_DOC_DELAY_MS=600 | PASS, catching up 36-37 frames / 600-617 ms, counted 0 | 12.4 |
| X2 | SC557_DOC_DELAY_MS=1500 | FAIL 9 by the cap (90-91 frames) | 11.0 |
| X5 | SC557_INJ=2:7:400 | FAIL 8 by counted-stale (8-25); (j3) passes | 2.8 |
| X6 | SC557_BADREAD=1 + INJ | FAIL 9 by read failure | 1.6 |
| T | SC557_BADREAD=torn + INJ | FAIL 9/9, **all torn-run** N=124-175 | 1.1 |
| T0 | SC557_BADREAD=torn | FAIL 9/9 torn-run N=123-177 | 1.0 |
| W1 | GH254_WRITE_GAP_MS=200 | PASS, 24-39 torn per cell, all explained | 19.4 |
| W2 | gap 200 + INJ | FAIL 8 by counted-stale, samples judged `/write` | 2.2 |
| W3 | GH254_BYPASS=1 | FAIL 9 as missed write (101-103 reads; (b) 20) | 2.2 |

**T against r1b's table.** Same phase verdict (9/9 FAIL), different text in (c), (d), (f), (i), (j1): torn-run, not counted-stale. In this run no torn frame fell inside a write (explained 0 in every cell; longest write 1 ms, load 1), so the stale check never ran. r1b's 5 counted-stale phases needed a frame to land inside a write, which is timing. The ledger's ruled T text ("by torn-run or by counted-stale") covers both. Nothing tuned. The fold does not touch the per-frame path. The probe had already been pushed when this run finished.

### Gates
- tsc: rc 0, no output. lint: 0 errors / 1 warning. lint:review: 0 errors / 42 warnings. `--check-parts`: `7 parts, 64 scenarios, each in exactly one part`.
- `--part=4/7`: `done: 4/4 ok, 0 failed`; load 33.2 at start, 17.4 at end.

## Part B - GitHub

- Branch `gh254-probe-1`: `4ecad2ad` + revert `a62ecb51` (of `26f9e1fa`) + probe-only `9812cebf`. Base `5eca7d82`.
- Run: https://github.com/SteelCompendium/draw-steel-elements/actions/runs/51101279542 , attempt 1, conclusion `success`, one batch. Jobs: prime 1, `lifecycle-part (4, 1..60)`, `w-control` 6, aggregate `lifecycle`.
- Part copies: job minutes median 5.3, max 5.6. Run created 15:51:29Z, done 16:41:12Z (about 50 min, queued behind other runs).
- Workflow diff: `gh254-r3-probe-workflow.diff`. The other probe-only files (assert script, patch copy, old harness) are on the branch under `visual-harness/probe-gh254/`.

### Result

| | |
|---|---|
| copies run / green / red | 60 / 60 / 0 |
| G-S61 ok / FAIL | 60 / 0 (9 cells each, 540 cell-runs) |
| copies the old rule would have failed (a cell with A >= 3) | 8 |
| cell-runs with T > 0 / E = T / U > 0 | 17 / 17 / 0 |
| torn frames / explained | 70 / 70 |
| A over torn cell-runs | 1:5, 2:3, 3:2, 4:3, 5:1, 8:1, 10:1, 18:1 |
| longest write M per cell, median / p90 / max | 1 / 1 / 301 ms |
| missed > 0, "saw no write", failed-in > 0, still in flight, wrapper failed | none |
| max catching up / counted / pending | 300 ms (cap 1000) / 0 / 0 |

Old-rule red cells (all green under the new recorder, counted 0):

| copy | cell | T | E | U | A | M ms | catching up fr/ms |
|---|---|---|---|---|---|---|---|
| 25 | c | 18 | 18 | 0 | 18 | 301 | 18/300 |
| 34 | b | 4 | 4 | 0 | 4 | 74 | 0/0 |
| 35 | j1 | 3 | 3 | 0 | 3 | 53 | 3/50 |
| 38 | b | 3 | 3 | 0 | 3 | 53 | 0/0 |
| 41 | a | 10 | 10 | 0 | 10 | 170 | 0/0 |
| 48 | b | 5 | 5 | 0 | 5 | 82 | 5/83 |
| 48 | c | 4 | 4 | 0 | 4 | 69 | 4/67 |
| 50 | j3 | 4 | 4 | 0 | 4 | 60 | 0/0 |
| 51 | d | 8 | 8 | 0 | 8 | 134 | 0/0 |

w-control:
- old (`5eca7d82` recorder + 200 ms gap) x3: each red by the torn-run text only, 9 phases; N = [24,24,24,24,25,24,24,24,24], [25,24,24,24,24,24,24,24,24], [24 x 9].
- new x3: green. From one log, per cell T/E/A/M: 25/25/25/201, 37/37/24/201, 24/24/24/201 (x7); U = 0.

### What this shows and does not show
- Shown: on runners, tears of 3 or more frames happen in the unmodified product (8 of 60 copies), each with a write of the note in flight for all its torn frames, and the new recorder judged those frames and passed.
- The "old rule" number is the new recorder's own any-kind torn run (`A`), not a second run of the old recorder. The old recorder itself went red on runners only under the injected gap (w-control).
- 8/60 is higher than the earlier 2/31; why was not examined. 0 red in 60 is one sha and one time window.

## Evidence (all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/`)
- Local: `gh254-r3-{W4,green,X1,X2,X5,X6,T,T0,W1,W2,W3}.log`, `gh254-r3-gate-{tsc,lint,lintreview,parts,part4}.log`
- GitHub: `gh254-r3-runner-logs.tar.gz` (67 job logs + jobs.json), `gh254-r3-probe-jobs.json`, `gh254-r3-probe.tsv`, `gh254-r3-probe-parse.py`, `gh254-r3-probe-summary.txt`, `gh254-r3-probe-workflow.diff`

## Drive-by fixes
None.

## Follow-ups
- The `wErr` failure text has no standing control.
- The standing T verdict text should stay "by torn-run or by counted-stale": which one a phase gets depends on write timing.
- `develop` is now `e0e7b92d`; rebase before landing.
- Delete `gh254-probe-1` when no further batch is wanted.
