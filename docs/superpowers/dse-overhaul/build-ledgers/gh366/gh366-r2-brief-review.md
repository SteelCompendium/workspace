# gh366 r2 — independent review

Read `gh366-brief-common.md`, `gh366-decisions.md` and `gh366-r1-implement.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh366/` first. You did not write this code. Review `origin/develop..gh366` in the worktree's plugin dir. Execute and probe, do not only read. Leave no change in the branch: probes and mutations go in a scratch clone (`git clone` of the plugin dir into your own scratch folder, `npm ci` there).

This code writes, moves and trashes files in users' vaults. The first question is always: can a file the user wrote be overwritten, trashed or claimed?

## Check
1. **The ticket**: reproduce on the base (`e612bbf1`), then on the head, with the real map and every pre-7.0.0 path under `Movement/` and `Negotiation/`. Count the copies after Sync.
2. **No data loss, fuzzed**: random trees (legacy files, user files at exact and differently spelled paths, odd root spellings, empty folders, both spellings present), random stops, simulated process death at each await, resumed runs, then two or three Syncs with changing releases; on the case-sensitive and the case-insensitive fake. Invariant: no byte the user wrote disappears except into the backup folder, and no user file enters the manifest. Compare with the base: any new loss is a blocker. Report losses the base already has separately.
3. **No change where no odd folder exists**: base and head give identical trees, state and manifest for random trees with only release spellings.
4. **Both engines agree** on the folder in every tree, including two odd spellings and after the vault's file listing order changes.
5. **State file**: an old state (no new field), a malformed one, a downgrade (old plugin reads the new state and manifest), a changed Destination, `forgetMovedPaths`.
6. **Phase 2 of Sync**: never trashes a file phase 1 handled; removed pages are trashed from the real folder; an edited one stays.
7. **D8**: the skip triggers only for a name that differs in letter case; every other write error still fails the Sync and saves no manifest.
8. **The race**: a user file appears at a destination between plan and move (exact spelling and different spelling). Is it adopted through the write-ahead record and then overwritten by the next Sync? Measure on base and head.
9. **Texts**: preview, summary and report note name real paths. CHANGELOG and docs are true. Plain English.
10. **Tests**: mutate the new code (exact-first removed, parent check removed, empty folders ignored, record written after the move, field not merged, blocked check on the map path, phase 2 guard removed, D8 widened) and say which test goes red; survivors are findings.
11. Speed of `applySync` and `plan` with about 3,100 files, base and head. Diff confined to the task.

Run jest, tsc, lint. Do not run the full e2e or lifecycle.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh366/gh366-r2-review.md`: at most 10 lines of summary with the verdict (LAND / FIX), then findings by severity with file:line, failure scenario and prescribed fix, then the evidence. Final text: verdict, findings in one line each, paths.

## Added after r1
- Head to review: `ab87d7ce`. r1 calls 1 to 4 and the rulings are in the ledger; challenge them if you disagree.
- 12. Move time: a destination found occupied is dropped from the record. Can that drop a path the plugin really moved earlier (a resumed run, a second source for the same destination), so that a moved page is no longer adopted?
- 13. A move that fails, or whose source vanished, stays in the record: measure whether a user file put at that path later is adopted and overwritten by the next Sync, on base and head, and prescribe the smallest safe fix. It must not lose the adoption of a file that did move before a process death.
- 14. The Destination changed from `Notes` to `Notes/DS Compendium` (and the reverse), old and new key naming one file: compare base and head.
- 15. `[SYNC-M38]` fails on the old code at its first assertion only. Show that the later assertions (one copy, updated text) can fail too, for example by mutating only the Sync half.
