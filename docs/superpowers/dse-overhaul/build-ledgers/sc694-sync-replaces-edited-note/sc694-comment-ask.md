**Ask: OK to make Sync keep a compendium note you edited, instead of replacing it?** I'm building this now. Say "yes", or tell me you want the other option (replace it and save your version in a backup folder).

**What changes for a user**

- You edit a synced note (say, add a paragraph to Panther). A later Sync brings a new release that changed Panther. Today Sync replaces your Panther and keeps no copy. After this change Sync leaves your Panther as you wrote it.
- Sync tells you which notes it kept, in a Notice: "kept 1 compendium note you edited (Panther). The new release changed it. To get the new version, delete the note and Sync again."
- Notes you did not edit update exactly as they do today.

**A second bug the survey found, fixed by the same change.** Today an edit is lost even when the release did *not* change that note. Pressing Sync twice reverts your edit. After this change Sync never writes a note you edited.

**Why I recommend keeping it, not the backup folder**

1. The plugin's docs already promise this. `docs/compendium-sync.md` says "upstream files you've edited, are left alone", and the settings help says "your own notes in that folder are never touched". The code breaks that promise today.
2. Sync already keeps your edits in the other two cases: when the release removes a note you edited, and when you changed the Destination (SC-706). The overwrite is the only case that does not.
3. A backup copy would cause a new problem. It keeps the note's SCC code, and the plugin's code lookup picks whichever copy it saw last. So search, insert and embeds could start showing your old backup instead of the real note. Links like `[[Panther]]` would also match two files.

**The cost of keeping it:** a note you edited stops getting release fixes until you delete it and Sync again. The Notice says this each time.

**What I did not change:** the 7.0.0 migration still backs up and then replaces files you edited in the old layout. It has already made a backup of them, and its window says so.

---

Mechanics, for the record:

- `src/data/CompendiumSyncService.ts` `applySync`: the same-folder update arm now compares the file with the hash recorded at install. If you edited the note, Sync does not write it and keeps that hash in the manifest. The note stays tracked, so a later "removed upstream" still keeps it, and deleting it re-installs it.
- The test that pinned the overwrite as intended ("F1 pin") and SC-441's markers for this bug (`[BUG-1]` jest, `[SYNC-K03]` e2e) flip to plain tests.
- Base: dse develop `17187e4c`. Review and the full gate run follow before land-ready.
