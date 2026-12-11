# SC-694 r3 independent review (dse 50c183a3, superproject cf86c31a)

## Executive summary
1. **Verdict: FIX REQUIRED, for commit messages only. The code is LAND-READY.** D1-D3 hold in every same-root cell. The SC-706 changed-root arms are unchanged (probed). D4 holds: migration then first sync still UPDATES. D6 moves the markers and nothing else.
2. Counts: CRITICAL 0, HIGH 0, MEDIUM 2, LOW 3, INFO 5.
3. MEDIUM-1: all 4 branch commits (dse a928eb2c, cbffa6d1, 50c183a3; superproject cf86c31a) carry `Co-Authored-By: Claude Sonnet 5.5` + `Claude-Session:` trailers. `~/.claude/CLAUDE.md` forbids them, and no landed commit has them. None is pushed yet. Reword before landing.
4. MEDIUM-2 (PRE-EXISTING; reproduced at 17187e4c; outside the diff): Sync trashes a note the user edited, when the migration moved it and a later release removed it. Step 1: a release removes the note, and Sync keeps it (`keptModified`). Step 2: the next Sync's `reconcile()` re-adopts it at the user's bytes. Step 3: Phase 2 then trashes it. This is a backlog ticket, not an SC-694 blocker.
5. Gates (re-measured on the worktree):
   - tsc exit 0; lint exit 0.
   - jest (fresh) 15029 passed / 2 skipped, 321 suites.
   - e2e full 938/957 ok, 0 failed, 19 known-bug, 540/540. Sync element 93/103 ok, 10 known-bug.
   - styles.css 50436d6b…37e98 before and after (unchanged), so shots, freeze and parity carry.
   - Every number matches the r2 report.
6. Mutants: jest caught 14/14. On e2e (SYNC-S04/K03), the revert-hash-check and drop-Notice mutants are caught. The record-incoming-hash mutant survives e2e; jest catches it (LOW-3).
7. Tree: worktree clean before and after (`git status --porcelain` empty in both repos, HEADs 50c183a3 / cf86c31a). Probes and mutants ran in a scratch clone.

## Findings

### MEDIUM-1: AI attribution trailers on every branch commit
- **Where.** `git log --format=%(trailers)`:
  - dse `a928eb2c`, `cbffa6d1`, `50c183a3`
  - superproject `cf86c31a`
  - Each carries `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` and `Claude-Session: …`. The dse commits 17187e4c and earlier, and superproject ddda07ec and earlier, have no trailers.
- **Failure.** Scott's global `~/.claude/CLAUDE.md`: "Never include co-authoring trailers or any Claude/AI attribution in commit messages". `wt-finish` would push them to origin/develop and main.
- **Fix (no code change).** Strip both trailers before landing. Rebuild the 3 dse commits on 17187e4c with the same trees, e.g. `git filter-branch --msg-filter "sed '/^Co-Authored-By: Claude/d;/^Claude-Session:/d'" 17187e4c..HEAD` on the branch, or per-commit `commit-tree`. Then re-bump the superproject pointer, amend `cf86c31a` the same way, and re-verify that the trees are byte-identical (`git diff <old> <new>` empty).

### MEDIUM-2 (pre-existing, outside the diff): a moved-by-migration note the user edited is trashed on the second Sync after upstream removes it
- **Where.**
  - `main.ts:759`: `reconcile(options.root)` runs at the start of every Sync.
  - `src/data/CompendiumMigration.ts:708-713`: it adopts every `state.migrated` path that is absent from the manifest, at its CURRENT bytes. `state.migrated` is append-only.
  - `src/data/CompendiumSyncService.ts:259-275`: Phase 2 drops `keptModified` paths from the manifest, then trashes a file whose bytes equal the recorded hash.
- **Scenario.** Probe P8c, with the SC-694 kept step. Probe P8d, without it, also fails at 17187e4c.
  1. Migrate, then Sync v4 (updated).
  2. The user edits `career/sage.md`.
  3. v5 changes the note; SC-694 keeps it (`keptEdited`).
  4. v6 removes the note: `keptModified`, and it leaves the manifest.
  5. The user syncs v6 again. Reconcile re-adopts the note at the user's bytes, and Phase 2 trashes it: `fileManager.trashed = ["DS Compendium/career/sage.md"]`, Notice "1 removed".
- **Impact.** The user's text goes to Obsidian's trash, so it can be recovered, but the only message is "1 removed". This contradicts D1's reason ("a later upstream removal goes to `keptModified` as today") for every migrated vault.
- **Fix (separate ticket).** `reconcile` must not re-adopt a path that a real sync has already handled. Options:
  - record in the migration state the paths a sync dropped, or
  - adopt only while the manifest's `releaseTag` still starts with `migrated:`, or
  - prune `state.migrated` when Phase 2 drops a path.
- Owner: file as a Backlog ticket linking SC-694. Check first that it is not one of SC-695..SC-709.

### LOW-1: "1 kept (you edited them)"
- `src/data/CompendiumSyncService.ts:484`. The summary says "them" for N=1. That is the D3 text taken literally, and the second Notice is correctly singular ("note … it").
- Fix, optional: use `(you edited it)` when N === 1, and update the DOM/e2e regexes (`syncCompendiumBugs.test.ts`, `sync-runs.e2e.ts` SYNC-S04).

### LOW-2: Notice names are ambiguous for duplicate basenames
- `basenameWithoutExtension` is at `CompendiumSyncService.ts:531-534`. The current md-dse tree has 247 duplicate basenames (`perk.md` 55 times, `skill.md` 33, `characteristic-increase.md` 33). Two kept Perk edits show "(perk, perk)". The console payload has the full paths, so the user can still find them.
- Fix, optional: when a name repeats in the list, show `parent/name`, e.g. `level-10/perk`.

### LOW-3: e2e does not pin the RECORDED hash
- Mutant E2 (`newFiles[rel] = incomingHash`) passes SYNC-S04 and K03. Jest catches it in 3 tests: the F1 pin, the matrix cell and the revert test.
- Fix, optional: in SYNC-S04, Sync v2 a second time before deleting the note. Assert that the kept Notice appears again and that the note's bytes are unchanged. With the mutant, the second Sync counts the note unchanged and reports nothing.

### INFO
1. **Whitespace counts as an edit.** The hash is over raw bytes. A CRLF-only or trailing-newline-only difference counts as "edited" (P3, P4). The note is then kept on every Sync and reported each time a release changes it.
   - A plugin that normalises line endings or whitespace on save (a Linter) would therefore freeze every note it touched. The user is told, and gets the way out ("delete the note and Sync again").
   - This is acceptable under D1, but worth one line to Scott or in `docs/compendium-sync.md` (fold into O1).
2. **"Still replaced by the first Sync" is not always true.** Both CHANGELOGs and `migrating-to-7.md:157-161` say files the migration moved are still replaced by the first Sync. Two exceptions, both kept instead (the safe direction, and the kept Notice says so):
   - The user edits a moved note between the migration and the first Sync.
   - A moved note was adopted at a 200-entry checkpoint (`CHECKPOINT_INTERVAL`), and a later rename in the same run made Obsidian rewrite a link the user wrote in it.
   - The pristine legacy release (data-md-dse v3.20260403152914) has 0 mapped files with relative links to other files. So untouched files never drift, and only notes the user edited are affected.
   - No fix needed; optionally write "unless you edit it again before that Sync".
3. **Root-less old manifest.** It behaves as at base: an edited note is a squatter skip and leaves the manifest; an unedited note updates (P6). SC-706 with a changed root: edited → `skippedConflicts`, unedited → updated with the incoming hash, `keptEdited` empty (P7). That arm is untouched.
4. **Docs.**
   - `docs/compendium-sync.md:54-57` stays true ("upstream files you've edited, are left alone; anything skipped is listed in a Notice").
   - `SettingsTab.ts:582` and `getting-started.md:52-53` stay true.
   - O1 (naming the kept Notice and the way out in compendium-sync.md) is still an open, optional docs touch.
5. **Scope.** The diff touches only the 8 listed files. Each test file touches only SC-694 markers: F1 pin, matrix row plus 2 new cells plus the hash field, the `[BUG-1]` describe, and SYNC-K03 `knownBug` → `it`. Each other ticket's `knownBug` passed unchanged in the sync run: SC-653 ×2, SC-695, SC-357, SC-696, SC-698, SC-701, SC-700, SC-702, plus 1 more (10 known-bug).

## Decision-table check (same root unless noted; "rec" = hash the old manifest recorded)

| user | upstream | result | bucket | manifest after | evidence |
|---|---|---|---|---|---|
| unedited | changed | written | updated | incoming | existing tests; M14 |
| unedited | unchanged | no write | unchanged | incoming(=rec) | existing |
| unedited | removed | trashed | trashed | dropped | existing |
| edited | changed | no write, bytes identical (non-UTF8 + CRLF probe) | keptEdited | **rec** | F1 pin, matrix, P1 |
| edited | unchanged (newer or same tag) | no write | unchanged, no Notice | **rec** | matrix ×2, DOM |
| edited | removed | left in place | keptModified | dropped | unit test, P11 |
| edited → equals new release | changed | no write | unchanged | incoming | P10 |
| deleted | present | created at release text | created | incoming | unit + DOM + SYNC-S04 |
| kept, then Sync again (same tag / newer tag) | — | kept and reported again each time | keptEdited | rec | P2 |
| kept, then reverted by hand | changed | written | updated | incoming | unit test |
| changed root (SC-706), edited / unedited | changed | skip / write | skippedConflicts / updated | dropped / incoming | P7 |
| migration → first sync, edited before the move | changed | written (D4) | updated | incoming | `compendiumMigration.test.ts:308` green; P8a |
| migration → sync → edit → sync | changed | kept | keptEdited | rec | P8b |

Reporting: two edited notes plus one unedited sibling → only the sibling is written (unit test). keptEdited and keptModified in one Sync are disjoint (P11). Notice checks (DOM tests and mutants): singular and plural, more than 5 → "and N more", console key `keptEditedNotes` with the full list. The "skipped to protect your changes" count excludes keptEdited: M7 is caught.

## Mutants

Jest subset: `test/unit/data`, `test/dom/framework/syncCompendium*`, `test/dom/views/settings*`. e2e: `--only=SYNC-S04,SYNC-K03` in the scratch clone.

| id | mutation | jest | e2e |
|---|---|---|---|
| M0 | none (control) | green | E0 2/2 ok |
| M1 | revert the hash check (overwrite edits) | CAUGHT (14) | CAUGHT (K03 + S04) |
| M2 | record the incoming hash for a kept note | CAUGHT (3) | SURVIVED (LOW-3) |
| M3 | drop the kept Notice | CAUGHT (4) | CAUGHT (S04) |
| M4 | drop ", N kept" from the summary | CAUGHT (2) | not run (S04 asserts it) |
| M5 | report edited+unchanged as kept | CAUGHT (4) | not run |
| M6 | never report kept (count unchanged) | CAUGHT (10) | not run |
| M7 | add keptEdited to the skipped count | CAUGHT (1) | not run |
| M8 | name limit 5 → 6 | CAUGHT (1) | not run |
| M9 | always plural | CAUGHT (1) | not run |
| M10 | drop the manifest entry for a kept note | CAUGHT (7) | not run |
| M11 | console key renamed | CAUGHT (2) | not run |
| M12 | basename keeps `.md` | CAUGHT (3) | not run |
| M13 | drop the way-out sentence | CAUGHT (1) | not run |
| M14 | same-root edited → squatter (drop `installedHere ||`) | CAUGHT (13) | not run |

## Evidence (scratch dir `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r3-review/`)
- Gates:
  - `gates1-exits.log`, `tsc.log`, `lint.log`, `jest-full.log`
  - `e2e-full.log`, `e2e-sync.log`, `e2e-full-exit.log`
  - `styles-before.txt`, `styles-after.txt`
- Probes: `dse-clone/test/unit/data/zzSc694R3Probes.test.ts` (scratch clone only). Results in `probe1.log` (11/12 pass; the failure is P8c = MEDIUM-2) and `probe-base.log` (P8d also fails at 17187e4c, so the bug is pre-existing).
- Mutants: `mutants.py`, `mutants.json`, `mut-*.log`, `e2e-mutants.py`, `e2e-mutants-driver.log`, `e2emut-*.log`.
- Legacy link scan: `legacy_links.py` over `legacy-x/` (data-md-dse v3.20260403152914 `repo.zip`, from `gh release download`).
