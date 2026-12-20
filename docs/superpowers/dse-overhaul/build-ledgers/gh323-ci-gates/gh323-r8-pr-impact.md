# gh323 r8 — would the nine open contributor PRs go red on the NEW gates?

**Executive summary** (r8 = nine PRs, r8b = #327 #328 #329; details below)
- 10 of 12 PRs fully green on the new gates on the first run. Two went red once, each in ONE `lifecycle-part` cell (plus the `lifecycle` aggregate): #315 part 7 G-S115 (g), #327 part 5 G-S83 (`form lp`, "the pointer never hits" the hover's Edit button). Both classified NOT the PR's fault; each single re-run of the job was green (#315 3.7 min, #327 6.5 min). Originals stay red.
- Freeze: 12 of 12 `freeze OK (320/320 ...)`; 0 `::warning::`, 0 unbaselined, 0 `FREEZE VIOLATED`. No PR moves a frozen print PNG.
- Totals (new gates, incl. aggregate): 112 job-runs, 4 red (2 cells + 2 aggregates). `shots-freeze` 12 runs, 0 red, 9.8 / 11.2 / 13.5 min (min / median / max). Cell-runs 86 (84 first-attempt + 2 re-runs), 2 red (2.3%), 3.5 / 6.0 / 7.8 min; per-cell numbers in "Stability samples (all 12 PRs)".
- Both reds happened on a cold Obsidian download (83 of the 86 cell-runs were cold: a probe branch starts with no cache); both re-runs were cache hits. Not discriminating (2 red in 83 cold cell-runs, 0 in 3 cache hits), but it is the one difference between original and re-run.
- No cherry-pick conflicts (one commit per PR; none touches `.github/`). Read-only token confirmed ("GITHUB_TOKEN Permissions: Contents: read, Metadata: read").
- Branches pushed (the owner deletes them): `gh323-probe-pr-313 -314 -315 -316 -318 -319 -320 -321 -322 -327 -328 -329`. Nothing else pushed; no PR touched.

## Setup

- Own clone: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/dse` (push URL set to ssh in that clone only; HTTPS push had no credential).
- Effort head confirmed unchanged: `origin/gh323-ci-gates` = `90442d73245b7d9f850d794207e15fe429569fc2` (the owner's PR #326 run 50561713181 is on the same sha).
- Per branch: effort head + `git cherry-pick <merge-base with origin/develop>..pr-<n>` (1 commit each, clean) + one probe commit editing only `.github/workflows/plugin-ci.yml`: `gh323-probe-pr-<n>` added to `on.push.branches`; top-level `permissions: contents: read`; `if: ${{ false }}` on `test` and `e2e` (skipped, as intended). `shots-freeze`, `lifecycle-part`, `lifecycle` untouched.
- Pushed in three batches of three (313/314/315, then 316/318/319, then 320/321/322).
- Job minutes = `started_at`..`completed_at` of the job from the Actions API (includes the runner setup). Events are `push`.

## Per-PR table

Cells are job minutes for `lifecycle-part (1..7)`; `R` = red. All `shots-freeze` lines read `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`; every cell's done line is `OBSIDIAN-LIFECYCLE done: N/N ok, 0 failed` with N = 21/16/9/4/7/4/3 (except #315 attempt 1 cell 7).

| PR | PR head | commits (on merge base) | files changed | probe run | `shots-freeze` (min) | cells 1 / 2 / 3 / 4 / 5 / 6 / 7 | `lifecycle` | slowest job |
|---|---|---|---|---|---|---|---|---|
| 313 | `c6de56b4` | 1 (on `fc741146`) | 1 test | 50562090851 | green 10.1 | 4.3 / 6.2 / 7.4 / 5.9 / 7.6 / 6.0 / 4.4 | green | 10.1 |
| 314 | `c48736b2` | 1 (`fc741146`) | 3 (initiative model + resolveRefs + test) | 50562091125 | green 13.3 | 4.5 / 6.1 / 7.4 / 5.9 / 7.4 / 6.0 / 4.9 | green | 13.3 |
| 315 | `07b5748c` | 1 (`fc741146`) | 9 (`main.ts`, `CompendiumSyncService.ts`, `CompendiumDestination.ts`, 2 docs, e2e spec, 3 tests) | 50562091053 (attempt 1; attempt 2 = re-run of cell 7 + aggregate) | green 13.4 | 4.2 / 6.2 / 7.4 / 5.7 / 7.5 / 6.2 / **4.5 R** (re-run 3.7 green) | **red** (re-run green, 0.1) | 13.4 |
| 316 | `3e2f196f` | 1 (`fc741146`) | 11 (stamina-bar, project model, unknownKeys, docs, e2e vault, tests) | 50563155374 | green 12.4 | 3.5 / 6.4 / 7.3 / 5.4 / 6.7 / 6.2 / 4.8 | green | 12.4 |
| 318 | `b18b5d85` | 1 (on current develop `230514d0`) | 6 (montage model, e2e spec+vault, 2 tests, README) | 50563155141 | green 13.5 | 4.2 / 6.3 / 7.4 / 6.0 / 7.7 / 6.3 / 4.5 | green | 13.5 |
| 319 | `ec77bf5e` | 1 (`fc741146`) | 7 (`hero/view.ts`, `stamina-bar/view.ts`, `RecoveriesStrip.ts`, `livePrefs.ts`, e2e spec, 2 tests) | 50563155072 | green 9.8 | 3.9 / 5.9 / 7.4 / 5.6 / 7.5 / 6.1 / 4.6 | green | 9.8 |
| 320 | `9dbbf8c8` | 1 (`fc741146`) | 3 (`stepper.ts`, e2e spec, test) | 50563795759 | green 11.4 | 4.1 / 6.2 / 7.1 / 6.1 / 7.3 / 6.0 / 4.7 | green | 11.4 |
| 321 | `04a0c9f8` | 1 (current develop) | 2 (`hero/model.ts` + test) | 50563795373 | green 10.9 | 4.4 / 6.1 / 7.8 / 6.0 / 7.6 / 6.2 / 4.7 | green | 10.9 |
| 322 | `26183ba6` | 1 (`fc741146`) | 3 (`pipeline.ts` + 2 tests) | 50563795091 | green 11.1 | 4.2 / 6.0 / 7.7 / 6.0 / 7.7 / 5.7 / 4.5 | green | 11.1 |

(Six PRs sit on merge base `fc741146`, eight develop commits behind; none of those eight touches their files, and the cherry-picks applied clean onto the effort head.)

Other in-run gates, read from the #313 `shots-freeze` log (same code path in all nine, none red): chrome host-leak OK, `host-copy pin OK` (Obsidian 1.15.1), button host-leak OK (165 kinds / 990 comparisons), modal host-leak OK (46 / 276), capture clip OK (152 + 42), plus input/table/list/inline/checkbox/prose host-leak OK. 0 `::warning::` lines in any of the nine `shots-freeze` logs.

## Evidence for the one red

**PR #315, run 50562091053 attempt 1, job `lifecycle-part (7)` (job id 156014748940), 4.5 min; `lifecycle` aggregate (156017209106) red as designed.**

FAIL line (verbatim, from `.../logs/pr315-run50562091053-a1-lifecycle-part-7-job156014748940.log`):

```
OBSIDIAN-LIFECYCLE G-S115 FAIL: (g) hover rv card top: values [5,5], want [6,5]; unexpected Notice ["Draw Steel Elements: a change to a block in gs115-g-src was not saved — the block changed on disk first."] -- passed: (a) hover rv card del-P-rename+end: nothing written, one Notice; (b) hover lp form del-P-rename+end: ... (h) embed rv card none: values [5,6], no Notice; (i) embed rv card del-P-rename+end: nothing written, one Notice
OBSIDIAN-LIFECYCLE done: 2/3 ok, 1 failed
```

G-S108 and G-S112 in the same cell passed (G-S112 CRLF hover cells a–h ok). Failure artifact `lifecycle-out-part7-1` downloaded (log + `G-S115-FAIL.png`; the PNG is taken after cleanup, so it shows a plain note, not the failing state; known as #324).

Classification: **not caused by the PR.**
- PR #315's whole diff (`git diff 90442d73 gh323-probe-pr-315`): `main.ts` (only the legacy-compendium modal's trash step: new `trashOld` callback + `folderIfUnchanged`), `src/data/CompendiumSyncService.ts` (+13), `src/model/CompendiumDestination.ts` (+5, one notice constant), two docs, one e2e spec, three tests. Nothing in the hover/embed save path, counter model, block-lock, or vault-modify handling that G-S115 (SC-621: a + / form Save in a hover or embed of part of a note) exercises.
- The cell is a cold-timing scenario: the plugin's own "changed on disk first" guard fired where the cell expected the + to land (case (g), outside edit on the TOP side, applied to the hovered counter).
- Re-run, once, only this job (`gh run rerun 50562091053 --job 156014748940`): attempt 2 `lifecycle-part (7)` green, `OBSIDIAN-LIFECYCLE done: 3/3 ok, 0 failed`, 3.7 min; `lifecycle` aggregate green. Original red is reported as red. It did not repeat, so no comparison against the effort head was required; for context, the effort head's own runs are green on part 7 (PR #326 runs 50555484638 attempts 1–3 per the ledger; 50561713181 attempt 3 part 7 green when I looked).
- Counted as one transient red in 64 cell-runs (1.6%) in this batch. G-S115's (g) cell had not been seen red before in the ledger's 21 + 3-attempt samples. One red is not enough to classify the cause beyond "timing, outside the PR"; the owner may want to treat it as a stability datapoint for part 7 on GitHub runners.

## Stability samples from the first nine PRs only (superseded by the all-12 section at the end)

- `shots-freeze`: 9 runs (first attempts), 0 red. Minutes min / median / max = 9.8 / 11.4 / 13.5. All 9: `freeze OK (320/320 ...)`.
- `lifecycle-part` cells: 64 cell-runs (63 first-attempt + the 1 re-run), 1 red (#315 cell 7, attempt 1). By cell, minutes min / median / max (runs): cell 1 3.5 / 4.2 / 4.5 (9); cell 2 5.9 / 6.2 / 6.4 (9); cell 3 7.1 / 7.4 / 7.8 (9); cell 4 5.4 / 5.9 / 6.1 (9); cell 5 6.7 / 7.5 / 7.7 (9); cell 6 5.7 / 6.1 / 6.3 (9); cell 7 3.7 / 4.5 / 4.9 (10, includes the re-run 3.7).
- `lifecycle` aggregate: 10 runs, 1 red (consequence of the red cell); 0.0–0.1 min.
- Total job-runs counted: 83 (shots-freeze 9 + cells 64 + aggregate 10); red 2 (one cell + its aggregate). `test` and `e2e` skipped by the probe commit (18 skipped, not counted). Wall-clock: first run created 00:56Z, last run finished 01:33Z (37 min for all nine, three batches, including queueing).


## Artifacts

- Scratch folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/`
  - clone `dse/`; scripts `r8-build-probe.sh`, `r8-poll.sh`, `r8-collect.py`
  - per-PR job rows `r8-rows-<n>.tsv` and all `r8-rows-all.tsv` (columns: PR, run, attempt, job, conclusion, minutes, job id, key log lines)
  - all job logs `logs/pr<n>-run<id>-a<attempt>-<job>-job<id>.log` (82 files); the red job: `logs/pr315-run50562091053-a1-lifecycle-part-7-job156014748940.log` (also `logs/pr315-job156014748940-part7.log`)
  - failure artifact `artifacts/pr315-run50562091053/lifecycle-out-part7-1/` (`lifecycle-part7.log`, `.../shots/G-S115-FAIL.png`)
- Run ids: 313 50562090851 · 314 50562091125 · 315 50562091053 · 316 50563155374 · 318 50563155141 · 319 50563155072 · 320 50563795759 · 321 50563795373 · 322 50563795091.
- Branch heads pushed: each = `90442d73` + the PR's cherry-picked commit + one probe commit (probe shas: 313 `f77690c3`, 314 `09ef3cf1`, 315 `925f9530`, 316 `a378a09f`, 318 `feaad1de`, 319 `caf0a7d6`, 320 `03ceb76a`, 321 `9ad70b78`, 322 `be53abe9`).

Drive-by fixes: none.

Follow-ups:
- Owner: delete the nine `gh323-probe-pr-*` branches.
- PRs #327, #328, #329 are open now (opened after the nine); not measured here.
- The G-S115 (g) cell is a possible timing flake on GitHub runners (1 red / 64 cell-runs, green on re-run); worth keeping in the stability count for part 7.
- `gh run view --log` / `gh run download` only work after the whole run completes; the job-log API (`gh api --allow-escape-sequences .../actions/jobs/<id>/logs`) works per finished job (used here).


## r8b — #327, #328, #329

Same method as r8. Checked with `gh pr view`: all three `baseRefName` develop, state OPEN, one commit each. Effort head re-confirmed `90442d73245b7d9f850d794207e15fe429569fc2`. All three sit on current develop `230514d0`; cherry-picks clean.

| PR | PR head | files changed | probe sha | probe run | `shots-freeze` (min) | cells 1 / 2 / 3 / 4 / 5 / 6 / 7 (min) | `lifecycle` |
|---|---|---|---|---|---|---|---|
| 327 | `a5b7dbf6` | 4 (`main.ts` migration/offer flow, e2e known-bugs spec, 2 tests) | `7f413f47` | 50565859970 | green 11.0 (`freeze OK 320/320`) | 4.3 / 6.1 / 7.2 / 6.0 / **7.4 R** (re-run 6.5 green) / 5.8 / 4.3 | **red** (re-run green) |
| 328 | `dde5d6df` | 5 (initiative `model.ts`, `resolveRefs.ts`, `EncounterData.ts`, doc, test) | `e49652e9` | 50565859906 | green 10.9 | 4.3 / 6.2 / 7.1 / 5.9 / 7.2 / 5.9 / 4.7 | green |
| 329 | `3cbf7622` | 7 (initiative `model.ts`, `view.ts`, `suggest-schema.yaml`, `EncounterData.ts`, doc, 2 tests) | `0c9ba9e3` | 50565860106 | green 13.3 | 4.4 / 6.4 / 7.6 / 6.1 / 7.0 / 6.2 / 4.5 | green |

#328 and #329 are green on every cell and freeze. All other in-run gates in the three `shots-freeze` logs: 0 `::warning::`, 0 unbaselined.

### Red: PR #327, run 50565859970 attempt 1, `lifecycle-part (5)` (job 156026524054, 7.4 min) + `lifecycle` (156028606157)

Part 5 ran G-S59, G-S49, G-S73, G-S77 ok, then G-S83 FAIL, then G-S87, G-S91 ok: `done: 6/7 ok, 1 failed`. FAIL line (full text in `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/r8-327-gs83-fail-line.txt`):

```
OBSIDIAN-LIFECYCLE G-S83 FAIL: form lp: error: the pointer never hits ((app.plugins.plugins['draw-steel-elements'].viewRegistry.liveEntries().filter((e) => e.host.sourcePath === "Lifecycle/gs83-src.md" && e.root.isConnected && e.root.closest('.hover-popover')))[0].root.querySelector('.dse-chrome button[data-dse-chrome-item="edit"], button[aria-label^="Edit "]')) at {"x":740,"y":320,"w":25.5,"h":24.15625} -- passed: form rv (real hover): ... ; stamina modal rv/lp ...; stamtext modal rv ...; conditions modal rv/lp (all ok)
```

The earlier G-S83 cells (form rv, stamina, stamtext, conditions) passed; only the `form lp` (Live Preview hover, real pointer on the Edit button of the hover popover) failed.

Artifact: `artifacts/pr327-run50565859970/lifecycle-out-part5-1/` (`lifecycle-part5.log`, `.../shots/G-S83-FAIL.png`; the PNG is the after-cleanup note, #324).

Classification: **not caused by the PR.** #327's diff is `main.ts` (migration: `offerMigration` returns `'nothing-to-move' | 'handled'`, so a Sync whose old files are all blocked goes on to sync), the sync known-bugs e2e spec, and two sync/migration tests. G-S83 drives a real mouse pointer at the hover popover's Edit/stamina/conditions controls; the failing step is a hit-test of a button in a hover popover. Nothing in the diff touches hover, chrome buttons, Live Preview or the pointer path. Re-run once (`gh run rerun 50565859970 --job 156026524054`): attempt 2 part 5 green, `7/7 ok, 0 failed`, 6.5 min, G-S83 ok; `lifecycle` aggregate green. It did not repeat. Not compared with the effort head (no repeat). Effort-head context: run 50561713181 attempt 3 had all seven cells green.

## Datapoint for the existing G-S115 (g) issue (from the #315 red, run 50562091053 attempt 1, job 156014748940)

- Runner image `ubuntu-24.04` 20261129.29.1; runner name `GitHub Actions 1000008200`; Obsidian pinned 1.15.1/1.15.1, **cold download** (`downloaded now`), display :160, 3 scenarios.
- Timeline (UTC, from the log): job start 00:57:39; step "Lifecycle scenarios, part 7" 00:58:40 (download 3 s, asar 00:58:44); `start:` line 00:58:47; G-S108 ok 00:59:49 (62 s); G-S112 ok 01:00:58 (69 s); **G-S115 FAIL 01:02:04 (66 s after G-S112, 197 s after `start`)**; `done: 2/3 ok, 1 failed` 01:02:06; step end 01:02:06, job end 01:02:08 (job 4.5 min).
- Compare the green re-run (attempt 2, cache hit): `start` 01:12:30; G-S108 ok 01:13:30 (60 s); G-S112 ok 01:14:39 (69 s); G-S115 ok 01:15:45 (66 s); `done: 3/3 ok` 01:15:47. So the red scenario ran as long as the green one (66 s each); it did not time out, it asserted.
- Cell (g) message in full, verbatim:
  `G-S115 FAIL: (g) hover rv card top: values [5,5], want [6,5]; unexpected Notice ["Draw Steel Elements: a change to a block in gs115-g-src was not saved — the block changed on disk first."]`
  followed by the passing cells: (a) hover rv card del-P-rename+end: nothing written, one Notice; (b) hover lp form del-P-rename+end: nothing written, one Notice; (c) embed rv card del-P-rename+end: nothing written, one Notice; (d) embed lp form del-P-rename+end: nothing written, one Notice; (e) hover rv card del-low-keepmark+top: nothing written, one Notice; (f) embed rv form del-low-keepmark+top: nothing written, one Notice; (h) embed rv card none: values [5,6], no Notice; (i) embed rv card del-P-rename+top: nothing written, one Notice. Shot: `G-S115-FAIL.png` (after cleanup, #324). No load average is in the log; the log only has the above timings.
- Files: log `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/logs/pr315-run50562091053-a1-lifecycle-part-7-job156014748940.log`; full line `.../r8-315-gs115-fail-line.txt`; re-run log `.../logs/pr315-run50562091053-a2-lifecycle-part-7-job156019041436.log`.

## Stability samples (all 12 PRs; new jobs; first attempts + the 4 job re-runs counted as extra runs)

- `shots-freeze`: 12 runs, 0 red; min / median / max = 9.8 / 11.2 / 13.5 min.
- `lifecycle-part` cells: 86 cell-runs (84 first-attempt + 2 re-runs), 2 red, overall 3.5 / 6.0 / 7.8 min. Per cell (runs; min / median / max): 1 (12; 3.5 / 4.2 / 4.5), 2 (12; 5.9 / 6.2 / 6.4), 3 (12; 7.1 / 7.4 / 7.8), 4 (12; 5.4 / 6.0 / 6.1), 5 (13; 6.5 / 7.4 / 7.7), 6 (12; 5.7 / 6.0 / 6.3), 7 (13; 3.7 / 4.5 / 4.9).
- `lifecycle` aggregate: 14 runs, 2 red (the consequences of the two red cells), 0.0–0.1 min.
- Job-runs total 112 (12 + 86 + 14), red 4. Which scenarios were red: G-S115 (g) once (#315), G-S83 `form lp` once (#327). Both cells' scenarios passed in the other 11/12 PR runs and in both re-runs.
- Cache state of the 86 distinct cell-runs: 83 started with `downloaded now`, 3 with `cache hit` (the two re-runs, and #319 cell 2 on its first attempt, which was green). Both original reds were `downloaded now`. (The 98 cell log files include 12 carried-over duplicates from the re-run attempts.)
- Wall-clock: r8b runs created ~01:35Z, last finished ~01:56Z including the part-5 re-run.

Extra artifacts (r8b): `r8-rows-327.tsv`, `r8-rows-328.tsv`, `r8-rows-329.tsv`, `r8-327-gs83-fail-line.txt`, `r8-315-gs115-fail-line.txt`, `r8-rows-all.tsv` (now 12 PRs), logs under `logs/`, artifact `artifacts/pr327-run50565859970/`; all in `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r8-prs/`. Run ids: 327 50565859970, 328 50565859906, 329 50565860106.

Drive-by fixes (r8b): none. Follow-ups (r8b): owner deletes `gh323-probe-pr-327`, `-328`, `-329` too. Two different scenarios have now each gone red once on first attempt, both on a cold-download cell and both green on a cache-hit re-run; worth watching in the owner's own stability runs (part 5 G-S83 `form lp`, part 7 G-S115 (g)). The earlier follow-up bullet about #327–#329 being unprobed is now resolved.
