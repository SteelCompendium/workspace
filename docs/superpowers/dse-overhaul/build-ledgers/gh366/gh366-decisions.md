# gh366 decisions ledger

Ticket: GitHub SteelCompendium/draw-steel-elements#366 (labels `bug`, `Compendium Sync`, `priority: low`; no comments at 2026-12-25).
Worktree: /home/scott/code/steelCompendium/worktrees/gh366, plugin branch `gh366`, cut from origin/develop `e612bbf1`.

## The ticket, verbatim
> When you migrate a compendium from an older pre-7.0.0 release, a few pages keep their old text for good, and Sync adds a second copy of each next to them.
>
> This happens to pages whose new folder has the same name as an old one except for capital letters, such as `movement/` and `Movement/`. Your links point to the moved page, so they open the old text.
>
> **Steps** (Linux, or any disk where `Movement` and `movement` are two folders): have a compendium from a release that still had a top-level `Movement/` or `Negotiation/` folder, run the migration, then Sync.
>
> **Expected:** each moved page is updated by the Sync.
>
> **Actual:** the page is moved to `Movement/climb-or-swim.md`, and the Sync creates `movement/climb-or-swim.md` beside it. In a test with the files of release `patron4.20250127200015`, 171 files moved and 16 of them ended up this way. No text is lost.
>
> The last pre-7.0.0 release does not have these folders. It can still happen there if you made a folder yourself with such a name, such as `Career/`.
>
> Agent notes:
> * `execute()` moves the file to the path `ensureParentFolders()` returns, which reuses the spelling of an existing folder, but records the path from the map (`recordWindow`, write-ahead). `reconcile()` looks the recorded path up with its exact letter case, finds nothing and does not adopt the file, so the next Sync treats the 7.0.0 path as new.
> * On a disk that ignores letter case (macOS, Windows), a simulated Sync threw `File already exists`. Not tried on a real one.
> * The same lookup covers the compendium folder itself: with both `DS Compendium/` and `ds compendium/` in the vault, files can be moved into the other one.
> * Possible fix: record and adopt the path the file really landed at, and have Sync reuse the same folder spelling.
> * Measured with unit-test probes on the fake vault at `484c31e4`, not in a real Obsidian. Found in the review of #353, which does not change it.

## Session note (dispatcher, 2026-12-25)
Scott is unavailable this session: the owner makes the calls, records them here and on the issue, and flags what he may want to veto. Never deploy, tag, release or publish. Land-ready goes to the dispatcher.

## Owner decisions (2026-12-25)
- D1. Keep reusing the existing folder's spelling (`Movement/`), on every disk. Not "make a second folder on Linux": two folders that differ only in letters break as soon as the vault is copied or synced to a Mac, Windows or Android device. Sync learns the same rule, so the migration and Sync always agree.
- D2. One rule for picking a folder, shared by both engines: segment by segment, the exact spelling wins if that folder exists; otherwise an existing folder under the SAME parent that differs only in letter case (several: the first in plain string order, so both engines pick the same one); otherwise create the exact spelling. Empty folders count. The file name always matches exactly.
- D3. The compendium folder itself is never swapped for another spelling: Sync uses the Destination exactly as set, and the exact-first rule keeps the migration in its own folder when both `DS Compendium/` and `ds compendium/` exist.
- D4. Manifest keys and `MigrationState.migrated` stay the release's own paths (`movement/climb-or-swim.md`). The place on disk is worked out from the vault's folders. No manifest schema change; an older plugin version can still read both files.
- D5. The migration records where a file lands when that differs, in a new OPTIONAL state field, and `reconcile()` adopts from that record only. It never guesses by letter case from an old state file: a user's own `Movement/x.md` could be the reason an old move failed, and adopting it would let Sync overwrite it. Safety over repair.
- D6. A user's own file at the landing path blocks the move (listed under "Not moved"), at plan time and at move time. Paths shown to the user are where the file really is.
- D7. In Sync, a file at the resolved path that the manifest does not know is the user's: skipped and reported, as at an exact path today.
- D8. On a disk that ignores letter case, an existing `Movement/Burrow.md` makes creating `burrow.md` fail; that one page is skipped and reported, the Sync goes on.
- D9. Vaults that already have two copies are not repaired: the old copy is not in the manifest, so it counts as the user's file.
- D10. No stylesheet change: shots, freeze and parity are not run locally (precedent #353). Lifecycle and full e2e are required locally.

## For Scott to veto
- D1 (one folder with the old capital letters, instead of a second lower-case folder).
- D9 (no automatic clean-up of vaults that already have both copies).

## Round log
- r1 (implementer, Sonnet) dispatched 2026-12-25.
- r1 DONE (with concerns), head `ab87d7ce` on `e612bbf1` (`ca9d4d31` fix + tests, `ab87d7ce` docs). tsc, lint, lint:review ok; jest 16017 / 2 skipped (+46); sync e2e specs 112/115, 0 failed, 3 known-bug. Real Obsidian 1.14.4 resolves `movement/climb-or-swim` to `Movement/climb-or-swim.md`. Full e2e and lifecycle not run yet (planned after review).
- Ruling, r1 call 1 (a release holding both `a.md` and `A.md` still fails the Sync on a letter-case-blind disk): ACCEPT, an existing test pins it.
- Ruling, r1 call 2 (a file found at the landing path at move time is dropped from the record, so it is never adopted): ACCEPT; it closes a data-loss race that the base also had. To be probed in r2.
- Ruling, r1 call 3 (Sync's skipped / kept lists show the path on disk): ACCEPT, follows D6.
- r1 call 4 (Destination changed from `Notes` to `Notes/DS Compendium`: phase 2 no longer trashes a file phase 1 handled): untested; r2 must measure it.
- Ruling, r1 follow-up "a failed or vanished move stays in the record": FOLD into the fix round (same data-loss class as call 2), after r2 measures it.
- Ruling, r1 follow-up "backup folder name checked with exact letter case": DROP. Copies are never written over an existing file; a clash means the page is not moved.
- Ruling, r1 follow-up "`assessFolder` compares with exact letter case": DROP, same ruling as #353: a miss only means no trash offer, the safe direction.
- r2 (independent reviewer, Opus) dispatched 2026-12-25.
- r2 (independent review of `ab87d7ce`) verdict FIX, returned inline; evidence in `gh366-r2-evidence/`. The ticket is fixed (16 of 16 real pages: one updated copy). BLOCKER B1: a path the migration claimed but never moved is now adopted at `Movement/x.md`, and the next Sync overwrites a user's file there (failed move, vanished source, stopped run, process death). The base does the same at exact paths (`career/x.md`), so this data loss already exists in released versions.
- Ruling, B1: FIX for both spellings, exact path included, although the exact-path half is older than this ticket: same lines, same record, and it destroys the user's text. Based on the reviewer's `prototype.patch`, not copied: it reads the manifest's keys without checking which folder the manifest belongs to, and it leaves claims behind when the run throws part-way. Residual accepted: the process dies after a move and the user edits the moved page before the next Sync.
- D5 amended: when a landing path is recorded, `reconcile()` adopts only from it, never from the exact path.
- Ruling, L1 (a release that changes only the capitals of a FILE name makes the page disappear until the next Sync, letter-case-blind disks only): DROP. Compendium file names are all lower case; on the base that Sync fails outright.
- Ruling, L2 (guards without a test): FIX, add the tests. L3 (docs promise too much when the user later makes the exact folder): FIX in the docs. L5 (wrong path in a message when an old manifest's root is `/`): FIX.
- Ruling, L4 (moved with an older plugin version, first Sync after the upgrade: the page is skipped and reported, not copied): ACCEPT (D5); tell Scott. I1 (Destination changed between `Notes` and `Notes/DS Compendium`): ACCEPT, nothing is lost. I2: no action.
- r3a (r1 implementer resumed: B1, L2, L3, L5) dispatched 2026-12-25. Then r4: scoped re-review by a FRESH reviewer (the fix is based on r2's prototype), then the final gates.
- r3a DONE, head `93b00453` (three fixup commits on `ab87d7ce`). jest 16105 / 2 skipped; sync e2e 112/115, 0 failed, 3 known-bug; new tests 63 of 128 red on `ab87d7ce`. Probe rows losing user text (of 48): base 26, `ab87d7ce` 31, head 0. Fuzz, 1800 trials: base 341, `ab87d7ce` 224, head 4, all four the accepted residual (implementer's reading; r4 checks it).
- Ruling, r3a concern (process death before a move, then the user renames the old page onto its new path by hand and edits it before any Sync): ACCEPT, joins the residual. On disk it cannot be told apart from a move the plugin made. No reconcile at plugin load: it would not close it.
- Ruling, r3a follow-up (a run that throws in the move phase clears `incomplete`, so the migration is not offered again): r4 checks whether anything in the loop can really throw. If yes, fold; if no, drop.
- r4 (scoped re-review, fresh Opus reviewer) dispatched 2026-12-25.
- r4 (scoped re-review of `93b00453`) verdict FIX, returned inline; evidence in `gh366-r4-evidence/`. For runs made by the new code the rule holds (about 7,700 interrupted or failing cases; fuzz 3,000 trials: base 526 losing, `ab87d7ce` 327, head 11, all 11 the accepted residual). One hole, M1: a state file left by 7.0.7 (failed move, Stop, crash) still hands a user's own note to the first Sync after the update (12 of 18 upgrade cases).
- Ruling, M1: FIX. A state without `pending` was written by an older version: a claim is dropped when any old path the map gives for that page still exists. New records always carry `pending`, if empty.
- Ruling, L1 (a failed state write inside `reconcile` blocks the manifest write), L2 (one guard without a test), L3 (an entry whose old file is already gone is claimed): FIX, all small and in the same lines.
- Ruling, r3a follow-up (a throw clears `incomplete`): DROP, only the caller's callbacks can throw there and the window's cannot in practice.
- Ruling, r4 I1 (a file put back at its old path after a crash: the moved page is skipped and reported): ACCEPT, safe direction. I2 (Sync without migrating, delete the new pages, then migrate: pages kept as "you edited"): DROP, older than this ticket, nothing lost, and the message's own advice (delete and Sync again) repairs it. I3, I4: DROP, very unlikely, same on base.
- r5 (r1 implementer resumed: M1, L1, L2, L3, rebase, squash) dispatched. Then r6: the r2 reviewer reads this delta only (it wrote neither this code nor r4's prototype), then the final gates.
- r5 DONE, base `e612bbf1`, pre-squash `7b9abfb6`, head `5c132d86` (two commits, same tree). jest 16170 / 2 skipped; sync e2e 112/115, 0 failed, 3 known-bug; upgrade cases losing user text 12 of 27 on `93b00453`, 0 of 27 on head; new-guard mutants 14 of 14 killed.
- Ruling, r5 question (downgrade to 7.0.7, a failed or stopped migration there, upgrade again): ACCEPT, three unlikely steps, one of them unsupported.
- r6 (r2 reviewer resumed, r5 delta only) dispatched 2026-12-25.
- Dispatcher, 2026-12-25: #334 landed, dse develop is now `bc8497dd` (baselines there per its owner: jest 15997 / 2 skipped, e2e 1038/1045, lifecycle 65/65). Rebase onto it and re-run the gates before land-ready. Order: r6 finishes on `5c132d86` (it reviews a fixed delta in its own clone), then r7 rebases and runs every gate on the rebased head. Gates measured on `e612bbf1` do not count for landing.
- r6 (r2 reviewer, delta `93b00453`..`5c132d86`) verdict LAND, returned inline; evidence in `gh366-r6-evidence/`. Runs made by the new code: 0 lost in 7,748 exhaustive cases. 7.0.7 leftovers: 0 of 27 upgrade cases; remaining exhaustive losses are pages whose old file was already gone.
- Ruling, r6 F1 (a note 7.0.7 already wrote into its manifest, by a Sync that opened the migration window, is still overwritten): ACCEPT, no code fix. It cannot be told apart from a page 7.0.7 really moved, and dropping such entries would freeze moved pages (1,126 of 2,058 pages have several old paths). The CHANGELOG sentence is corrected; tell Scott.
- Ruling, r6 F2 (four guards without a protecting test): FIX in r7, tests only. F3: no action. F4 (direct call of the Sync service during a run, same on the base): DROP, the Sync command offers the migration window instead (by reading).
- r7 (fresh implementer: F1 text, F2 tests, rebase onto `bc8497dd`, final gates) dispatched 2026-12-25. Delta after r6 is tests and one CHANGELOG sentence: the owner reads it, no re-review.
- r7 DONE: base `bc8497dd`, final head `2a920d51` (`5cb91fca` fix + tests, `2a920d51` docs + CHANGELOG). Checked by the owner: product code, e2e and docs diff identical to the reviewed `5c132d86`; the added tests and CHANGELOG sentence read; logs read. jest 16202 / 2 skipped, full e2e 1039/1046 0 failed 7 known-bug 564/564, lifecycle 65/65, nothing rerun. No stylesheet change; shots, freeze, parity not run (D10).
- LAND-READY reported to the dispatcher 2026-12-25. Next: dispatcher lands; owner fills LANDED_SHA in gh366-closing-comment.md, posts it, closes #366.
- 2026-12-25: LANDED, dse develop `2a920d51`, workspace merge `8c9886cd`. Closing comment posted, #366 closed. Paste text for dse-verify: `gh366-dse-verify-paste.md`. Plugin CI run 51771377537 in progress then; the dispatcher watches it.
