# SC-653 r5 — scoped re-review of the r4 delta

**Executive summary**
- **Verdict: LAND-READY.** dse `78cdd364` on develop `c4e67a05` (still `origin/develop`); superproject `5922be23` on `47c9f4c9`. 0 CRITICAL, 0 HIGH, 0 MEDIUM, 0 LOW, 4 INFO.
- Rebase fidelity: `range-diff` shows the r2 fix and test commits as `=` (byte-identical patches). Only the docs commit changed, by conflict resolution. The docs keep SC-419's structure and carry SC-653's behaviour; no "always recoverable", no "downloaded by an older version".
- R1: both r3 probes now refuse with the Notice and trash and sync nothing; with nothing changed the click still trashes. Removing the re-check turns 3 jest tests red, and each clause has its own red test except the rename clause (INFO-1).
- R2: mutant M4 (`>=` → `>`) turns SYNC-E18 red in e2e (measured here). R3: the fake renames the FOLDER (`.trash/DS Compendium 2`), and the trash-twice test goes red if the suffixing is removed. R8: the comment reads 3092/3093.
- Gates measured here: tsc 0, lint 0, jest `1 skipped, 15220 passed, 15221 total`, e2e `--element=sync` `106/113 ok, 0 failed, 7 known-bug`.
- The implementer's full runs are backed by logs, run after the final commit under one flock hold. The e2e build contains the R1 Notice. Lines: e2e `978/994 ok, 0 failed, 16 known-bug, 553/553`; lifecycle 63/64 (G-S112 only); shots 636; freeze 280/280; parity 0/0/24. I did not re-run them.

## 1. Rebase fidelity

- `git range-diff 1c7e9c73..23c6b88b c4e67a05..1052905e` (`range-diff.txt`): `4158cce8 = 894146ae`, `d7966e71 = ffef81f0`, `23c6b88b ! 1052905e` (docs only).
- `docs/compendium-sync.md` on head:
  - The SC-419 info box now says removals are only unmodified compendium files and follow *Deleted files*.
  - "Sync, and check for updates" carries the per-file-removal wording.
  - "First sync into an existing folder" lists both windows plus the no-files sentence.
  - "Changing the Destination folder" says **Sync into** (or **Keep everything**).
  - `"&lt;folder&gt;"` is escaped so MkDocs does not eat it.
- `docs/migrating-to-7.md` "If you keep an old compendium folder instead" describes both windows.
- `git grep` over head `docs/`, `README.md` and `CHANGELOG.md`: no "always recoverable" about the sync (the one hit, `CHANGELOG.md:1060`, is the migration backup folder and is correct), no "downloaded by an older version", no "Anything else" window bullet.
- Superproject bullet `5922be23` is identical to `92e109c2`.

## 2. R1 (TOCTOU) — `main.ts:867-880` (check at `:873-880`), `FOLDER_CHANGED_NOTICE` `src/model/CompendiumDestination.ts:86-91` (const at `:89`)

Probe `zzR5Probe` (scratch archive of `78cdd364`, deleted after; `r5-probe-toctou.log`):

| Case | trash calls | sync calls | Notice |
|---|---|---|---|
| P1 200 notes arrive while open | none | 0 | FOLDER_CHANGED |
| P2 folder renamed while open | none | 0 | FOLDER_CHANGED |
| C1 control, nothing changed | `DS Compendium`, system false | 1 | none |
| C2 window opened with 3 other files, nothing changed | trashed | 1 | none |
| C3 one other file removed, another added (same count) | trashed | 1 | none (INFO-2) |
| P3 nested `Notes/DS Compendium`, nothing changed | `Notes/DS Compendium` only | 1 | none |

The busy lock is free afterwards in every case.

Mutants (8 SC-653 suites; unmutated 449/449 passed, twice):

| Mutant | Red |
|---|---|
| R1-noRecheck (`if (false)`) | 3: files arrive, renamed, lost files |
| R1-noLooksClause | 1: lost files |
| R1-noCountClause | 1: files arrive |
| R1-noRenameClause (`root.path !== now.path`) | 0 on a clean re-run (INFO-1). The first run showed 1 red, which was the SC-699 `test.failing` marker passing unexpectedly — a flake (INFO-3) |

## 3. R2 — `e2e/specs/sync/legacy-window.e2e.ts:300-324` (SYNC-E18)

- Unmutated: SYNC-E18 ok in the sync element run.
- M4 (`>=` → `>`) in the scratch archive: `SYNC-E18 FAIL: timed out waiting for the window "Existing compendium folder found"`, `3/4 ok, 1 failed` (`r5-e2e-m4.log`). The file was restored and `cmp`-verified pristine.
- In jest, M4 turns 23 tests red.

## 4. R3 — `test/fakes/syncHarness.ts:77-104` (`trash` at `:82`), test `syncCompendiumMatrix.test.ts` "trashing a second time"

- The fake now does one rename of the item, with a `<name> 2`, `3`… suffix on the top-level name: the same shape as 1.14.4 `trashLocal`.
- Mutant R3-perFileFake (suffix loop removed) turns exactly that test red. See INFO-4 for one fidelity nit.

## 5. R8 — `src/data/CompendiumMigration.ts:396` now reads "3092 of its 3093 files".

## INFO

1. **The rename clause is untested on its own** (`main.ts:875`, `root.path !== now.path`). The rename test is caught first by `now.path !== normalizePath(options.root)` in the mock. In real Obsidian a renamed folder leaves nothing at the old path, so `!(now instanceof TFolder)` catches it. The clause only matters when the folder is renamed away AND another folder appears at the old path. In that case, without it, `vault.trash(root)` would trash the renamed folder. Optional: add one jest test (rename the captured folder, then seed a fresh compendium-like folder at the old path, then click trash: expect refusal). Or trash `now` instead of `root`, since the re-assessment describes `now`.
2. **The check compares counts, not contents** (C3): swapping one of the user's files for another while the window is open passes. The result is still recoverable, and R1 asked for "no more other files". Accept.
3. **The SC-699 jest marker flaked once** (`syncCompendiumBugs.test.ts:308`, `test.failing` "retrying the failed sync does not ask…"). It passed unexpectedly in 1 of 3 runs of the 8 suites, on an unrelated mutant; clean on re-run and in full jest. The arrange step relies on `settle()` after a refused write. Out of SC-653's scope (SC-699); a Backlog note if it recurs.
4. **Fake fidelity nit:** real `trashLocal` takes `path.extname` of a folder name too, so a folder `v1.2` becomes `.trash/v1 2.2`. The fake suffixes folders without an extension (`.trash/v1.2 2`). Irrelevant for `DS Compendium`.

## Gates

| Gate | Result |
|---|---|
| Measured here | tsc exit 0 · lint exit 0 · jest `Tests: 1 skipped, 15220 passed, 15221 total` (327 suites + 1 skipped; baseline 15171/1, +49) · `e2e --element=sync` (load 2.4) `OBSIDIAN-E2E done: 106/113 ok, 0 failed, 7 known-bug` — SYNC-E18 ok; known-bugs SC-695/357/696/698/700/702/703 |
| From the implementer's logs (`sc653-r4-impl/`, all after commit time 04:17, inside one flock hold) | lcA-G 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 2/3 (G-S112 CRLF = SC-719) · `e2e-full.log` `OBSIDIAN-E2E done: 978/994 ok, 0 failed, 16 known-bug, coverage: 553/553 pairs`, exit 0 (its plugin `main.js` in `e2e/.out/20261211-100558-b2bc` holds the R1 Notice text, so it ran on the r4 build) · shots 636 · `freeze OK (280/280 …)` · parity `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` |

Tree: dse `git status --porcelain` empty before and after, HEAD `78cdd364`. The superproject shows only the expected unstaged pointer.

## Evidence (`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r5-rev/`)

`range-diff.txt`, `r5-probe-toctou.log`, `mutj-summary.txt` + `mutj-*.log`, `mutj2-summary.txt` + `mutj2-*.log`, `r5-e2e-sync.log` (run `e2e/.out/20261211-102929-d7c5`), `r5-e2e-m4.log` + `r5-e2e-m4.mut.log`, `r5-jest-full.log`, `r5-tsc.log`, `r5-lint.log`, scripts `r5-mutant.py`, `r5-mut-jest.sh`, `r5-mut-jest2.sh`, `r5-e2e-sync.sh`, `r5-e2e-m4.sh`, `r5-jest.sh`, `r5-probe.sh`, `r5run.sh`; scratch archive `mut/` (`78cdd364`, pristine).
