**Landed: Sync now keeps a compendium note you edited.** When a release changes a note you edited, Sync leaves your version in place. A Notice names the kept notes and tells you how to get the new text: delete the note and Sync again. This ships in the next DSE 7.0.0 build. Deploying or releasing it is still your call.

Follow-ups filed:

- **SC-714:** revisit keep versus replace, and an easier way to take a release fix for a note you edited.
- **SC-710:** in a vault that ran the 7.0.0 migration, a note you edited goes to the trash on the second Sync after a release removes it.
- **SC-719:** the real-Obsidian lifecycle check G-S112 fails on a clean develop build. It is not caused by this change.

---

dse develop `1c7e9c73` (pushed `545a4804..1c7e9c73`). Workspace main merge `765d6ac1`.
