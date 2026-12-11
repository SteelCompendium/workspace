Fixed: in a vault that ran the 7.0.0 migration, a compendium note you edited now stays where it is on every later Sync after a release removes it. Nothing goes to the trash. No decision needed from you; this is ready to land.

**What changed for the user**

- The first Sync after a release removes your edited note keeps it, as before ("skipped to protect your changes").
- Every later Sync now leaves it alone too. Before, the second Sync moved it to Obsidian's trash and the Notice said only "1 removed".
- The same fix covers a related case. If you deleted a moved note and later wrote your own note at the same path, Sync used to adopt your note as compendium content. It then overwrote or trashed it. Now it is treated as your note.
- After its first real Sync, a migrated vault now behaves exactly like a vault that never ran the migration.

**How**

The migration keeps a list of the notes it moved, so Sync can recognise them as compendium notes. That list was never cleared. Each Sync re-claimed the notes on it, including the ones an earlier Sync had stopped managing. Now the first real Sync empties the list just before it saves its own record of what it manages.

**Checks**

- 29 new tests. Before the fix, 19 of the first set failed in migrated vaults; the matching never-migrated checks passed. After the fix, all pass.
- A new end-to-end test in real Obsidian, SYNC-R07, runs the ticket's steps: the edited note is kept on both Syncs.
- Full test run on the current develop: unit tests 15413 passed; end-to-end 1006/1022 ok, 0 failed (16 are known bugs filed elsewhere); lifecycle 63/64 (the one failure, G-S112, fails on develop too and is SC-719). The stylesheet is unchanged, so the screenshot checks carry (656 shots, freeze 280/280, parity 0/0/24).
- An independent review found one problem in the first version. The "Sync without moving" and "Sync the compendium now" buttons would have left some moved notes stuck at old text after an interrupted migration. That is fixed and covered by tests.

+++ Agent notes

* dse `sc710-edited-note-trash-second-sync` @ 294372be on develop 5561e4c3; superproject f158cf3e on 303e341f (workspace CHANGELOG only; dse pointer unstaged for wt-finish).
* `CompendiumSyncService.applySync` awaits a `beforeManifestSave` hook immediately before `store.save(manifest)`; `main.ts` `onload` wires it to `CompendiumMigrationService.forgetMovedPaths()` (sets `migrated = []`; `root`/`declined`/`incomplete` untouched). Prune happens before the manifest save: the reverse order loses the kept note in a crash between the two writes (probe X3).
* Rejected: gating adoption on the manifest's `migrated:` release tag fails when a second migration runs after a real Sync (probe Q2).
* Review fix: `syncAnyway` / `syncAfter` in `main.ts` now `reconcile` before they sync; all six Sync call sites reconcile first.
* Tests: 29 new jest tests incl. R1-R3 (R3 over both buttons) and X2r for the review fixes; first 25 (red on 1c7e9c73: 19 fail; all never-migrated controls pass). e2e `[SYNC-R07]` added (SC-653 took R06); SYNC-M32/M33/R05 expect the migration-state file write.
* Filed from review: SC-732 (a failure before any Sync starts shows no Notice, on every Sync path; pre-existing convention).
* Ledger: `.superpowers/sdd/sc710-edited-note-trash-second-sync/` (preserved to `docs/superpowers/dse-overhaul/build-ledgers/` at landing).

+++
