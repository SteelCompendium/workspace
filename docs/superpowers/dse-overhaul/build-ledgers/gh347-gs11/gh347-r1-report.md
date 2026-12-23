# gh347 r1 report (implementer)

## Executive summary
- DONE. Cause proven, harness-only for #347: the note is stamped before the sidebar leaf / panel exists. Forced old-harness red N of N with the issue's message; cascade = the same four FAIL lines as run 51180180602.
- Fix `d883730a` on `gh347-gs11` (rebased on develop `c764bc5b`, one file, +15). Same levers on it: all green; forced G-S11 failure reds only G-S11 (old: all four).
- Natural (undelayed) reproduction: 0/10 locally; 1 red of 10 on GitHub with only the 1 ms poll (cell old-L0-c10, same TypeError, sidebar just opening in the shot).
- GitHub run 51343713861: new 40/40, new-L1 5/5, new-L0 10/10 green; old-L1 0/5, old-L0 9/10. New arm: 0 first-look misses in 200 pins, so it shows no new flake, not the fix.
- Product finding (not #347): two pins in one tick while `setViewState` is pending make two `dse-sidebar` leaves.
- Gates: check-parts ok (7/64), tsc ok, eslint 0 errors (file is eslint-ignored), clean part 2 16/16 (304 s, host lock).

## Stage 1: old harness (develop 63ec9cfb) plus scratch instrumentation

Levers are env-gated in one instrumented copy per harness (diffs: `gh347-levers-old.diff`, `gh347-levers-old-spin.diff`; one diff per harness, not one per lever):
L0 `GH347_POLL=1` (anchor-stamp disk poll of G-S10/11/12 only), L1 `GH347_HOLD_SVS=500`, L2 `GH347_HOLD_REVEAL=500`, LC `GH347_HOLD_SVS=500 GH347_HOLD_SVS_COUNT=1`,
LC' `GH347_THROW=1`, P `GH347_PROBE=same|diff --only=GH347-P`, measure `GH347_MEASURE=1`, spin `GH347_SPIN=1`.

| arm | runs | red | message |
|---|---|---|---|
| L0 G-S11 (1 ms poll, no delay) | 10 | 0 | none |
| L1 G-S11 / G-S10 / G-S12 | 10 / 5 / 5 | 10 / 5 / 5 | `page eval failed: TypeError: Cannot read properties of undefined (reading 'view')` every time |
| L2 G-S10 / G-S11 | 5 / 5 | 5 / 5 | `the panel holds [] but disk has anchor "d5b05a"` |
| L2 G-S12 | 5 | 0 | G-S12's first read is inside a `waitFor` that tolerates a leaf with no panel |
| LC (G-S11,12,33,40; first pin held) | 5 | 5 (4/4 scenarios FAIL each) | G-S11 TypeError; G-S12 sidebar-write timeout (twins stamped `d5b05a`); G-S33 `holds ["d5b05a","d5b05a","d5b05a"]`; G-S40 `panel caught up` timeout |
| same set, no lever | 1 | 0 | 4/4 ok |

The four LC lines equal the four FAIL lines of GitHub run 51180180602 (cell p2-c7, read from the run log).

**Why L0 is green (measured).** Windows (30 pins, 6 sessions, `gh347-stage1-windows.txt`), ms after node first reads the stamp: view constructed min -2 / median 1 / max 4;
first panel min 6 / median 10 / max 24 (first pin of a session: 7 / 11 / 24, n=6; later: 6 / 10 / 21, n=24); CDP round trip median 0.86.
But an eval does not get to see that window: spin diagnostic (evals back to back after the command, 25 pins) found 0 evals answering "stamp on disk, no leaf" or "leaf, no panel";
the eval sent around the stamp returns only once the panel exists (5.5 to 19.4 ms later). The renderer answers no inspector message between the stamp and the panel
except in a gap too narrow to hit (consistent with 1 red in about 120 reads on GitHub; not reproduced without a delay).

**Product probe P** (command fired twice in one tick, sidebar closed; 3 runs per variant, identical within a variant; no Notice, no page error in any):
| variant | no delay | setViewState held 500 ms |
|---|---|---|
| same block twice | 1 leaf, 1 panel, one anchor line | **2 `dse-sidebar` leaves** (1 hidden), each with a panel of the same block; one anchor line |
| two different blocks | 1 leaf, 2 panels, both stamped | **2 `dse-sidebar` leaves** (1 hidden), 1 panel each; both stamped |

Natural window for a real user (measure arm): command to the sidebar view existing 2 to 8 ms (median 3), command to first panel 9 to 29 ms (median 12), idle-to-loaded desktop (load 4.5 to 19).
So `openSidebarView` is not re-entrant while `setViewState` is pending (product, latent); it is not #347's failure.

## Stage 2: the fix, commit `d883730a`

`t.sidebarPanel(label)` waits for `(...getLeavesOfType('dse-sidebar')[0]?.view?.panels?.length ?? 0) > 0`, called inside the `try`, right after each `waitDisk(..., 'the anchor stamp')` (G-S10, G-S11, G-S12 twice).
`view.panels`, not `getState().panels`: Obsidian 1.15.1's DeferredView `getState()` returns the stored state (read from the asar), so it can name panels that are not mounted; only a loaded `DseSidebarView` has `panels`.
Runner `catch`: after the screenshot and the FAIL line, detach every `dse-sidebar` leaf inside its own try/catch. No assertion, sleep, poll or timeout changed.
Other `[0].view` reads: G-S33 (first read is `?.`-guarded inside a wait for the mounted counter, later reads follow it) and `formKit.pinToSidebar` (waits with `?.`) left as they are.

| arm (new harness) | runs | red |
|---|---|---|
| L0 G-S11 | 10 | 0 |
| L1 G-S11 / G-S10 / G-S12 | 10 / 5 / 5 | 0 / 0 / 0 |
| L2 G-S10 / G-S11 / G-S12 | 5 / 5 / 5 | 0 / 0 / 0 |
| LC' forced throw in G-S11 (G-S11,12,33,40) | 5 | 5, only G-S11 (3/4 ok each) |
| LC' same throw, OLD harness | 2 | 2, all four FAIL (0/4 ok each) |

Gates on `d883730a`: `--check-parts` ok (7 parts, 64 scenarios); `npm run tsc` exit 0; `npx eslint` and `-c eslint.review.config.mjs` on the file exit 0 (the review config ignores the file: 1 "File ignored" warning);
`flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle -- --part=2/7`: 16/16 ok, 0 failed, 304 s.

## Stage 3: GitHub sample

Branch `gh347-probe-1` = `d883730a` + probe commit `d59100ea` (workflow + two instrumented harness copies). Run `51343713861`, 70 cells, pushed once, nothing re-run. Branch NOT deleted. Full tally: `gh347-tally.txt` (script `tally347.py`, job list `gh347-jobs.json`).

| arm | green / red | notes |
|---|---|---|
| new (part 2, 16 scenarios) x40 | 40 / 0 (640/640 scenarios) | 200 helper pins, 0 first-look misses |
| old-L1 G-S11 x5 | 0 / 5 | all `TypeError: Cannot read properties of undefined (reading 'view')` |
| new-L1 G-S11 x5 | 5 / 0 | 10/10 pins missed on first look (no leaf), there after 412 to 490 ms |
| old-L0 G-S11 x10 | 9 / 1 | c10: `G-S11 FAIL: page eval failed: TypeError: Cannot read properties of undefined (reading 'view')` |
| new-L0 G-S11 x10 | 10 / 0 | 20 pins, 0 first-look misses |

Windows on GitHub (page side: stamp's `vault.process` resolved -> view constructed / first panel; new arm, 280 pins): view 0 / 1 / 3 ms, panel 4 / 7 / 12 ms (min / median / max); old-L0 and new-L0 similar. This is a different start point from the local node-read measure.
In old-L0-c10 no "stamp resolved" record existed yet when the cell collected its windows, one eval after the failed read: the read landed between the file being readable on disk and `vault.process` resolving.
"First look" is one round trip after the stamp is seen (the old read's position in G-S10/11; in G-S12 the old read came one round trip later).

Can rule out / cannot: 40 green part-2 cells with the fix show no new failure (95% upper bound about 7.5% per cell); they cannot show the fix works, since no pin was ever early there. old-L0 1/10 against new-L0 0/10 is too small to compare rates. The proof is the forced levers.

## Drive-by fixes
None.

## Follow-ups
- Product: `openSidebarView` (`src/framework/sidebar/registration.ts`) is not re-entrant while `setViewState` is pending: a second pin then creates a second `dse-sidebar` leaf (probe P table above). Natural window: command to view 2 to 8 ms locally.
- Docs round: `.repo-docs/ci-cd.md:79` and `:89` and `.repo-docs/troubleshooting.md:100` and `:114` still describe G-S11 as open under #347.
- develop moved during the round: `c764bc5b chore(release): prepare 7.0.5` (version files and CHANGELOG); the branch is rebased on it.

## Files (all under `.superpowers/sdd/gh347-gs11/`)
`gh347-levers-{old,old-spin,new,gh-old,gh-new}.diff`, `gh347-stage1-windows.txt`, `gh347-tally.txt`, `tally347.py`, `gh347-jobs.json`, `gh347-probe.yml`, `gh347-logs/{local,github}/` (incl. `github/old-L0-c10-G-S11-FAIL.png`).
