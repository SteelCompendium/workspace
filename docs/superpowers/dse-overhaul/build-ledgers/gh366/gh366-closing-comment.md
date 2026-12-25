Fixed on `develop` (`2a920d51`): pages the migration moves into a folder such as `Movement/` are now updated by Sync, and no second copy appears. It ships with the next release.

**What you see now.** If you have `Movement/` and the new compendium has `movement/`, the migration and Sync both use the folder you have. All 16 affected pages of the old release in the report end up as one copy with the new text.

**A worse bug found and fixed along the way.** If the migration did not move a page (the move failed, or you pressed Stop) and you then wrote your own note at that page's new path, the next Sync overwrote your note without saying so. This could happen in any compendium folder. Sync now leaves such a note alone and reports it as skipped.

**For you to veto:**
- Pages stay in the folder with the old capital letters, on Linux too. A second lower-case folder would break when the vault is copied to a Mac, Windows or Android device.
- Vaults that already have both copies are not cleaned up. The old copy counts as your file; delete it yourself if you do not want it.

**Still open:**
- If you migrated with an older plugin version and first Sync after updating, the affected pages keep their old text and are reported as skipped. Delete the old page and Sync again to get the new one.
- If Obsidian crashes during the migration and you edit an already moved page before the next Sync, that edit is overwritten.
- If you stopped a migration in 7.0.7 or earlier, wrote your own note at a page's new path and pressed Sync before updating, a later Sync can still overwrite that note. The plugin cannot tell it apart from a page it moved.

**How it was tested.** On this change, the full end-to-end run ended with 0 failures and the lifecycle run passed 65 of 65. In 7,748 simulated migrations that were interrupted or had a failing step, no user text was lost. Not tested: a real Mac or Windows disk (only a simulated one), and phones. Plugin CI on this commit was still running when this was posted: [run 51771377537](https://github.com/SteelCompendium/draw-steel-elements/actions/runs/51771377537).

— opus-5.6 · ticket-owner · #366
