# SC-710 r4 implementer report

## Executive summary
- DONE. Fix round (O1-O3) plus rebase onto dse origin/develop `a6dc9321` and workspace origin/main `f67b19c3`. All gates run at `a6dc9321` (earlier runs at 5dc6a399, 48b4c2c5, c4e67a05 and bcaf10bc do not count).
- dse head `8947a18ecb1a1fe1a71f65f7a44b052b3d6b4a73` (5 commits over a6dc9321); superproject `53832ebb76bc43a1a874d6bdb66067bb5b162d5a` (CHANGELOG only; dse pointer UNSTAGED).
- O1: `syncAnyway` and `syncAfter` now `reconcile` before they sync; R1/R2 (+R3 reconcile-failure) ported, red at 5dc6a399 (3 failed), green after. O2: X1/X3 retitled. O3: the two doc comments are true after O1 (no edit).
- Rebase: 0 conflicts in dse for SC-653 and SC-693 (SC-653 did not touch `syncAnyway`/`syncAfter`; its `syncCompendium` hunks merged clean). The only conflicts were two CHANGELOG hunks (below). One NEW collision found by the e2e runner: SC-653 added its own `[SYNC-R06]`; mine is now `[SYNC-R07]`.
- Gates at a6dc9321: tsc 0, lint 0; jest 15283 passed / 2 skipped (fresh, no shots cache; base 15255 + 28); lifecycle 63/64 (only G-S112, SC-719; G-S59 passed); e2e `1000/1016 ok, 0 failed, 16 known-bug, 553/553 pairs` (expected 999/1015 + my 1); styles.css sha256 identical to a clean a6dc9321 build (`4f9379d6...a239`), so shots 636 / freeze 280/280 / parity 0/0/24 carry.

## Commits (dse, on a6dc9321)
- `420dde4e` test: SC-710 tests (r2)
- `daeda2e2` fix: the prune (r2)
- `d28e6edc` test: e2e SYNC-R07 (was R06) + `[STATE]: null` in SYNC-M32/M33/R05
- `c061b84f` test: R1/R2/R3 (new), X1/X3 retitled (new)
- `8947a18e` fix: main.ts reconcile on the two bare Sync paths (new)
Superproject: `53832ebb` CHANGELOG bullet. No trailers anywhere (checked).

## O1 change (main.ts, `offerMigration` only; `syncCompendium` untouched)
- `syncAnyway`: `await this.migrationService.reconcile(latest.root)` before `markSettled`, inside the existing try, so a failure is logged by `logUnlessSyncReported` (syncStarted still false) and no Sync runs.
- `syncAfter`: async IIFE: `await reconcile(latest.root)`, `syncStarted = true`, `await syncService.sync(latest)`; `.catch(logUnlessSyncReported)`. A `sync` error is still reported by `sync` itself (SC-646); a reconcile error is logged ("compendium sync could not start") and swallowed nowhere silently.
- Tests (`test/dom/framework/syncCompendiumMigrationAfterSync.test.ts`): R1 (crash mid-run, Migrate command, "Sync without moving", 2 Syncs), R2 (final manifest write fails, "Sync now", 2 Syncs), R3 (reconcile rejects: no Sync, error logged). Red at 5dc6a399 product code: all 3 fail; green after.

## Sync call-site enumeration at a6dc9321 (main.ts; `applySync` is called only from `sync` at CompendiumSyncService.ts:~363)
| main.ts line | path | reconcile before it |
|---|---|---|
| 806 | `syncCompendium`, manifest here | `reconcile` at 765 (same call) |
| 819 | `syncCompendium`, SC-653 empty folder (`filesInRoot === 0`) | 765 |
| 894 | LegacyCompendiumModal click ("Keep everything" / trash then sync) | 765, in the `syncCompendium` call that opened the window; the window opens only from there |
| 904 | `syncCompendium` fall-through | 765 |
| 1001 | `syncAnyway` ("Sync without moving") | NEW: 998 |
| 1018 | `syncAfter` ("Sync the compendium now") | NEW: 1016 |
No other caller: `SettingsTab` only calls `checkForUpdates`; `compendiumInsert` takes the service but does not sync. SC-653 added no new Sync entry point and did not touch `offerMigration`.
Line 894 is the one place without a fresh reconcile: it relies on 765, which ran in the call that opened the window. The only gap is a Migrate run started while that window sits open (SC-357 territory, reviewer INFO-4); the run's own `finally` adopts what it moves. Left alone; see Follow-ups.

## Conflicts
1. dse `CHANGELOG.md` (7.0.0 section), at the r4 rebase onto 48b4c2c5: SC-419's `[FEATURE]` bullet vs my `[FIX]` bullet. Kept both: SC-419 first, then SC-710, blank line between.
2. Superproject `CHANGELOG.md` (`## Unreleased`), onto 0408feb6/4f85564f: SC-653's "Move old compendium to trash" bullet vs mine. Kept both, SC-653 first, then SC-710.
3. e2e id collision (no git conflict): SC-653 added `[SYNC-R06]` in `legacy-window.e2e.ts`; `npm run e2e` refused to start ("duplicate test id(s): SYNC-R06"). Mine renamed `[SYNC-R07]` (fixup into the e2e commit; commit message reworded). jest `e2eCensus.test.ts` does not catch duplicates (146/146 passed with both).
No source conflict in main.ts, src/data, tests or docs. Docs re-checked: `docs/compendium-sync.md` and `docs/migrating-to-7.md` (rewritten by SC-419, changed by SC-653) say nothing about the migration state list or a moved edited note being trashed; the "kept edited note" and "after that first sync the usual rule applies" statements stay true.

## range-diff
- dse `a6dc9321..<pre-rebase tip> a6dc9321..HEAD` (`range-diff-dse-final2.txt`): commits 1, 2, 4, 5 `=`; commit 3 `!` (the R06 -> R07 rename in the e2e commit). Earlier hops: all `=` across 48b4c2c5, c4e67a05 and bcaf10bc, except the CHANGELOG commit's context.
- superproject `f67b19c3..`: commit 1 `=` (`553b95aa` -> `53832ebb`).

## Gates at a6dc9321 (blocking runs, each full e2e/lifecycle part under `flock -w 500 -E 200 /tmp/dse-full-gate.lock`, retried on timeout)
- tsc rc 0 (incl. e2e), lint rc 0 (`tsc3.log`, `lint3.log`).
- jest full: Test Suites 330 passed + 1 skipped; Tests 15283 passed, 2 skipped (15285) = 15255 + 28 new (8 unit + 17 DOM + 3 R) (`jest-full.log`).
- e2e full: `OBSIDIAN-E2E done: 1000/1016 ok, 0 failed, 16 known-bug, coverage: 553/553 pairs` (`e2e-final.log`).
- lifecycle, 7 `--only` parts: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 2/3 (G-S112, SC-719) = 63/64. G-S59 passed in part 5.
- SC-725 move-aside: not needed, `demo-vault/` in this worktree holds no `DS Compendium` or `Harness` (docs-shots never ran here); checked before each lifecycle run.
- styles.css: head build sha256 `4f9379d640f8a8f9bf9e324f83379303e62010653f3166d836fc2b212964a239` = clean a6dc9321 build `4f9379d6...`. Shots/freeze/parity carry; not re-run.

## Drive-by fixes:
None.

## Follow-ups:
- X2 ("the migration-state write fails during a Sync", `syncCompendiumMigrationAfterSync.test.ts`) is vacuous at head: by the time its failure is injected the first Sync has emptied the list, so no state write is attempted and the injected failure never fires. It still guards the base failure (the trashed note), but its title overstates. Retitle or rework in a later round.
- main.ts:894 (Legacy window click) relies on the reconcile at 765 from the call that opened the window; a reconcile at the click would close the Migrate-run-while-window-open gap. Not done (SC-357 territory, not worse than base).
- Full gates under the shared lock wait 30-90 minutes per queue turn; the two `-w 500` timeouts just re-queue.

## Artifacts
- Report: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc710-edited-note-trash-second-sync/sc710-r4-implementer-report.md
- Logs: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r4-impl/ (jest-r4-red.log, jest-r4-green.log, jest-full.log, tsc3.log, lint3.log, e2e-final.log, lifecycle-part1..7.log, base-build.log, styles-head.sha, range-diff-dse-final2.txt, range-diff-super-final.txt, census.log)
- Worktree: /home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync (backup branches `sc710-pre-rebase-r4`, `-r4b`, `-r4c`, `-r4d` exist locally in dse and the superproject; delete at landing)
