# gh339 decisions ledger

Ticket: GitHub SteelCompendium/draw-steel-elements#339 (label `bug`, no comments at 2026-12-24).
Worktree: /home/scott/code/steelCompendium/worktrees/gh339-migration-report-links, plugin branch `gh339-migration-report-links`, cut from origin/develop `e3815d85` (7.0.7).

## The ticket, verbatim
> After #336 the migration window is correct about Obsidian's "Automatically update internal links" setting, but the report note the migration writes into the vault still says "Obsidian updated the links in your notes" whatever the setting or the user's answer (`src/data/CompendiumMigration.ts`, around line 820).
>
> **Steps:** turn "Automatically update internal links" off (or answer "Do not update"), run the migration, open the report note.
>
> **Expected:** the note says links were updated only when they were; otherwise it says they were not and how to fix them.
>
> **Actual:** the note always says the links were updated.
>
> Found in review of #336 (#274).

## Session note from Scott (2026-12-24, relayed by the dispatcher)
He is at work and can answer few design questions: the owner makes the call wherever the ticket and conventions allow. Land-ready goes to the dispatcher; never tag or release.

## Owner decisions (2026-12-24)
- D1. One reading of the setting. The window already reads it in the Move click (#336); that value is passed through `callbacks.run` -> `main.ts` -> `ExecuteOptions` -> `MigrationReport.linksAutomatic`. The engine does not read the setting itself. Omitted = `null` = unknown (never claims "updated").
- D2. The note uses the same three cases and the same sentences as the window's summary (on / off when the move started / could not be read), from one shared function. The plugin cannot see which answers the user gave to Obsidian's prompts, so in the off case the note says "only if you told it to", as the window does (#336), not a flat "were not updated".
- D3. "How to fix them": in the off and unknown cases the note explains the fix and ends with a full list of old path -> new path for every moved file, because without it the user cannot look up where a broken link should point. Not added when the setting was on (up to about 2,000 lines nobody needs).
- D4. Nothing moved: no sentence about links, no list.
- D5. The end-of-run Notice (`main.ts` `announceMigration`) makes the same false claim ("Links in your notes were updated by Obsidian."): fixed here, same defect. 
- D6. `describePlan` ("Obsidian rewrites links to every moved file") is used only by tests: left alone, dropped.
- D7. No stylesheet change, so shots, freeze and parity are not run locally (precedent #340); CI's `shots-freeze` covers them. Lifecycle and e2e are required locally.

## Round log
- 2026-12-24, dispatcher: develop moved `e3815d85..76b5d63a` (#288, docs-only: docs/rolling.md, docs/Media/rolling-settings.png, visual-harness/docs-manifest.mjs); workspace main `72ed6458`. Rebase before land-ready; battery baselines unchanged.
- r1 (implementer) DONE: `5e0ace54` + `beefde5c` on `76b5d63a`. tsc/lint clean, jest 15860/2 skipped, e2e run 1: 3 failed (AUTH-G16, INIT-W09, INIT-W10) at load up to 35, run 2: 1027/1034 ok, 0 failed. Owner read the real notes (on/off): correct.
- Ruling, follow-up "getting-started.md:77 and compendium-sync.md:103 say Obsidian rewrites your links without the setting": FOLD into the fix round (same false promise, two clauses).
- Ruling, follow-up "stopped run's Notice says nothing about links": DROP. It claims nothing false, points at the note, and its job is "finish before syncing".
- r2 (independent review at `beefde5c`) FIX: MEDIUM-1 (fix advice breaks Markdown-style links with spaces), LOW-1 (a link by name can open the backup copy), LOW-2 (note after stop + finish overstates its scope). 14/14 mutations red. Window text identical 12/12. The 3 failures of e2e run 1 judged load flakes (9/9 pass on branch, 9/9 on base). 2,036-file run: note 280 KB, opens in 120 ms; no links or tags created. Review came inline, no file.
- Ruling: fix all three (r3), plus the two docs clauses already folded.
- Ruling, INFO findings (all older than this change): resumed run lists already moved files under "no 7.0.0 counterpart" -> GitHub issue; Escape mid-run shows "compendium left as it is" after files moved -> GitHub issue; a run that throws writes no note -> DROP (rare, and the failure window already explains it); list prints planned letter case of an existing folder -> DROP (links resolve either way).
- Filed https://github.com/SteelCompendium/draw-steel-elements/issues/353 (resumed run's "no 7.0.0 counterpart" list; out of scope here). The Escape finding is already open as #269, not filed again.
- 2026-12-24, dispatcher: develop moved 76b5d63a..480d0381 (#266, plugin CODE + tests). CURRENT now: jest 15886/2 (346+1 suites), e2e 1031/1038 ok 0 failed 7 known-bug 564/564, lifecycle 65/65. Rebase required.
- r3 so far at `e1114099`: jest 15868/2, full e2e 1027/1034 0 failed 564/564, lifecycle parts 1-5 all green (57/57), part 6 running.
- Ruling (owner): #266 and this change share no file, so parts 6 and 7 finish on `e1114099`, then rebase onto `480d0381` and run tsc, lint, lint:review, jest, the FULL e2e and lifecycle part 2 (the sidebar scenarios, the code #266 changed) on the rebased head. The other six lifecycle parts are not repeated: 65/65 was measured on #266's head and on ours separately. Say this plainly in the land-ready report.
- 13:42 after the usage-limit cut-off, checked from logs: lifecycle 65/65 on `e1114099` (parts 1-7 all exit 0). Worktree clean, not yet rebased. Implementer resumed for the rebase onto 480d0381 and final gates; reviewer resumed for r4.
- r4 (re-review of `beefde5c..e1114099`) LAND. All four link forms repaired by following the note literally in real Obsidian. 10/11 mutations red. Rebased head `6b46a9f1`: range-diff identical.
- Ruling: LOW (no test for a declined offer) -> fold, one unit test, after the full gates. INFO (earlier run with the setting on has no list in its note) -> DROP: its links were updated by Obsidian.
- dispatcher: develop moved 480d0381..1ca93051 (SC-745, Markdown only). Rebase after the long gates on `6b46a9f1`; e2e and lifecycle results carry over if the built main.js/styles.css hashes match.
- Rebased head `6b46a9f1`: tsc/lint/lint:review ok, jest 15912/2 (expected number). Full e2e RED: 1028/1038, 3 failed (INIT-W10, POOL-C08, POOL-E06), load up to about 22. Ruling: not a pass; the failed tests are repeated alone and the full e2e is run again on the final head (after the rebase onto `1ca93051` and the unit test). If it is red again, stop and look into it, no re-running until green.
- r3 DONE. Final head `ceb80e08` on `1ca93051`, checked by the owner from the logs: jest 15913/2, full e2e 1031/1038 0 failed 564/564, lifecycle part 2 16/16 on `6b46a9f1` with identical built files, 65/65 on `e1114099`. The 3 red ids passed 9/9 alone; noted on #325. The commit after the re-review is one jest test (red under the reviewer's mutation).
- LAND-READY reported to the dispatcher 2026-12-24. Closing comment draft and landing text are in this folder.
