# gh353 decisions ledger

Ticket: GitHub SteelCompendium/draw-steel-elements#353 (labels `bug`, `Compendium Sync`, `priority: low`; no comments at 2026-12-24).
Worktree: /home/scott/code/steelCompendium/worktrees/gh353, plugin branch `gh353`, cut from origin/develop `484c31e4`.

## The ticket, verbatim
> If you stop the compendium migration and then finish it, the second run lists the files the first run already moved under "no 7.0.0 counterpart", as if they had been left behind.
>
> **Steps:** start the migration, press Stop after some files have moved, run "Migrate compendium from the pre-7.0.0 layout" again, and read the window or the report note.
>
> **Expected:** files that are already at their 7.0.0 path are not listed, or are counted as already moved.
>
> **Actual:** they are counted and listed as files with no 7.0.0 counterpart. In a test with 25 files, 21 were moved before the stop, and the second run listed 22 files there: those 21 plus the one that belonged. No file is lost or moved wrongly; only the text is wrong.
>
> Agent notes:
> * `src/data/CompendiumMigration.ts`, `plan()`: any file whose current path is not a legacy path in the map goes to `unmapped`, including one already at a mapped 7.0.0 path.
> * Shown in the preview's count, the summary's "Left in place" list and the report note's "Left in place" section.
> * Older than #339, found in its review.

## Session note (dispatcher, 2026-12-24)
Scott is unavailable this session: the owner makes the calls, records them here and on the issue, and flags what he may want to veto. Never deploy, tag, release or publish. Land-ready goes to the dispatcher.

## Owner decisions (2026-12-24)
- D1. Classify by PATH, not by the recorded list of moved files: a file under the root at a path the map moves something TO is "already at its 7.0.0 path". The recorded list (`MigrationState.migrated`) is emptied by every real Sync and is written ahead of the moves, so it is neither complete nor exact. This changes text only, never what is moved or adopted (adoption stays on the recorded list, so a user's own note is still never claimed).
- D2. Counted, not listed: one line with the number in the preview, in the summary and in the report note. No path list (it can be about 2,000 lines nobody needs). No line when the number is 0, so a first run reads exactly as before.
- D3. The words say where the files ARE, not who put them there: "already at their 7.0.0 path". A user's own note that sits on a 7.0.0 path is counted there too; if it blocks a move, the "Not moved" list still names it.
- D4. The match ignores letter case in the FOLDER part only, the file name must match exactly. The engine reuses an existing folder's spelling (`ensureParentFolders` with the case index), so a file can land at `Movement/x.md` when the map says `movement/x.md`. The file name stays exact because `Movement/Burrow.md` is a real pre-7.0.0 page with no counterpart while `movement/burrow.md` is a 7.0.0 path (checked against the map: no pre-7.0.0 key or unmapped page collides under this rule).
- D5. No stylesheet change: shots, freeze and parity are not run locally (precedent #340, #339); CI's `shots-freeze` covers them. Lifecycle and full e2e are required locally.

## For Scott to veto
- D2 (a count instead of a list).

## Round log
- r1 (implementer, Sonnet) dispatched 2026-12-24.
- r1 DONE, head `ca1fc7f0` on `484c31e4`. tsc, lint, lint:review ok; jest 15966 / 2 skipped; the two migration e2e specs 33/33. Full e2e and lifecycle not run yet (planned after review).
- Ruling, follow-up "detect()/assessFolder() match 7.0.0 paths with exact folder case": DROP. A miss only means fewer hits towards a threshold of 20 (documented there as the safe direction).
- Ruling, follow-up "no count when nothing is left to move": DROP. No window opens and the Notice says nothing false.
- r2 (independent reviewer, Opus) dispatched 2026-12-24.
- r2 (independent review of `ca1fc7f0`) verdict LAND, returned inline (no report file; evidence copied here as `gh353-r2-*.txt`). 1500 random trees: moves, files, state and manifest identical on base and head. 16/16 mutations red. Letter-case rule checked against all 4017 old paths: 0 false hits.
- Ruling, L1 (docs/migrating-to-7.md says the report note names every file left alone; the engine's header comment says the same): FIX in r3.
- Ruling, L2 (after a real Sync, 1036 files the Sync wrote at 7.0.0 paths the map does not know are still listed as having no counterpart): DROP. Needs a Sync and then old files put back; text only; already better than before (3077 -> 1037). Say it on the issue.
- Ruling, I1 (a later run stopped before it did anything writes no note): DROP, same as a first run stopped at 0. I2 (a user's own note on a 7.0.0 path is counted, not named): accepted with D3, tell Scott with D2. I3 (commits not green alone): squash in r3.
- Ruling, P1 (pages landing in a folder that differs only in letter case are never adopted, Sync adds a second copy; same on base): out of scope, filed https://github.com/SteelCompendium/draw-steel-elements/issues/366.
- 2026-12-24: develop still `484c31e4`. r3 (r1 implementer resumed: L1, squash, full gates) dispatched. The L1 delta is text in one docs page and one comment; the owner reads it, no re-review.
- Dispatcher: #360 landed, dse develop is now `9117187e` (statblock labels). Baselines there: jest 15963 / 2 skipped, e2e 1038/1045, lifecycle 65/65. Order: rebase onto it and re-run the gates before land-ready. All r3 gates must be on the rebased head; anything measured on the old base does not count.
- r3 DONE, final head `e612bbf1` on `9117187e` (two commits, range-diff: only CHANGELOG context changed). Checked by the owner from the logs: jest 15971 / 2 skipped, full e2e 1038/1045 0 failed 564/564, lifecycle 65/65, no reruns. `styles.css` identical to baseline; shots, freeze, parity not run (D5). The post-review text delta (one docs passage, one comment) was read by the owner.
- LAND-READY reported to the dispatcher 2026-12-25. Next: dispatcher lands; owner fills LANDED_SHA in gh353-closing-comment.md, posts it, closes #353.

- 2026-12-25: LANDED, dse develop `e612bbf1`, workspace merge `947540a2`. Closing comment posted, #353 closed. Plugin CI run 51728771214 in progress then; the dispatcher watches it.
