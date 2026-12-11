**Ask (still open): OK that Sync now keeps a compendium note you edited instead of replacing it?** The change is built, reviewed and ready to land. Say "yes", or say you want the backup-folder option instead and I'll rework it.

**What a user sees after this change**

- You edit a synced note, for example add a paragraph to Panther. A later Sync brings a release that changed Panther. Sync leaves your Panther exactly as you wrote it.
- The Sync summary Notice adds "1 kept (you edited it)". A second Notice names the note: "kept 1 compendium note you edited (Panther). The new release changed it. To get the new version, delete the note and Sync again."
- If several kept notes share a name (the compendium has 55 notes called `perk`), the Notice shows enough of the folder path to tell them apart, for example `fury/level-2/perk`.
- Deleting a kept note and syncing again brings back the release version. This is tested.
- Notes you did not edit update exactly as before.
- Also fixed: today an edit is lost even when the release did not change that note, so pressing Sync twice reverts it. Now Sync never writes a note you edited.

**Why keeping it, not a backup folder** (same reasons as my earlier comment):

1. The plugin's docs and settings help already promise "upstream files you've edited are left alone". The code broke that promise.
2. Sync already keeps your edits when a release removes a note, and when you change the Destination (SC-706).
3. A backup copy would carry the same SCC code as the real note, so search, insert and embeds could pick up the old backup instead.

**The cost:** a note you edited stops getting release fixes until you delete it and Sync again. The Notice says so every Sync.

**New ticket from the review: SC-710 (High, Backlog).** In a vault that ran the 7.0.0 migration, a compendium note you edited goes to the trash on the second Sync after a release removes it. This happened before this change too. It is in the migration's code, which SC-698 and SC-702 also change, so I kept it out of this ticket.

---

Mechanics, for the record:

- dse branch `sc694-sync-replaces-edited-note` @ `dcfc44be` on develop `17187e4c`. Superproject @ `7c04393a` (workspace CHANGELOG only).
- `CompendiumSyncService.applySync`: the same-folder update arm now compares the file with the hash recorded at install. An edited note is not written, and the manifest keeps the install hash, so the note stays tracked.
- Flipped markers: the "F1 pin" test, the matrix row, SC-441's `[BUG-1]` (jest) and `[SYNC-K03]` (e2e). New e2e `[SYNC-S04]`.
- Gates: tsc and lint clean. jest 15033 passed / 2 skipped. e2e 938/957 ok, 0 failed, 19 known-bug (was 20), coverage 540/540. Lifecycle 64/64. styles.css unchanged, so screenshots, freeze and parity carry.
- Review: independent review plus two scoped re-reviews. Every fix was checked against deliberately broken versions of the code ("mutants"), and the tests caught each one.
