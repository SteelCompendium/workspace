# gh366 r1: implementation report

## Executive summary
- DONE_WITH_CONCERNS. Head `ab87d7ce` on `gh366`, base `e612bbf1` (origin/develop unchanged). Not pushed.
- Migration and Sync share one folder rule (D1-D4); new optional state field `landed` (D5); D6-D8 done.
- tsc, tsc e2e clean; lint 0/1; lint:review 0/42; jest 16017 passed / 2 skipped; sync e2e 112/115 ok, 0 failed, 3 known-bug.
- `styles.css` equals the baseline. Full e2e and lifecycle not run (brief).
- Judgment calls to check: D8 narrowed, move-time block withdraws the record, three report lists show on-disk paths.

## Commits
- `ca9d4d31` fix + tests (e2e `[SYNC-M38]` included).
- `ab87d7ce` docs + CHANGELOG (`CHANGELOG.md`, `docs/migrating-to-7.md`, `.repo-docs/integration.md`). Neither doc described folder spelling before; I added a short paragraph to each, where they describe new paths / file path = release path.

No attribution trailers. No drive-by changes to CHANGELOG headings, manifest, versions or package.json.

## What changed
- `src/data/vaultPaths.ts`: index holds every spelling (empty folders included); `resolveFolderCase(index, path, root)` creates nothing; `ensureParentFolders(app, path, index?, root?)`; `folderCaseKey` moved here from the migration.
- `src/data/CompendiumMigration.ts`: `toPath` is the landing path (plan and move time); write-ahead `landed`; `reconcile` adopts from it, else the exact path; `landingRelative` for the preview sample and `describePlan`.
- `src/views/CompendiumMigrationModal.ts`: preview sample uses `landingRelative`.
- `src/data/migrationState.ts`: field, `setLanding`, sanitising on load.
- `src/data/CompendiumSyncService.ts`: one index per sync; resolved path for lookup/create/update; phase 2 skips files phase 1 handled; old hash found by `folderCaseKey`; D8.
- Test fakes: `FakeVault.getAllLoadedFiles` (folders, root `/`, files); `HarnessFileManager.renameFile` refuses a case twin on a case-insensitive disk.

## New state field
Written only when a landing path differs; removed (with `migrated`) by the next real Sync.
```json
{ "schemaVersion": 1, "root": "DS Compendium",
  "migrated": ["movement/climb-or-swim.md"],
  "landed": { "movement/climb-or-swim.md": "Movement/climb-or-swim.md" },
  "declined": false, "incomplete": false, "updatedAt": "..." }
```
`reconcile` uses an entry only if `folderCaseKey(value) === folderCaseKey(key)`, so a tampered value cannot point at another file.

## Judgment calls beyond the brief (please check)
1. D8 narrowed: if the case twin was written by this same sync (a release holding `a.md` and `A.md`), the Sync still fails. The existing test `two entries that differ only by case on a case-INSENSITIVE filesystem: the sync fails cleanly` pins that.
2. A file found at the landing path at move time: its entry is removed from `migrated`/`landed` and persisted. Without this, `reconcile` adopted the user's file and the next Sync could overwrite it. This also happened at exact paths before this change (pre-existing); D6 says "never adopted".
3. `skippedConflicts`, `keptEdited`, `keptModified` carry the on-disk relative path when it differs from the release's; `created`/`updated`/`unchanged`/`trashed` stay release keys. Without odd folders all are identical to before.
4. By reading, not tested: the phase 2 "handled" rule also covers a Destination moved from `Notes` to `Notes/DS Compendium`, where an old key and a new key name one file. Before, an identical file was adopted and then trashed.

## Red first
- First run, unchanged `src`: 34 failed / 12 passed of 46 (`gh366-r1-red.log`). Some of those tests had my own mistakes, fixed afterwards.
- Final tests, `src` checked out at `e612bbf1`: 33 failed / 13 passed of 46 (`gh366-r1-redfinal-jest.log`). The 13 are guards that hold on old code (10 malformed-record cases, other write errors still fail, no-odd-folder vault, root never swapped). The `vaultPaths` reds are partly from the missing export.
- `[SYNC-M38]` on old `src`: red (`gh366-r1-redfinal-e2e.log`). It stops at its first assertion (the preview text), so the old code's duplicate was not observed in real Obsidian.

## Real Obsidian link resolution
`[SYNC-M38]` (1.14.4): `getFirstLinkpathDest('movement/climb-or-swim', 'Journal.md')` returns `DS Compendium/Movement/climb-or-swim.md`, so yes, it resolves. The user's `[[Climb Or Swim]]` was rewritten to `[[climb-or-swim]]` and a real click opened the moved page. The scenario asserts both.

## Gates (logs in this dir)
| Gate | Result | Log |
|---|---|---|
| `tsc --noEmit` | exit 0 (also at `ab87d7ce`) | `gh366-r1-tsc.log`, `gh366-r1-tsc-final.log` |
| `tsc -p e2e` | exit 0 | `gh366-r1-tsc-e2e.log` |
| lint | 0 errors, 1 warning | `gh366-r1-lint.log` |
| lint:review | 0 errors, 42 warnings | `gh366-r1-lintreview.log` |
| jest | 16017 passed, 2 skipped; 350 suites passed, 1 skipped (baseline 15971 + 46 new) | `gh366-r1-jest.log` |
| e2e `--element=sync` | `112/115 ok, 0 failed, 3 known-bug, coverage: 63/564 pairs (partial run: gate skipped)` | `gh366-r1-e2e-sync.log` |
| build `main.js` sha256 | `db81ef56df75e7485227bd8ac72718eabac23f314d2835a4cca0f9bf77bd2bc1` | `gh366-r1-sha256.log` |
| build `styles.css` sha256 | `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (= baseline) | same |

jest, lint and lint:review ran on the tree committed as `ca9d4d31`; `ab87d7ce` changes only Markdown.

## Item 4: other joins of a manifest key or map path to the root (nothing changed)
- `SccResolver.resolveByDerivation` / `CompendiumIndex.getEntry`: exact-case path derivation; it misses a page under `Movement/` and falls back to the frontmatter `scc` index (kept up to date by the rename/changed watchers). Not broken.
- `CompendiumSearchModal`, `compendiumInsert`: use indexed (real) paths.
- `SettingsTab`: counts manifest keys only.
- `LegacyCompendiumModal` via `assessFolder`, and `detect`: compare 7.0.0 paths with exact case (see follow-ups). Offer logic uses only old-path counts.
- `refs.ts` / `ReferenceResolver` `findFile` (user-written `@path` / wikilinks): exact lookup, then Obsidian's link resolution.
- `main.ts`: only calls `reconcile`, `detect`, `assessFolder`, `sync`.

## Drive-by fixes:
- None beyond judgment calls 2 and 4 above.

## Follow-ups:
- A move that fails, or whose source vanishes mid-run, stays in `migrated`; `reconcile` would adopt a file later put at that path (pre-existing).
- `resolveBackupFolder` checks the backup name with exact case: a folder differing only in case from it receives the copies (pre-existing).
- `assessFolder` counts 7.0.0 paths with exact case: without a manifest, pages under `Movement/` can be reported as "not compendium files" in the first-sync window (by reading).

## Not verified
- Full e2e and lifecycle. Shots, freeze, parity (D10).
- A real case-insensitive disk (macOS, Windows): fake only. In particular D8 assumes Obsidian's error there contains "already exists".
- Mobile. Sync time on a real ~3,100-file release (not measured).
