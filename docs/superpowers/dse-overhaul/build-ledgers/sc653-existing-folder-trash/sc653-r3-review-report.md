# SC-653 r3 — independent adversarial review report

**Executive summary**
- **Verdict: LAND-READY** (dse `sc653-existing-folder-trash` @ `23c6b88b` on `1c7e9c73`, superproject `92e109c2`). 0 CRITICAL, 0 HIGH, 0 MEDIUM, 3 LOW, 7 INFO.
- No folder of user notes reaches a trash button on either entry path (first sync, SC-706 changed Destination), the parent-folder case included; the folder trash is `vault.trash(folder, false)` and cannot delete permanently or overwrite in Obsidian 1.14.4 (bundle re-read). D1-D7 hold.
- Mutants: 13 product mutants, **all 13 red in jest**; 10 of 11 run in e2e red (threshold off-by-one survives e2e: jest-only pin, LOW-2). M2 (system trash) and M6 (defence-in-depth gate) are jest-only by design.
- Gates (measured here): tsc 0, lint 0, jest 15161 passed / 1 skipped (CSS cached = baseline 15160/2 + the cached-CSS test), e2e full `961/979 ok, 2 failed, 16 known-bug, coverage 542/544` — the 2 are SET-X03/X04 (settings file picker, not sync code), green on rerun; and the locked second full run is clean: **`963/979 ok, 0 failed, 16 known-bug, coverage: 544/544 pairs`**. Lifecycle 63/64 (only G-S112 = SC-719, the baseline). Shots 636, freeze 280/280, parity 0/0/24.
- **G-S59 is a host/load flake, not a regression:** head 2/2 ok, base `1c7e9c73` 1/3 ok (the base fails at load 8-46, passes at load 1); identical failure text on base. Not caused by SC-653.
- **TOCTOU (ask c): prescribe** a cheap re-check at the trash click (LOW-1): re-resolve the folder by path and re-run `assessFolder`; refuse if it changed. Probed: a rename while the window is open trashes the RENAMED folder; files added while open are trashed with counts the window never showed.
- INFO the fix round must act on: dse develop moved to `48b4c2c5` (SC-419) which **rewrites `docs/compendium-sync.md`**; the rebase will conflict there and develop's new text re-states "always recoverable" and the old window. Re-apply SC-653's doc changes into the new structure.

## Scope and method

- Worktree `/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash`, dse `23c6b88b`, base `1c7e9c73`; superproject `92e109c2`. `origin/develop` moved to `48b4c2c5` during the review (not rebased, per brief).
- Mutants and probes ran in a scratch `git archive` of `23c6b88b` (`sc653-r3-rev/mut`, `node_modules` symlinked); every mutated file was restored from git and `cmp`-verified pristine. The base for G-S59 is a scratch archive of `1c7e9c73` (`sc653-r3-rev/base`). The review worktree was never edited: `git status --porcelain` clean in dse before and after (superproject shows only the expected unstaged ` M draw-steel-elements` pointer, as the implementer left it).
- S1 respected: only jest mocks and the e2e / lifecycle throwaway vaults were used. M2 (system trash) was deliberately NOT run in e2e, because a real `shell.trashItem` would put test files in the host's real system trash.

## Findings

### LOW-1 — the trash click acts on the folder as it is then, not as the window described it (TOCTOU)
- **Where:** `main.ts:858-875` (the `trashOldRoot && folder.looksLikeCompendium` branch uses the `root` TFolder and the `folder` assessment captured when the window opened, `main.ts:775` / `:814`).
- **Scenario, probed** (jest probe in the scratch checkout, `r3-probe-toctou.log`):
  - P1: window opens for a 20-file compendium ("All of them look like compendium files"). 200 notes arrive in the folder while it is open (Obsidian Sync, a file manager, a git pull). Re-assessed at the click: `filesInRoot 220, compendiumFiles 20`. The click trashes all 220; the window had promised the trash took no other files.
  - P2: the folder is renamed to `Kept Compendium` while the window is open (Obsidian mutates the captured TFolder's `path` in place). The click passes every guard (the setting still says `DS Compendium`) and trashes `Kept Compendium` — the folder the user just renamed to keep.
- **Impact:** recoverable (always `.trash`), and the modal blocks in-app edits, so it needs an outside change. That is why it is LOW, not higher. But D3 rests on "the window states the count of other files"; a stale count undercuts exactly that promise.
- **Fix (cheap: `assessFolder` is synchronous, one pass over `vault.getFiles()`):** in the trash branch, before `vault.trash`:
  ```ts
  const now = this.app.vault.getAbstractFileByPath(normalizePath(latest.root));
  const again = this.migrationService.assessFolder(latest.root);
  if (now !== root || !again.looksLikeCompendium
      || again.filesInRoot - again.compendiumFiles > folder.filesInRoot - folder.compendiumFiles) {
      new Notice(FOLDER_CHANGED_NOTICE, 8000); // "…changed while that window was open, so nothing was moved or synced. Run Sync again."
      return;
  }
  ```
  Plus two jest tests (the P1/P2 shapes above). An e2e test is optional.

### LOW-2 — the 20-file threshold is pinned by jest only; no e2e sits at the boundary
- **Where:** `src/data/CompendiumMigration.ts:415`; e2e seeds 20 compendium-like files plus a user note at `class/shadow.md`, which is itself a compendium path. So every e2e compendium case holds at least 21, and the parent case holds 25.
- **Evidence:** mutant M4 (`>=` → `>`) is red in jest (19 tests, including the exact 19/20 unit test `compendiumMigration.test.ts`) and **green in e2e** (16/16 of the SC-653 ids).
- **Fix (optional):** one e2e case with exactly 19 compendium-like files and no other compendium-path file: it gets the no-trash window. Or accept the gap: the jest unit is exact and the e2e covers the wiring. Owner's call.

### LOW-3 — the "trash a second time" layout is untested, and the jest fake models it wrongly
- **Where:** `test/fakes/syncHarness.ts` (`HarnessVault.trash`): on a collision it suffixes each FILE (`.trash/DS Compendium/x.md 1`). Real Obsidian 1.14.4 suffixes the FOLDER (`.trash/DS Compendium 2/…`): `trashLocal` @ app.js `_exists(o) ? (a++, o = join(".trash", base + " " + a + ext))`, re-read in this review.
- **Scenario:** the user trashes an old compendium, later loses the sync record again, and trashes again. Real Obsidian is safe (no overwrite). But no test covers it, and the fake would assert the wrong layout if one were added.
- **Fix:** make the fake suffix the top-level name the way Obsidian does. Optionally add one e2e that seeds `.trash/DS Compendium/` first and asserts `.trash/DS Compendium 2/` holds the second folder byte for byte.

### INFO
1. **Doc overlap with develop `48b4c2c5`** (SC-419 docs rewrite, `1c7e9c73..origin/develop` touches `docs/compendium-sync.md` +144/-211, `docs/migrating-to-7.md`, `CHANGELOG.md`). Develop's rewritten page has an info box "When a file is removed upstream, it goes to Obsidian's trash, so it is always recoverable." (`origin/develop:docs/compendium-sync.md:15`, the D4 falsehood), and "First sync into an existing folder" still describes one window ("Anything else … **Move old compendium to trash** … **Keep everything**", `:101-103`, `:115`). `docs/migrating-to-7.md:176-178` on develop is the old text. The rebase will conflict in `compendium-sync.md`. The fix round must carry SC-653's content into the new structure, not take either side wholesale. `README.md:36` / `getting-started.md:76` on develop speak only of the migration offer (fine).
2. **G-S59 (ask b)**: load/concurrency-dependent, present on the clean base — not SC-653. Head: ok at load 17→33 (unlocked), ok at load 3-5 (locked), ok in full part 5 (load 0.3). Base `1c7e9c73`: FAIL at load 8→18, FAIL at load 33→46 (both unlocked), ok at load 1 (locked). The failure text is identical to the implementer's (`(c) scroll to the second tracker: not the geometry under test … sizer 7897.83 -> 10556`). Write→redraw latencies of about 4.7-5.7 s appear in PASSING runs too (held 2779 ms by design), so they are not the signal. Cross-effort scratch logs show the same: every G-S59 on 1.16.1 failed 2026-12-10 19:57 → 12-11 00:06 (sc653, sc710 incl. its base, sc419) and passed before and after. Recommend: not a landing blocker; a Backlog ticket for G-S59's (c) geometry precondition under load, if the owner wants one.
3. **SET-X03 / SET-X04** (`e2e/specs/settings/fields.e2e.ts:64`, file picker never filters to `Settings/token.svg`; X04 cascades from X03) failed in my first full run and in one `--element=settings` rerun on head at load 10-17. They passed in a second head rerun and on base (load 18-27). Settings code is untouched by SC-653. Cross-effort logs show the same intermittent red on other branches (sc710 r2, sc393 r3). A pre-existing flake; a candidate Backlog ticket.
4. **Cache not yet ready (start-up):** on the real md-dse tree (local data-unified snapshot, 3093 files), path-only hits are 2058 and path+frontmatter hits are 3093 (`r3-mapprobe.mjs`). So a real 7.0.0 compendium is still detected without the metadata cache (safe). But before the cache is filled the window would say "2,058 of them look like compendium files and 1,035 do not", which overstates the other files. Only plausible on a fresh device or first open. No fix needed for 7.0.0. If wanted: count cache misses as "not checked yet" rather than "other".
5. **Comment number drift:** `CompendiumMigration.ts:396` says data-unified writes self-locating frontmatter on "3070 of its 3093 files"; the local snapshot measures 3092/3093 `md-dse`. Cosmetic.
6. **"It never changes or removes a file that is already there"** (no-trash window P1, `LegacyCompendiumModal.ts:104-105`): true of this Sync. But a file byte-identical to the incoming compendium file is adopted into the manifest (`CompendiumSyncService.ts:225-228`), so later Syncs may update it or trash it when upstream drops it (per "Deleted files", D4). It holds the compendium's exact bytes, so nothing the user wrote is lost. No change needed.
7. **D3 judgment surfaced, not a defect:** a folder that holds a whole compendium AND many user notes (say the compendium was synced straight into `Notes` and the sync record was lost) gets the trash window: "Notes already holds 3,593 files … 3,093 of them look like compendium files and 500 do not." One click moves all of it to `.trash`. That is D3 as decided (counts stated, Keep is the default, recoverable). Scott may want a ratio rule or a second confirmation (survey option B) there.

## Attack-by-attack (brief §2)

1. **Can user notes reach a trash button?** No.
   - First sync (K01, E10-E16 e2e; jest matrix) → no-trash window. Changed Destination (K12, D11 e2e; `syncCompendiumDestination` jest) → same.
   - Parent `Notes/DS Compendium → Notes`: D17 e2e + jest: `compendiumFiles 0` for `Notes`. Paths are relative to the Destination, and frontmatter `file_dpath` does not carry the `DS Compendium/` prefix.
   - Child `Notes → Notes/DS Compendium` holding user notes: the same assessment, no trash.
   - ≥20 notes sharing compendium basenames in other folders: not counted (unit + E17 real cache; M9 basename-only mutant red in jest).
   - Notes with copied compendium frontmatter AND sitting at the matching relative path: counted by design (they ARE at compendium paths). Legacy-path folders go to the migration offer first (`main.ts:793-797`).
   - Defence in depth: `trashOldRoot && folder.looksLikeCompendium` (`main.ts:860`); M6 red in jest.
2. **Permanent delete / overwrite?** No.
   - `Vault.trash(e,t)`: root no-op; `t` false → `adapter.trashLocal` only. Desktop `trashLocal`: `mkdir .trash` (recursive), loop `_exists` → `<name> 2`, `3`…, then `fsPromises.rename`. No delete or remove on any path (app.js 1.14.4, re-extracted from `~/.cache/dse-e2e-obsidian/obsidian-app/obsidian-1.14.4.asar`). Mobile `trashLocal`: `fs.mkdir` + the same unique-name loop + `fs.rename`.
   - Independent of "Deleted files": E09 and K02 run under `trashOption: 'none'` and both are green on head; M1 (`trashFile`) turns both red.
3. **Detector:**
   - Threshold: `>= 20`; exact 19/20 unit; M4 red in jest.
   - Cache not ready: falls back to path only (unit, INFO-4).
   - Relative paths: the `prefix` + `slice` (unit "sibling folder" test).
   - Moved own 7.0.0 compendium: still detected (D13 e2e; the real tree measures 2058 path hits alone).
   - Other-files count on a compendium plus user notes: unit 33/30/3, E01 23/21/2.
4. **D5 window:**
   - Cancel / Escape / X / outside: onChoice is never called (jest "every way out"; E15/E16 e2e; M11 red in both).
   - "Sync into" leaves notes byte-identical (E13/E14, jest tree diff).
   - Focus on Cancel (E12; jest).
   - Busy lock and setting re-read run before any trash or sync (`main.ts:840-858`; busy tests updated to `vault.trash`).
5. **D7:** only empty subfolders → no window, sync runs (K08 e2e; jest both paths; M7 red in both). A single hidden file: `vault.getFiles()` and `TFolder.children` exclude dotfiles, so `root.children.length === 0` already syncs with no window (`main.ts:792`), unchanged. A single non-md file counts (`getFiles`, not `getMarkdownFiles`) → no-trash window.
6. **Integrity** (implementer's probes re-checked through the mutants; the e2e full run is green on every SYNC id):
   - Content outside compendium paths survives "Sync into" and a re-sync of a newer release (E13/E14/R06).
   - Two Destinations do not cross-talk (K12/D11-D16 green).
   - An edited note survives (E01/E02 keep `class/shadow.md` edited bytes).
   - A deleted compendium note is recreated (`applySync` `existing === null` → create, unchanged code).
7. **Markers:**
   - SC-653 K01/K02 and SC-701 K08 are plain `it` (`known-bugs.e2e.ts:38,54,156`), and the jest `syncCompendiumBugs` twins are plain.
   - Remaining known-bugs in the full run: SC-357, SC-695 (K04), SC-696, SC-698, SC-700, SC-702, SC-703 (16 total across all specs). No "appears fixed".
   - No out-of-scope marker flipped.
8. **Copy:** every string reviewed. Plain wording; no "downloaded by an older version"; the Notice names `.trash` "at the top of your vault"; the settings path it cites (Compendium > Destination folder) exists (`SettingsTab.ts:573,586`). Docs, the plugin CHANGELOG, the ADR, comments and the superproject CHANGELOG `92e109c2` match the behaviour (see INFO-1 for develop drift).

## Mutant table (13 product mutants; scripts `r3-mutant.py`, `r3-mut-jest.sh`, `r3-mut-e2e.sh`)

Jest = the 8 SC-653 suites (control 444/444 green). e2e = 16 SC-653 ids `--only` (control 16/16 green).

| Mutant | Jest | e2e |
|---|---|---|
| M1 folder trash → `fileManager.trashFile` | 8 red (busy idle trash, matrix "Permanently delete"…) | **red** SYNC-K02, SYNC-E09 |
| M2 `vault.trash(root, true)` (system) | 6 red | not run (would hit the host's real system trash) |
| M3 no detector (`looksLikeCompendium = filesInRoot > 0`) | 24 red | **red** 10: E10 E12 E13 E15 E16 K01 K12 D11 D17 R06 |
| M4 threshold `>` instead of `>=` | 19 red (incl. exact 19/20 unit) | **survives** 16/16 (LOW-2) |
| M5 changed-Destination routed around (`manifest !== null` syncs) | 7 red | **red** K12, D11, D17 |
| M6 drop `&& folder.looksLikeCompendium` | 2 red (defence-in-depth, parent case) | n/a: the UI cannot send it |
| M7 SC-701 dropped | 4 red | **red** K08 |
| M8 frontmatter criterion dropped | 4 red | **red** E17 |
| M9 frontmatter by basename only | 2 red | not run (jest red; E17's wrong-`file_dpath` note would also count) |
| M10 tail-of-path matching (parent sees child) | 4 red | **red** D17 |
| M11 Cancel calls onChoice(false) | 3 red | **red** E15, E16 |
| M12 every folder gets the trash window | 23 red | **red** 10 (as M3) |
| M13 trash Notice dropped | 3 red | **red** E04 |

## Gates (review worktree, measured by me; host load noted)

- tsc `npm run tsc`: exit 0. lint `npm run lint`: exit 0.
- jest (full, `rm -f main.js styles.css` first; CSS cached from earlier shots): `Tests: 1 skipped, 15161 passed, 15162 total`, 324 suites + 1 skipped, exit 0 (load 41→49).
- e2e full #1 (`--shards=2`, started before the lock rule; 3 other full e2e runs and a lifecycle on the host, load 41-48 peak, 6-9 trough): `OBSIDIAN-E2E done: 961/979 ok, 2 failed, 16 known-bug, coverage: 542/544 pairs` — the 2 = SET-X03/X04 (INFO-3); every SYNC/CENSUS id ok; `--element=settings` rerun on head: fail once (load 10-17), then `80/82 ok, 0 failed, 2 known-bug` (load 27); base `80/82 ok, 0 failed`.
- e2e full #2 (`--shards=4`, under `/tmp/dse-full-gate.lock`, run `20261211-072840-23de`, 02:28-02:36, load 0.2→5.4): **`OBSIDIAN-E2E done: 963/979 ok, 0 failed, 16 known-bug, coverage: 544/544 pairs`**, exit 0, pointer parked (no WARN). This is the clean single full run (ask a); it equals the implementer's union (951 + 3 flipped + 9 new = 963; 19 − 3 = 16).
- lifecycle (7 parts, one lock hold 01:35-02:10, load 0.2-0.8): part1 21/21, part2 16/16, part3 9/9, part4 4/4, part5 7/7 (G-S59 ok), part6 4/4, part7 2/3 (G-S112 FAIL `… the CRLF slice was not reached` = SC-719, as in the baseline). **Union 63/64 = the `1c7e9c73` baseline exactly.**
- G-S59 alone: head ok / ok (plus ok inside part 5 = 3/3); base FAIL / FAIL / ok (INFO-2).
- shots: 636 ok lines, `all shots written`, exit 0. freeze: `freeze OK (280/280 frozen print PNGs byte-identical …)`. parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, exit 0.

## Evidence (all under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r3-rev/`)

`r3-tsc.log`, `r3-lint.log`, `r3-jest-full.log`, `r3-e2e-full1.log` (run `e2e/.out/20261211-051652-f00c` in the worktree), `r3-e2e-rerun-setx.log`, `r3-setx-head2.log`, `r3-setx-base.log`, `r3-e2e-full2.log`, `r3-lc-part1..7.log`, `r3-lc-all.lock.log`, `r3-lc-gs59-head1.log`, `r3-lc-gs59-head2.log`, `r3-lc-gs59-base1.log`, `r3-lc-gs59-base2.log`, `r3-lc-gs59-base3.log`, `r3-shots.log`, `r3-freeze.log`, `r3-parity.log`, `mutj-*.log` + `mutj-summary.txt`, `mute-*.log` + `mute-summary-{control,a,b}.txt`, `r3-probe-toctou.log`, `r3-mapprobe.mjs`, `asar/app.js` (extracted 1.14.4 bundle), scripts `r3run.sh`, `r3-*.sh`, `r3-mutant.py`.
