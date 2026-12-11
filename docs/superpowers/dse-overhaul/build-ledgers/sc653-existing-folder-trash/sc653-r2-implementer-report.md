# SC-653 r2 implementer report

**Executive summary**
- Status DONE_WITH_CONCERNS. One environment concern: lifecycle G-S59 fails (it fails identically on a clean `1c7e9c73`; details below). Everything else is green.
- dse branch `sc653-existing-folder-trash`: `4158cce8` (fix + jest), `d7966e71` (e2e), `23c6b88b` (docs) on `1c7e9c73` (origin/develop unchanged). Superproject `92e109c2` (CHANGELOG bullet only); the dse pointer bump is left unstaged.
- One class (`LegacyCompendiumModal`), two windows by `CompendiumMigrationService.assessFolder` (new): looks like a compendium (>= 20 compendium files, map paths plus frontmatter `file_dpath`/`file_basename`) gets "Existing compendium folder found" with the trash; any other folder with files gets "This folder already has files in it" (Cancel / Sync into, no trash); a folder with zero files syncs with no window (SC-701).
- The folder trash is `vault.trash(folder, false)` into `.trash` (measured in real Obsidian under "Permanently delete": E09, K02). Both entry paths (no manifest, changed Destination) share the check; the parent-folder case gets the no-trash window (D17, jest).
- Gates: tsc 0, lint 0, jest 15160 passed / 2 skipped, lifecycle 62/64 (G-S112 = SC-719 as expected; G-S59 also fails, same on base), e2e union 963 ok / 0 failed / 16 known-bug / coverage 544/544, shots 636, freeze 280/280, parity 0/0/24.
- Commits carry NO Co-Authored-By / Claude trailers (the user's global CLAUDE.md forbids them and takes precedence over the attribution reminder).

## Commits
- dse `4158cce8` fix(SC-653): the folder trash is offered only for a folder that looks like a compendium, and never deletes permanently
- dse `d7966e71` test(SC-653): real-Obsidian e2e for both first-sync windows; K01, K02 and K08 are plain tests
- dse `23c6b88b` docs(SC-653): first-sync windows, the .trash folder trash, per-file removals follow Deleted files
- superproject `92e109c2` docs: CHANGELOG bullet for SC-653

## Design
- `src/data/CompendiumMigration.ts`: `assessFolder(root): FolderAssessment {root, filesInRoot, compendiumFiles, looksLikeCompendium}`. Per file: counts if the path is a map key, a map target, or the frontmatter (`metadataCache`, sync) has string `file_dpath` + `file_basename` that spell exactly the file's own relative path (`.md` only). Cache miss or non-matching frontmatter falls back to path only. Reuses `LEGACY_DETECTION_THRESHOLD`. Vault root returns zeros. `detect()` is unchanged.
- `main.ts` `syncCompendium`: after the migration check and the `manifestHere` short-circuit, `assessFolder`; `filesInRoot === 0` falls to a plain sync (SC-701); otherwise opens the window with the assessment. This is the single code path for both "no manifest" and "manifest for another Destination" (SC-706), so D6 needed no second branch. The trash site is `if (trashOldRoot && folder.looksLikeCompendium)` (defence in depth: the no-trash window can never trash), then `vault.trash(root, false)` with a justified `eslint-disable-next-line obsidianmd/prefer-file-manager-trash-file`, then the Notice.
- `folderTrashedNotice` lives in `src/model/CompendiumDestination.ts` (not the modal file, because tests `jest.mock` the modal module).
- Cancel: closes with no callback, no Notice, nothing recorded (same as Escape/X); the next Sync asks again.
- Edited existing compendium-path file still counts as a compendium file (E01: 21 of 23).
- New e2e manifest ids: `sync.legacy.cancel`, `sync.legacy.sync-into` (KEYS click + press:Enter) added to the existing `sync-legacy-window` surface; the virtual dismissal ids are shared. Manifest pairs 540 -> 544.
- No new Modal class, so no `shoot.mjs` registry entry or new shot was needed (only a comment in the unreachable note was updated). Census: `test/dom/e2eCensus.test.ts` and e2e census CENSUS-35 / new CENSUS-41 cover both windows.

## User-facing strings (verbatim)
Compendium window (`looksLikeCompendium`), title: `Existing compendium folder found`
- P1 (with others): `"DS Compendium" already holds 23 files, and this plugin has no sync record for it. 21 of them look like compendium files and 2 do not.` (all compendium: `... All of them look like compendium files.`; one other: `... 30 of them look like compendium files and 1 does not.`)
- P2: `Moving it to the trash puts the whole folder, those 2 other files included, in the hidden ".trash" folder at the top of your vault. Nothing is deleted; you can move it back from there.` (no others: `Moving it to the trash puts the whole folder in the hidden ".trash" folder at the top of your vault. Nothing is deleted; you can move it back from there.`; one other: `..., that 1 other file included, ...`)
- P3: `Keeping everything syncs the compendium into the folder as it is. Files you keep are never overwritten or deleted; any that collide with compendium paths are skipped and reported.`
- Buttons (unchanged labels/ids/roles): `Keep everything` (accent, default focus, `sync.legacy.keep`), `Move old compendium to trash` (danger, `sync.legacy.trash`).
- Trash Notice (8 s): `Draw Steel Elements: moved "DS Compendium" to the ".trash" folder at the top of your vault.`

No-trash window, title: `This folder already has files in it`
- P1: `"Notes" already holds 12 files. Sync adds the compendium beside them. It never changes or removes a file that is already there.` (one file: `"Notes" already holds 1 file. Sync adds the compendium beside it. It never changes or removes a file that is already there.`)
- P2: `If a compendium file would land on one of yours, yours is kept and the Sync reports it. To keep the compendium apart, cancel and choose another folder under Compendium > Destination folder in the plugin settings.`
- Buttons: `Cancel` (ghost, default focus, `sync.legacy.cancel`), `Sync into "Notes"` (accent, `sync.legacy.sync-into`).

## Tests
- jest: 15116 -> 15160 passed (+44), 2 skipped. New/rewritten: `compendiumMigration.test.ts` (13 `assessFolder` tests), `legacy-compendium-modal.test.ts` (22), `syncCompendiumBusy` (trash via `vault.trash`, token, failure), `syncCompendiumDestination` (+ parent-folder, compendium-like on changed path, defence in depth, SC-701 both paths), `syncCompendiumMatrix` (rows + "Existing" and new "already has files" describes with tree diffs), `sync-windows-matrix`, `e2eCensus`, `syncCompendiumBugs` (SC-653 and SC-701 `test.failing` twins flipped to plain; SC-695/697/699/706 seeds updated, still markers). Fakes: `vault.trash` in `test/mocks/obsidian-core.ts` and `HarnessVault`; `test/fakes/compendiumLike.ts`; `seedCompendiumLikeTree`.
- e2e: K01, K02, K08 flipped to plain `it` (ids kept); E01/E02/E04/E05/E09 updated; E10/E11, K12, D11, D13, D16, CENSUS-35 moved to the right window; K04 (SC-695) seed made compendium-like and it is STILL a known-bug (not "appears fixed"); new SYNC-E12..E17, SYNC-R06, SYNC-D17, CENSUS-41 (9 new). Driver: `seedCompendiumLike`, `FILES`.
- SC-653 `E09` (expected to go red per SC-441 notes) now asserts the new behaviour: with `trashOption: 'none'` the whole folder lands in `.trash` with its bytes.

## Integrity probes (all pass)
1. Content outside the compendium paths survives "Sync into": jest matrix (tree diff: created = only compendium files + manifest; removed/changed empty; every note byte-identical; Journal untouched) and e2e E13/E14 (byte-identical, `.trash` absent).
2. A user note at a non-compendium path inside the Destination survives a later re-sync of a newer release: jest matrix and e2e SYNC-R06 (`Homebrew/Mine.md` survives; v2 updates only managed files).
3. Detector does not count a user note that shares a basename: unit test (basename with another folder, or no folder key: 0 counted) and e2e E17 (`Mine/kobold-1.md` with `file_basename: kobold-1` + wrong `file_dpath` among 25 self-locating notes: "25 of them look like compendium files and 2 do not" of 27, real metadata cache).
4. Compendium folder with a few user notes shows the right other count: unit (33/30/3), jest matrix (23 files, "20 ... and 3 do not"), e2e E01 (23, "21 ... and 2 do not": the edited copy of a release file stays at a compendium path so it counts as compendium).
Also: parent folder (`Notes` around `Notes/DS Compendium`, 25 compendium-like files inside): 0 compendium files for `Notes`, D5 window, no trash (unit, jest, e2e D17).

## Gate numbers (worktree `/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash/draw-steel-elements`)
- tsc (`npm run tsc`, includes `-p e2e`): exit 0. lint: exit 0.
- jest (before shots cached its CSS): `Tests: 2 skipped, 15160 passed, 15162 total`, 324 suites passed + 1 skipped (baseline 15116/2; +44).
- lifecycle (7 parts, union): part1 21/21, part2 16/16, part3 9/9, part4 4/4, part5 6/7 (G-S59 FAIL), part6 4/4, part7 2/3 (G-S112 FAIL, same SC-719 signature "CRLF slice was not reached"). Union 62/64. **G-S59** (`scroll to the second tracker: not the geometry under test ... sizer 7897.83 -> 10556`, write -> redraw 5.5 s) failed 3 times here (part 5, alone, and at the end at low load) and fails **identically on a clean archive of `1c7e9c73`** (`lc-base-gs59.log`, same 7897.83 -> 10556 and same latencies): environment-dependent on this host today, not from this change. G-S59 was not in the dispatcher's baseline failure list; so this is a Follow-up for the owner.
- e2e: full run `--shards=2`: `OBSIDIAN-E2E done: 906/979 ok, 59 failed, 14 known-bug, coverage: 538/544 pairs`. All 59 failures were `did not run (an earlier hook or session failure?)` from 8 spec files whose Obsidian failed to start under host load (`Failed to download and setup Obsidian ... waitUntil timed out after 60000ms`: cond-integrity, 4 initiative, pool-open, negotiation reset, stamina-bar chrome-focus). Re-run of exactly those 59 ids: `done: 57/59 ok, 0 failed, 2 known-bug`. Union (script `union-coverage.mjs`, run.mjs's own gate logic over both run dirs): 979 tests, **963 ok, 16 known-bug, 0 not passed, coverage 544/544, 0 knownOnly, 0 unmanifested**. 951 + 3 flipped + 9 new = 963; 19 - 3 flipped = 16. A single clean full-run line was not obtainable (shared host with 5-6 other agents' gates; two earlier full attempts were aborted by me on webdriver timeouts, runner pids only).
  Sync dir alone (earlier): `104/112 ok, 1 failed` (E01 count, fixed) then E01 ok.
- shots: 636 `ok` lines, exit 0 (`all shots written`). freeze: `freeze OK (280/280 frozen print PNGs byte-identical ...)`. parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, exit 0.

## Drive-by fixes
- `docs/compendium-sync.md` and plugin `CHANGELOG.md`: the false "removals ... never a hard delete" / "always recoverable" claims corrected (same falsehood as the D4 comments).
- `docs/compendium-sync.md` "Changing the Destination folder" now names "Sync into".

## Follow-ups
- G-S59 fails on a clean `1c7e9c73` on this host (see above): needs its own look or a baseline check by the owner.
- Per-file removals still follow "Deleted files" and are permanent under "Permanently delete" (D4, by decision): only comments/docs were corrected.
- `docs/superpowers/dse-7.0.0-release-audit.md:278` row still says "keep everything / trash old copy" (an audit snapshot; left).
- A TOCTOU remains by design: the window states counts when it opens; if the user moves files while it is open, the trash click acts on the folder as it is then (guards: busy lock, changed-Destination check, vault-root checks, `looksLikeCompendium` gate).
- SC-695 (K04), SC-697, SC-699 markers unchanged in meaning; none reads "appears fixed".

## Evidence paths (scratch dir `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc653-r2-impl/`)
`gate-jest.log`, `gate-tsc.log`, `gate-lint.log`, `lc-part1..7.log`, `lc-part5b-g-s59.log`, `lc-g-s59-quiet.log`, `lc-base-gs59.log`, `gate-e2e3.log` (full run), `gate-e2e-rerun.log` (59-id rerun), `union.out`, `union-coverage.mjs`, `e2e-sync1.log` / `e2e-sync2.log`, `gate-shots.log`, `gate-freeze2.log`, `gate-parity2.log`; e2e run dirs `e2e/.out/20261211-015943-9e39` and `20261211-025221-6be7` in the worktree.
