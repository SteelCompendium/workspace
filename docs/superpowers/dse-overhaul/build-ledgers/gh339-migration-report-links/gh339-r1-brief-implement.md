# gh339 r1: implement

Read `gh339-brief-common.md` and `gh339-decisions.md` in this folder first. They are binding.

- Plugin checkout: `/home/scott/code/steelCompendium/worktrees/gh339-migration-report-links/draw-steel-elements`, branch `gh339-migration-report-links`, at origin/develop `e3815d85`. Fetch; if origin/develop moved, rebase onto it and say so. Run `npm ci` first (no node_modules yet).
- Baselines at `e3815d85`: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15842 passed / 2 skipped (345 suites + 1 skipped); e2e `1027/1034 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`; lifecycle 65/65.

## Code
1. `src/data/CompendiumMigration.ts`
   - Move `LinksSetting` (boolean | null) here and export it, with its doc comment. The function that reads the setting stays in the modal.
   - `ExecuteOptions.linksAutomatic?: LinksSetting`: the setting as read when the move started; omitted counts as null.
   - `MigrationReport.linksAutomatic: LinksSetting`, set from the option (`?? null`).
   - Export one function that returns the links sentence for the off and unknown cases, with exactly the wording `movedLine` in the modal has today. The modal's `movedLine` uses it, so its output does not change by one character. The note uses it too: one source for the wording.
   - `writeReportNote`: the opening paragraph becomes
     - nothing moved: ``Moved **0** file(s) in `ROOT` to the 7.0.0 layout. Nothing was deleted.`` (no word about links)
     - setting on: exactly today's text.
     - off / unknown: ``Moved **N** file(s) in `ROOT` to the 7.0.0 layout. Nothing was deleted.`` then a separate paragraph right after it: `**Some links in your notes may need fixing.** ` + the shared sentence + ` To fix a link, open the note it is in and change the link to the file's new path. The list "Where each file went" at the end of this note gives the old and the new path of every file that was moved. Turning the setting on now (Settings → Files and links) does not repair a link that is already broken.`
       In the off case the shared sentence names the setting. Check the whole paragraph reads naturally in both cases, and adjust only the fix part if it does not.
   - Off / unknown with at least one moved file: the LAST section of the note, after the "old, now-empty folders" paragraph, is `## Where each file went — N`, one intro line, then one bullet per moved file, same `` `old  →  new` `` form as the other sections (full vault paths, from `report.migrated`). A stopped run lists what that run moved.
2. `src/views/CompendiumMigrationModal.ts`: `run` gets the value read in the Move click as a third argument. Keep the read where it is (synchronous, before the first await).
3. `main.ts`: pass it to `execute`. `announceMigration`, completed run: "Links in your notes were updated by Obsidian." only when `linksAutomatic === true` and at least one file moved. Off / unknown with files moved: `Some links in your notes may need fixing: see the report note.` when a note was written, else `Some links in your notes may need fixing.` Nothing moved: nothing about links. Keep the rest of the Notice.

Match the surrounding comment style; cite `#339` where a comment explains why. Keep comments short.

## Tests (write them first and show them red against the unfixed code)
- `test/unit/data/compendiumMigration.test.ts`: the note for on / off / unknown (option omitted and null) / nothing moved with something else to report / a stopped run with the setting off (list = moved files only). Off: no "Obsidian updated the links in your notes", contains the fix text, every moved pair is listed. On: no list, text exactly as today.
- Modal tests: `run` receives the value read at Move (true, false, unreadable -> null), including the existing "turned on during the run" case.
- The Notice: a test through the plugin (see `test/dom/framework/syncCompendium*.test.ts`) for on / off / unknown / nothing moved, and that the setting really travels window -> `execute` -> note through `main.ts`.
- Fix type errors in existing report fixtures by adding the field; do not weaken an assertion.
- e2e `e2e/specs/sync/migration-summary.e2e.ts`: extend SYNC-L01, L02, L03 and L04 to read the report note file from the vault and assert its links text (L01: updated, no list; L02/L04: not claimed, fix text, the linked file's old and new path listed; L03 "Just once": setting off text). No new ids and no new pairs.

## Docs
- `docs/migrating-to-7.md`, the "Afterwards you get a report note" part: say that when the setting was off or could not be read, the note also says how to fix links Obsidian did not update and lists old and new path of every moved file. Plain words, short.
- `CHANGELOG.md`: a `## Unreleased` heading above `## 7.0.7` with one `[FIX]` bullet in the file's Before/Now form, `(#339)`.

## Gates, in order
tsc, lint, lint:review, jest (delete a stale `main.js`/`styles.css` first per dse-verify), then `npm run e2e -- --only=SYNC-L01,SYNC-L02,SYNC-L03,SYNC-L04`, then the FULL e2e under the host lock (expect the baseline line unchanged, 0 failed). Do NOT run lifecycle, shots, freeze or parity: the owner schedules lifecycle.
Commit code+tests+docs as coherent commits, before the full e2e run. No push.

## Evidence
Copy the actual report note text written in real Obsidian by SYNC-L02 (off) and SYNC-L01 (on) into this folder as `gh339-r1-note-off.md` and `gh339-r1-note-on.md` (temporary logging is fine; do not commit it).
Report: `gh339-r1-implement.md` in this folder. End it with `Drive-by fixes:` and `Follow-ups:`.
