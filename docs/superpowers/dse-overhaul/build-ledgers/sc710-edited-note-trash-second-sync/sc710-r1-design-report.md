# SC-710 r1 design + probe report

## Executive summary

1. **Recommended mechanism: (c), prune at the real Sync, BEFORE its manifest save.** `applySync` awaits a hook right before `store.save(manifest)`; main.ts wires the hook to a new `CompendiumMigrationService.forgetMovedPaths()`, which sets `state.migrated = []`. The flags and the root are unchanged. About 29 product lines in 3 files.
2. **Why.** After a real Sync the manifest alone says what the plugin manages (D1). Emptying the list is exactly "never re-adopt what a real Sync dropped" (D1 and D2). A later migration run then records only its own moves.
3. **Probes:** 18 DOM probes using the real plugin. Each scenario runs in a migrated vault and in a never-migrated control.
   - Base 1c7e9c73: 11 fail, 7 pass. Every migrated case fails; all 6 never-migrated controls pass.
   - Prototype: 18/18 pass.
4. **Alternatives, with probe results:**
   - (b1) adopt only while the manifest tag is `migrated:`, at the sync-start reconcile only: fails Q2. The second migration run re-adopts the dropped note.
   - (b2) the same gate on every reconcile: fails Q2. Run 2's own move is never adopted.
   - (c) with the prune AFTER the manifest save: fails X3. A crash in between trashes the kept note.
   - (a) would record dropped paths. It needs the same sync-side hook plus more state, and gives the same result as (c).
5. **Existing suites:** jest `test/unit/data test/dom/framework test/dom/views`: base 7490 passed / 3 skipped (92 suites + 1 skipped); prototype 7508 / 3, which is the same plus the 18 probes. tsc exit 0, eslint exit 0 on the 3 files.
6. **Risks:**
   - **e2e:** SYNC-M32, SYNC-M33 and SYNC-R05 assert the exact set of changed files after the first Sync that follows a migration. That Sync now also rewrites `compendium-migration-state.json`, so these 3 must add `[STATE]: null` (predicted from the code; not run here).
   - **Convergence:** files a crashed run moved but never adopted, before a real Sync, now stay "user content" for good. D1 intends this.
   - **Merge:** main.ts gets a 2-line change in `onload`, away from SC-653's `syncCompendium` hunk.

## Build spec (worktree `sc710-edited-note-trash-second-sync`, dse base 1c7e9c73)

Apply `sc710-r1-prototype.diff`. Its product part is exact; the `zzSc710R1Probes` file in it is scratch only and must NOT be committed (port its scenarios as described below). The product changes:

1. **`src/data/CompendiumSyncService.ts`**
   - After `private busyListeners` (line 93), add the public field
     `public beforeManifestSave: (() => Promise<void>) | null = null;`
     with the doc comment from the diff (the SC-710 reason and why it runs *before* the save).
   - In `applySync`, immediately before `await this.store.save(manifest);` (line 288), add:
     `if (this.beforeManifestSave !== null) await this.beforeManifestSave();`
     There is no try/catch: a throw fails the Sync before anything is saved.
2. **`src/data/CompendiumMigration.ts`**
   - Before the `// -- detection ---` marker (line 351), add `public async forgetMovedPaths(): Promise<void>`. It does `load()`. If the state is null or `migrated.length === 0`, it returns without writing. Otherwise it sets `state.migrated = []` and calls `save(state)`.
   - It does not touch `root`, `declined` or `incomplete`. It does not catch errors.
   - Copy the doc comment from the diff.
3. **`main.ts`**, directly after the `new CompendiumMigrationService(...)` statement (line 479), add:
   `this.syncService.beforeManifestSave = () => this.migrationService.forgetMovedPaths();`
   with a one-line `// SC-710:` comment. Do not touch `syncCompendium`.
4. **Doc comments (no behaviour change):**
   - `src/data/migrationState.ts:32`: "Append-only." becomes "Moved since the last real Sync; every real Sync empties it before saving its manifest (SC-710). A later run appends its own."
   - `CompendiumMigration.ts:678-679` (`reconcile` doc): "across ALL runs" becomes "since the last real Sync (a real Sync empties the list, SC-710)".
5. **Order of writes (load-bearing):** Phase 1 and Phase 2 vault writes, then the state prune, then the manifest save.
   - If the process dies after the prune, the OLD manifest is still on disk. It already holds every moved file that `reconcile` or the run's `finally` adopted.
   - The reverse order re-adopts a kept note and trashes it (probe X3 fails with the reverse order).
6. **CHANGELOGs:**
   - dse `CHANGELOG.md`, 7.0.0 section, a `[FIX]` entry in the SC-694 style:
     - Title: "Sync no longer moves a compendium note you edited to the trash on the second Sync after the 7.0.0 migration (SC-710)."
     - Before: "In a vault that ran the migration, a moved note you had edited was kept when a release removed it, and the next Sync moved it to the trash ('1 removed')."
     - Now: "it stays, on every later Sync, as in a vault that never migrated. A note of your own that you later write at such a path is never taken over either."
   - Workspace `CHANGELOG.md` `## Unreleased`: the same as a "DSE plugin:" bullet.
   - `docs/compendium-sync.md:54-57` and `docs/migrating-to-7.md:159-161` are already true after the fix; no change.

### Tests to add (jest)

**Unit** (`test/unit/data/compendiumMigration.test.ts`, or a new `compendiumSyncMigrationState.test.ts`):

- **U1.** State `{root, migrated:[x,y], declined:true, incomplete:true}`. After `forgetMovedPaths()`: `migrated` is `[]`, and `root`, `declined` and `incomplete` are unchanged.
- **U2.** No state file. `forgetMovedPaths()` writes nothing (the adapter has no state path).
- **U3.** `migrated: []`. No write (spy on `adapter.write`: 0 calls).
- **U4.** `applySync` with a hook that records "hook". Wrap `store.save` to record "save". The order must be `["hook","save"]`.
- **U5.** The hook throws. `applySync` rejects, and `store.load()` still returns the old manifest (same `releaseTag` and `files`).
- **U6.** Engine-level P8c and P8d: `migration` plus `CompendiumSyncService`, with `sync.beforeManifestSave = () => migration.forgetMovedPaths()` and a `runSync` that is reconcile then applySync. Use the shape of the SC-694 r3 probe and port it. The kept note is never trashed on the 2nd Sync.

**DOM** (`test/dom/framework/syncCompendiumBugs.test.ts`): add a "SC-710 … fixed" describe, or a new `syncCompendiumMigrationAfterSync.test.ts`. Port these probes from `zzSc710R1Probes.test.ts`, keeping the `test.each(['migrated','never'])` parity form where a scenario has both kinds:

| id | scenario | must hold |
|---|---|---|
| P8c | v4; edit b; v5 changes b (kept); v6 removes b (kept); v6 again | b keeps its bytes; trashed 0; summary "0 removed" |
| P8d | v4; edit b; v6 removes b; v6; v7 | b keeps its bytes; trashed 0 |
| P8e | the FIRST Sync is the bare `syncService.sync` (the window's "Sync now", no reconcile); then P8d | b keeps its bytes; trashed 0 |
| D2a | v4; user deletes b; v6 removes b; user writes own b; v6 twice | own b survives; trashed 0 |
| D2b | as D2a, then v7 brings b back | own b NOT overwritten; "skipped to protect your changes" |
| D2c | v4; v6 removes unedited b (trashed, correct); user writes own b; v6 twice | own b survives; b trashed exactly once |
| Q2 | migrated: v4 lacks c (c trashed); edit b; v6 removes b; legacy C reappears; Migrate run 2 moves C to c | manifest has c and not b; v7 updates c ("C7", no skip); b survives 2 Syncs |
| Q3 | 25 legacy files; run stopped after 2 moves; Sync opens the preview; "Sync without moving"; edit a moved note; a release removes it; 3 Syncs | the moved files are updated by the first Sync; the edited one is never trashed |
| X1 | the manifest `.tmp` write fails on the first Sync after the migration | the next Sync UPDATES the moved files (no skip); then the P8 sequence holds |
| X2 | the state write fails on a later Sync | that Sync fails; the next Syncs keep b |
| X3 | b edited after the move; the first Sync (release lacks b) keeps it while the state write fails | 2 later Syncs keep b (guards the write order) |

Also add to the existing matrix test "a completed run, then 'Sync the compendium now'" (`syncCompendiumMatrix.test.ts` ~line 448): `expect(stateOf(h)).toMatchObject({ migrated: [], declined: false, incomplete: false })`.

### e2e

- **Warranted: yes, one test.** The ticket is High and the damage is a real `.trash` move. The e2e infra already chains migrate, then Sync, then edit. Add `[SYNC-R06]` to `e2e/specs/sync/migration-summary.e2e.ts`, describe "re-runs":
  1. A complete run, then Close, then `palette.sync()` (v4).
  2. `editNote` a moved note.
  3. Publish v5 without it, then `palette.sync()`: the kept/skipped Notice appears.
  4. Sync v5 again: the note keeps its bytes, nothing goes to `.trash`, the summary says "0 removed", and `JSON.parse(t.read(STATE)).migrated` is `[]`.
- **Must update (predicted break, by code read):** the state file is compared like any other file (`e2e/driver/sync.ts:93-94`), and the first Sync after a migration now rewrites it. Add `[STATE]: null` to `modified` in:
  - SYNC-M32 (`migration-summary.e2e.ts:64`)
  - SYNC-M33 (`:75`)
  - SYNC-R05 (`:227`)
- No other e2e Sync follows a migration run that recorded paths. "Sync without moving" with no run has `migrated: []`, so no write happens; confirm in the full run.

### Existing markers for this bug

None. There is no `SC-710` string in `src`, `test`, `e2e` or `docs`, no `knownBug('SC-710'…)` in `e2e/specs/sync/known-bugs.e2e.ts`, and no `test.failing` in `syncCompendiumBugs.test.ts`.

## Answers to the brief's questions (evidence)

**Q1. Readers of the migration state** (base line numbers):
- `reconcile` (690-735): returns 0 on an empty list. Pruning also restores the "never parse the 390 KiB map" property.
- `execute` (`recorded` set, 513; `finally` merge, 660-664): starts from whatever is on disk, so after a real Sync it starts from `[]`.
- `markSettled` (342) and `markDeclined` read the flags and the root only.
- `isPending` reads the flags only.
- `state()` has no callers in src or main.
- `detect`, `plan`, the backups and the report note read the map or the report, not the state.
- The Settings UI does not read the state.
- `MigrationStateStore.load` accepts `migrated: []`.
- Nothing breaks. The interrupted-migration resume is driven by `incomplete`, which is untouched. The SC-706 rekey compares `state.root`, which is untouched. Jest subsets are green.

**Q2. A second run after a real Sync.** Probe Q2:
- The prototype adopts run 2's own move (c is updated by the next Sync, not skipped) and does not re-adopt the dropped b.
- Base re-adopts b in run 2's own `reconcile(plan.root, true)` at `CompendiumMigration.ts:509`. b1 fails the same way. b2 never adopts c.
- Side observation (pre-existing, not in scope): if run 2 moves a legacy file onto a path the manifest still manages (the user deleted that note), the existing entry is kept, so the next Sync treats the legacy bytes as a user edit and keeps them. This is the safe direction and is close to SC-698.

**Q3. An interrupted migration, then a Sync.** Every reachable real Sync happens with `incomplete === false`:
- the pending branch calls `markSettled` before it syncs;
- `syncAnyway` calls `markSettled`;
- "Sync now" is not offered on a stopped run (the matrix test at line 500 asserts this).

The sync-start reconcile, or the run's `finally`, adopts the moved files before that Sync, and the Sync then empties the list. Probe Q3 passes with the prototype and fails at base.

The edge case is a Sync running concurrently with a migration run (SC-357, out of scope). The prune lands mid-run, and `execute`'s `finally` merges its in-memory list back, so that run's moves are still adopted.

**Q4. Crash windows.**
- The safe order is prune, then manifest save. X3 passes, and fails with the reverse order (`probe-variant-c-after.log`).
- A crash after the prune and before the save leaves the old manifest. That manifest already holds the adopted moves (X1 shows they stay managed).
- A failed prune fails the Sync and saves nothing (X2 and X3).

**Q5. SC-706 and SC-643.**
- The prune does not depend on the root. After a Sync into folder B, the manifest root is B, and `reconcile` for a state rooted at A already returns 0 (`sameFolder` check, line 704). So clearing the list changes nothing observable.
- The SC-643 refusals in `sync()` and `applySync` run before the hook.
- The existing SC-706 and SC-643 suites are green.

**Q6. Where the hook lives.** It lives in `applySync`, the single commit point of every real Sync:
- `syncCompendium` calls it twice; the legacy modal, `syncAnyway` and `syncAfter` call it once each.
- The wiring is one statement in `onload`. `syncCompendium` is untouched, so SC-653's main.ts hunk does not conflict.
- SC-653's uncommitted `CompendiumMigration.ts` diff adds `assessFolder` after `detect()`, which is a different hunk from `forgetMovedPaths` (before the detection marker).

Rejected placements:
- Inside `reconcile`: it cannot tell a pre-Sync list from a list of a run in flight, because both look the same once run 2 adopts into a real-tag manifest.
- After the Sync in main.ts: there are 5 call sites, it would conflict with SC-653, and it would run after the save.

## Evidence

All in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r1-design/`:
- Probe file: `dse-clone/test/dom/framework/zzSc710R1Probes.test.ts` (it is also inside the prototype diff).
- Probe logs:
  - `probe-base.log`: 11 failed, 7 passed.
  - `probe-proto.log`: 18/18.
  - `probe-variant-b1.log`: Q2 fails. X3's failure is N/A (no prune is attempted).
  - `probe-variant-b2.log`: the same as b1.
  - `probe-variant-c-after.log`: X3 fails.
- Jest subsets: `jest-subset-base.log`, `jest-subset-proto.log`.
- tsc and lint: `tsc-proto.log`, `lint-proto.log`.
- Variant patcher: `variant.py`.
- Worktree: untouched (`git status --porcelain` is empty in the superproject and in dse; HEAD 1c7e9c73).
