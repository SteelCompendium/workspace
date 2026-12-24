# gh339 r3: fix round

## Executive summary
- Status: DONE. Final head `ceb80e08` on develop `1ca93051`. Not pushed; worktree clean.
- MEDIUM-1, LOW-1, LOW-2, the two docs clauses and the declined-offer test are in.
- Final head: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15913 passed / 2 skipped.
- Final head full e2e: `1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`.
- Lifecycle: 65/65 on `e1114099`; part 2 16/16 on `6b46a9f1` (production build of `6b46a9f1` and `ceb80e08` byte-identical).
- One full e2e run was red: on `6b46a9f1`, 1028/1038, 3 failed (INIT-W10, POOL-C08, POOL-E06). All 9 single runs of them on `ceb80e08` passed.

## Shas
| commit | on `76b5d63a` | on `480d0381` | on `1ca93051` (final) |
|---|---|---|---|
| fix (r1) | `5e0ace54` | `68c0f687` | `1c1b8e9b` |
| docs (r1) | `beefde5c` | `d0dc40a8` | `211bae6b` |
| fix (r3) | `1075b64b` | `943881a4` | `ca9d00d2` |
| docs (r3) | `e1114099` | `6b46a9f1` | `49c96610` |
| declined-offer test | | | `ceb80e08` |

Both rebases had no conflicts.

## Changes (r3)
- `src/data/CompendiumMigration.ts`: the links text is two paragraphs; the backup-copy sentence only when `backedUp.length > 0`; new `MigrationReport.continuesStoppedRun`, read from the stored state before the run sets `incomplete`; the "earlier run stopped" paragraph before "Stopped early". `linksSentence` and the window text unchanged.
- Docs: `migrating-to-7.md` ("every file that run moved", plus the two-notes sentence), `getting-started.md`, `compendium-sync.md`. The migrating-page links were already there.
- Tests: engine exact-text cases; `continuesStoppedRun: false` added to three report fixtures; SYNC-L04 gained a Markdown-style link that is fixed as the note says and then resolves to the moved file; `expectLinksOffNote` asserts the new sentences. No new ids or pairs.
- `CHANGELOG.md` not changed in r3.

## Red before
- r3 tests against unfixed source (on `beefde5c`): 10 failed, 79 passed, 89 total (`red.log`).
- Declined-offer test with line 599 mutated to `(stored.incomplete || stored.declined)`: 1 failed, 89 passed, 90 total (`mut-red.log`); reverted: 90/90 (`mut-green.log`).

## Gate runs, all of them
| gate | sha | result | log |
|---|---|---|---|
| tsc / lint / lint:review | `e1114099` | 0 exit; 0 errors 1 warning; 0 errors 42 warnings | `tsc.log`, `lint.log`, `lintr.log` |
| jest | `e1114099` | 15868 passed, 2 skipped (346 suites + 1 skipped) | `jest.log` |
| e2e SYNC-L01..L04 | `e1114099` + temporary note capture | 4/4 ok | `e2e-l.log` |
| e2e SYNC-L02 body replaced by stop+finish capture | `e1114099` + temporary spec | 1/1 ok | `e2e-cont.log` |
| full e2e | `e1114099` | 1027/1034 ok, 0 failed, 7 known-bug, 564/564 | `e2e-full.log` |
| lifecycle parts 1..7 | `e1114099` | 21, 16, 9, 4, 7, 4, 4 = 65/65, 0 failed | `lc1.log`..`lc7.log` |
| tsc / lint / lint:review | `6b46a9f1` | same as above | `rb-tsc.log`, `rb-lint.log`, `rb-lintr.log` |
| jest | `6b46a9f1` | 15912 passed, 2 skipped (347 suites + 1 skipped) | `rb-jest.log` |
| full e2e (RED) | `6b46a9f1` | 1028/1038 ok, **3 failed**, 7 known-bug, 564/564; observed load up to 50 | `rb-e2e.log` |
| lifecycle part 2 | `6b46a9f1` | 16/16, 0 failed | `rb-lc2.log` |
| tsc / lint / lint:review | `ceb80e08` | same as above | `fin-tsc.log`, `fin-lint.log`, `fin-lintr.log` |
| jest | `ceb80e08` | 15913 passed, 2 skipped (347 suites + 1 skipped) | `fin-jest.log` |
| INIT-W10, POOL-C08, POOL-E06 alone, 3 each | `ceb80e08` | 9/9 ok; load at start 5.6 to 9.5 | `alone-<id>-<n>.log` |
| full e2e | `ceb80e08` | **1031/1038 ok, 0 failed, 7 known-bug, 564/564**; load at start 3.31 | `fin-e2e.log` |

jest count: 15886 at `480d0381` + 26 (r1 18, r3 8) = 15912; + 1 declined-offer test = 15913.

## Build hashes (`npm run build`), identical at `6b46a9f1` and `ceb80e08`
- `main.js` `226bc0f8cf0d0f181f4361d4d2f5ee9f27b86f4e2536c80ebee7d24b4e7c08c4`
- `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`

Built files removed afterwards. e2e and lifecycle use `build-no-check`; the comparison is of the production build.

## The three failures on `6b46a9f1` (observations only)
- INIT-W10: `outside-edit-window.e2e.ts:212`, `noticeCount()` expected 1, got 0. `events.json` records one Notice ("The note changed outside, so this window closed without saving"), five note modifications, no errors. Note diff: only malice 3 -> 8.
- POOL-C08: `pool-conditions.e2e.ts:77`, the first `conditionNames()` after clicking the second "On Fire" returned `[]` instead of three names. Note diff: that click's write landed (one `on-fire` removed, the rest kept). One modification, no Notice, no errors. `modals.html` is empty and the screenshot shows no window open.
- POOL-E06: WebDriver "stale element reference" in `execute/sync`, no spec line in the trace. Note diff: `selectedInstanceKey: 1-1` under Wolves (the second title lookup's cell click landed). One modification, no Notice, no errors. `modals.html` is empty; screenshot shows no window, "Dire Wolf #1" selected with its tooltip.
- AUTH-G16, INIT-W09 and INIT-W10 had failed in r1's first full run; POOL-C08 and POOL-E06 had not failed before in my runs.
- Bundles copied to the scratch folder under `bundles/{INIT-W10,POOL-C08,POOL-E06}/`.

## Artifacts
- Ledger dir `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh339-migration-report-links/`: `gh339-r3-note-off.md`, `gh339-r3-note-continued.md` (real Obsidian, taken at `e1114099`).
- Logs, `.sha`, `.start`/`.end` and exit files: `/tmp/claude-1000/s/281410877227/scratchpad/gh339-r3-fix-m4x9/`.

## Seen in the real continuing note
- "Left in place — no 7.0.0 counterpart — 5" lists the 4 files the first run moved, beside the user's own note. This is the older behaviour already ruled to a GitHub issue.

## Not verified
- Full lifecycle beyond part 2 on any sha after `e1114099` (per instruction). Full e2e on `e1114099`'s successors only at `6b46a9f1` (red) and `ceb80e08` (clean).
- Shots, freeze, parity, CI.
- How the note renders in Reading view; an unreadable setting in real Obsidian.
- The cause of any e2e failure.

## Drive-by fixes:
None.

## Follow-ups:
- POOL-C08 and POOL-E06 failed once under load (see above); not touched.
- INIT-W10 failed again under load (also in r1).
