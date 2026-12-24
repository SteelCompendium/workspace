# gh339 r3: fix round

Same checkout and rules as r1 (`gh339-brief-common.md`, `gh339-decisions.md`). Branch head `beefde5c` on develop `76b5d63a`; fetch and rebase first if develop moved. Tests first, shown red.

## Findings from the independent review
- MEDIUM-1: with wikilinks off, a link is `[x](DS%20Compendium/Bestiary/Chapters/Dynamic%20Terrain.md)`. Searching the list for that text finds nothing, and writing the new path as printed, `[x](DS Compendium/chapter/dynamic-terrain.md)`, is not read as a link by Obsidian at all. The same path with `%20` resolves.
- LOW-1: setting off, "Do not update", file backed up and renamed: `[[Dynamic Terrain|terrain]]` then resolves to the copy in the backup folder. The note later tells the user to delete that folder.
- LOW-2: after Stop then Finish, the second note says its list covers "every file that was moved" though it lists only that run's files, and does not mention the first note. With the setting off first and on second, the second note gives no hint about the first run's links.

## Changes, all in `writeReportNote` / `execute` (`src/data/CompendiumMigration.ts`)
`linksSentence` and the window text must not change.
1. Off / unknown, files moved: two paragraphs.
   - ``**Some links in your notes may need fixing.** `` + shared sentence + (only when `report.backedUp.length > 0`) `` Or it may open the copy in the backup folder instead of the moved file.``
   - ``To fix a link, open the note it is in and change the link to the file's new path. The list "Where each file went" at the end of this note gives the old and the new path of every file this run moved. In a link written as `[text](path)`, a space is written as `%20`: look the file up in the list with ordinary spaces, and write the new path with `%20` for each space. Turning the setting on now (Settings → Files and links) does not repair a link that is already broken.``
2. A run that continues an unfinished one (the stored state for this root had `incomplete: true` when `execute` started; read it before the run sets the flag itself): one more paragraph, whatever the setting, after the links paragraphs and before "Stopped early": `**An earlier run stopped before it finished.** The files it moved are not listed in this note. If that run wrote its own report note, look there for them, and for links to them that may need fixing.` Carry it as a boolean on the report. Not shown on a first run, after a completed run, or when the stored state was for another folder.
3. `docs/migrating-to-7.md:118-120`: "every file that run moved", and one short sentence that a stopped run and the run that finishes it each write their own note.
4. `docs/getting-started.md` (about line 77) and `docs/compendium-sync.md` (about line 103) promise that Obsidian rewrites the links. Qualify both briefly: without asking when "Automatically update internal links" is on; otherwise it asks. "everything you wrote keeps working" must not stay as an unconditional promise. Link to the migrating page rather than repeat it.

## Tests
Exact text for: with and without backups; off / unknown / on; continuing run with the setting off and on; first run; run after a completed run; state of another folder. Extend SYNC-L04 with a Markdown-style link to the moved file: after "Do not update", edit it as the note says (new path from the list, `%20`) and assert that Obsidian resolves it to the moved file. No new ids or pairs.

## Gates
tsc, lint, lint:review, jest; `npm run e2e -- --only=SYNC-L01,SYNC-L02,SYNC-L03,SYNC-L04`; then the FULL e2e under the host lock on the final commit, starting only when load is under about 10 (1027/1034 ok, 0 failed, 7 known-bug, 564/564 expected). Then the FULL lifecycle under the same lock, split into `-- --part=N/7` calls, on the same final commit (65/65; note the `=` sign). Poll your own log and exit-code files, never wait for a notification. If a test fails, keep the log, rerun it alone, and report both; do not fix anything outside this change. No shots, freeze or parity.
Commit before the full gates; no push.
Report `gh339-r3-fix.md`, or inline if blocked. Copy a real continuing-run note and a real setting-off note into the ledger dir as `gh339-r3-note-continued.md` and `gh339-r3-note-off.md` if you can get them without committed changes.
