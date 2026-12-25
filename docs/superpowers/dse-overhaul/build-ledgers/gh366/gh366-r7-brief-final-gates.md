# gh366 r7 — review fixes (if any), rebase, final gates

Common rules: `gh366-brief-common.md`. Ledger: `gh366-decisions.md`.

1. Two changes on `5c132d86`, no product code:
   - **CHANGELOG**, second #366 entry, last sentence becomes exactly: "This also holds for a migration you ran with 7.0.7 or earlier, as long as the page's old file is still in its old place and you have not pressed Sync since you wrote the note."
   - **Four tests** in `test/dom/framework/syncCompendiumFolderCase.test.ts` (or where the neighbours are), each green on head and red under its mutation in a scratch clone (line numbers are `src/data/CompendiumMigration.ts` at `5c132d86`; probes in `gh366-r6-evidence/zzR6b.test.ts`):
     - `:910` a page with two old files, only the second still there (mutation: check only the first old path);
     - `:817` the "file is back" case at an exact path, `career/...` (mutation: remove the save before the move);
     - `:815` process death just before that late move, then a user note (mutation: no `pending` entry for the late claim);
     - `:924` an older record: `reconcile`, then the user renames the old page by hand and edits it, then Sync (mutation: do not save dropped claims for older records).
   If a test is red on head, stop with NEEDS_CONTEXT: do not change product code.
2. `git -C <plugin dir> fetch origin`, rebase onto `origin/develop` (`bc8497dd` or later; #334 landed there). Report the base sha. Keep both sides of a CHANGELOG conflict, #366 above #334. Show with `git range-diff` that nothing else changed. If any other file conflicts, stop with NEEDS_CONTEXT. `npm ci` again only if `package-lock.json` changed.
3. Two commits, each passing tsc: (a) fix + tests, (b) docs + CHANGELOG. No attribution trailers. Verify the tree is unchanged by the re-ordering.
4. On that final head, in this order, each red reported with its lines, no rerun until green:
   - tsc, `npx tsc -p e2e`, lint, lint:review, jest (expected 16196 passed / 2 skipped: 15997 at `bc8497dd` + 199 new here + the tests you add; explain any other number), build with sha256 of `main.js` and `styles.css`. #334 changed `styles-source.css`, so the old `styles.css` hash no longer applies: show instead that `git diff origin/develop..gh366 -- styles-source.css` is empty.
   - full e2e under the lock: baseline `1038/1045 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, plus the new `SYNC-M38`, so `1039/1046 ok, 0 failed, 7 known-bug` is expected.
   - lifecycle, all seven parts, one lock per part: 21, 16, 9, 4, 7, 4, 4. Only the known `G-S61` lines (#365) may be rerun, once, and both runs reported.
   - Record `uptime` before each.
5. Report `gh366-r7-final-gates.md` in the ledger dir, logs copied there with the prefix `gh366-r7-`. At most 10 lines of summary first.

Notes: remove a built `main.js` / `styles.css` at the plugin root before jest and at the end. The full e2e and each lifecycle part can exceed the 10-minute tool limit while queueing for the lock: start those with `nohup`, log and exit code to per-run unique files, and poll with short sleeps in the foreground until the exit-code file exists. Never end your turn while one is running. Check `uptime` first; above load 15, wait a while and say so. If `origin/develop` moves again while you work, finish the running gate, then stop and report.
