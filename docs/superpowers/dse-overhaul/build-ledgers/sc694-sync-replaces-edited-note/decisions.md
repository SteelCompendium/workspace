# SC-694 decisions ledger

Ticket: SC-694 "Sync replaces a compendium note you edited, keeping no copy and giving no warning"
(High, DSE 7.0.0, Bug + DSE Plugin). Owner: Opus 5.5 ticket-owner (Scott asked this session for
Opus 5.5 owners instead of Fable). Dispatcher session e255a3cd-5cdb-4dc4-83be-b58e80eb1057.
Worktree: /home/scott/code/steelCompendium/worktrees/sc694-sync-replaces-edited-note (branch
sc694-sync-replaces-edited-note in every submodule). Base: dse develop 17187e4c, superproject
ddda07ec (contains origin/main 841989ac).

Baselines at 17187e4c (SC-706 r8, measured): jest 15018 passed / 2 skipped fresh; e2e full 936/956
ok, 0 failed, 20 known-bug, coverage 540/540; sync element 91/102 ok, 11 known-bug; lifecycle 64/64;
styles.css sha 50436d6b…37e98 (shots 636 / freeze 280/280 / parity 0/0/24 carry when byte-identical).

## Scott rulings

**S1 (2026-12-10, given in the dispatcher session, relayed verbatim by the dispatcher):**
> "sc-694: keep and land as-is.  File a new ticket to resolve later"

Owner reading: D1 (option A, keep the edited note) is accepted for landing as built; the design
question (keep vs replace-with-backup, and kept notes no longer getting release fixes) goes to a new
Backlog ticket to revisit later. Ticket: see O14.

## Ticket text (the spec), quoted

> If you edit a note that Sync installed, the next Sync that updates that note replaces your version
> with the release's version. The plugin keeps no copy. The Notice says only "1 updated".
>
> **This is how the sync was specified** (an existing test pins it as "spec-sanctioned"). The ticket
> asks whether to keep it.
>
> **Expected (to decide):** your text survives somewhere. Options: keep the edited note and report it
> as kept, or write the new version and put your version in a backup folder, as the migration
> already does.

SC-441 marker [BUG-1] (jest `test.failing` in `test/dom/framework/syncCompendiumBugs.test.ts`)
asserts only that the user's bytes survive somewhere, not a design.

## Scope (owner)

Out of scope — other tickets queued in the same code, do not fix: SC-695, SC-698, SC-702, SC-357,
SC-653, SC-696..SC-701, SC-703, SC-708, SC-709. Only SC-694's markers move.

## Rounds

- 2026-11-27 r1 design survey dispatched (orchestration:reviewer), brief
  `sc694-brief-r1-survey.md`, to ground the options for Scott's ask.
- 2026-11-27 r1 survey DONE (orchestration:reviewer a84f4fc11036eb45f), report
  `sc694-r1-survey-report.md`. Recommends A1. New fact: edited + release UNCHANGED is also
  overwritten on every Sync (matrix row `compendiumSyncMatrix.test.ts:73`, pinned "current
  behaviour: BUG"). `docs/compendium-sync.md:55-57` already promises "upstream files you've edited,
  are left alone". Option B hazard: backup copies keep `scc:` frontmatter → vault-wide last-wins SCC
  index (`SccResolver.ts:189-205`) can resolve to the backup; duplicate basenames.

## Owner rulings (2026-11-27) — pending Scott's confirmation on the ticket

**D1. Option A, variant A1.** Same-root managed file whose current hash ≠ the hash the old manifest
recorded (the user edited it): Sync never writes it. The manifest keeps the RECORDED hash
(`oldManifest.files[rel]`), so the note stays managed: edits keep being detected, a later upstream
removal goes to `keptModified` as today, and if the user reverts to the installed bytes updates
resume. Unedited files update exactly as today. Reason: matches the published docs, the
removed-upstream arm and the SC-706 skip; option B pollutes the SCC index.
**D2. Both edited rows.** (i) edited + release changed (incoming ≠ recorded): keep, new report
bucket `keptEdited`, reported to the user. (ii) edited + release unchanged (incoming = recorded):
no write, counted unchanged, not reported (nothing withheld).
**D3. Reporting.** Summary Notice gains ", N kept (you edited them)" only when N > 0. A separate
Notice for `keptEdited` names the notes (basename without `.md`, up to 5, then "and N more") and
gives the way out: delete the note and Sync again to get the release version. The full list also
goes to the console payload under its own key. No report note in the vault. The existing "skipped
to protect your changes" Notice stays for the other three skip reasons only.
**D4. Migration unchanged.** Migration adopts at current bytes; its "the next sync replaces them"
text stays true. Reword `docs/migrating-to-7.md:156-158` so it no longer calls replacement "the same
rule that has always applied".
**D5. Survey sub-decision (c)** (SC-706's changed-root edited skip → A1 recording): dropped. The
user sees the same behaviour either way (file kept; delete + Sync re-installs); no ticket.
**D6. Markers.** Flip F1 pin (`compendiumSync.test.ts:284`), matrix row `:73` (+ per-cell recorded
hash at `:103`), `[BUG-1]` (`syncCompendiumBugs.test.ts`: delete the plain current-behaviour test at
`:47`, drop `.failing` at `:54`), e2e `knownBug('SC-694')` [SYNC-K03] → plain test. No other
ticket's marker moves.
- 2026-11-27 r2 implementer dispatched (orchestration:implementer a07ec3404ce4c614e), brief
  `sc694-brief-r2-implementer.md`, building D1–D4/D6 in parallel with Scott's ask. r3 review goes
  to a fresh orchestration:reviewer (not a07ec…; not the survey author a84f… either, preferred).
- 2026-11-27 ask posted to Scott (comment `sc694-comment-ask.md`), ticket → In Progress + Needs Review.
- 2026-11-27 r2 DONE: dse head 50c183a3 (a928eb2c code+jest, cbffa6d1 e2e incl new [SYNC-S04],
  50c183a3 dse CHANGELOG + migrating-to-7 reword) on 17187e4c; superproject cf86c31a (workspace
  CHANGELOG + pointer bump). tsc/lint clean; jest 15029/2 fresh (+11); e2e full 938/957 ok, 0
  failed, 19 known-bug, 540/540; sync 93/103 ok 10 known-bug; lifecycle 64/64 (7 parts);
  styles.css identical (shots/freeze/parity carry). Docs compendium-sync/SettingsTab/getting-started
  true as written.
**O1.** r2 follow-up (`docs/compendium-sync.md` could name the kept Notice + way out) → FOLD into
  the next fix round (or a docs-only touch if review is clean). Small, same area.
- r3 review dispatched to a fresh orchestration:reviewer, brief `sc694-brief-r3-reviewer.md`,
  review head 50c183a3. Fix-round target: implementer a07ec3404ce4c614e.
  r3 reviewer agent a126ec616b07e79cc (not the r2 author, not the survey author).

## Owner rulings on the r3 review (2026-11-27)

r3 verdict FIX REQUIRED at 50c183a3 (commit messages only; code ready): 0 C, 0 H, 2 M, 3 L, 5 INFO.
Gates re-measured identical to r2. jest caught 14/14 mutants; e2e missed record-incoming-hash.
Report `sc694-r3-review-report.md`.

**O2. MEDIUM-1 FOLD.** Strip `Co-Authored-By: Claude …` and `Claude-Session:` trailers from every
branch commit (Scott's ~/.claude/CLAUDE.md: "Never include co-authoring trailers or any Claude/AI
attribution in commit messages"; it overrides any harness attribution reminder). Rebuild the dse
commits on 17187e4c with identical trees; superproject commit = CHANGELOG only, submodule pointer
left UNSTAGED for wt-finish (SC-706 precedent). Verify trees byte-identical and
`git log --format=%(trailers)` empty on every branch commit.
**O3. MEDIUM-2 → filed SC-710** (High, Backlog, DSE 7.0.0, related SC-694): migrated + edited note
trashed on the second Sync after upstream removal (reconcile re-adopts). Pre-existing at 17187e4c.
OUT OF SCOPE for SC-694. Note D1's reason line ("a later upstream removal goes to keptModified as
today") holds for the first Sync only in migrated vaults; SC-710 owns the rest.
**O4. LOW-1 FOLD:** "(you edited it)" when N === 1, regexes updated.
**O5. LOW-2 FOLD:** when a name repeats within the kept list, show `parent/name` for those entries.
**O6. LOW-3 FOLD:** SYNC-S04 syncs v2 a second time before deleting; assert kept Notice again and
bytes unchanged.
**O7. INFO:** CRLF/trailing-newline-only difference counts as an edit → one line in the O1
`docs/compendium-sync.md` addition. Changelog "still replaced by the first Sync" exceptions → drop
(both exceptions keep the user's bytes; no harm, wording stays simple). Rest of INFO: no action.
**O1 restated:** `docs/compendium-sync.md` names the kept Notice and the delete-and-Sync-again way
out (plus O7's line).

- r4 fix round: resume implementer a07ec3404ce4c614e. r5 scoped re-review: reviewer a126ec616b07e79cc.
- 2026-11-27 r4 DONE: dse head 614ae1b7 (27f1b40a, 85e91cf7, 68db1114 = r2 rewritten, trees
  identical; 47391f99 O1/O4-O7; 614ae1b7 drive-by: kept list sorted by path — Phase 1 settles in
  parallel, order was unstable); superproject 7c04393a on ddda07ec (CHANGELOG only, pointer
  unstaged). Owner verified: no trailers on any branch commit. jest 15030/2 fresh; e2e full 938/957
  ok 0 failed 19 known-bug 540/540; sync 93/103 ok 10 known-bug; styles.css identical.
- r5 scoped re-review → reviewer a126ec616b07e79cc, delta 50c183a3-equivalent (68db1114)..614ae1b7.

## Owner rulings on the r5 re-review (2026-11-27)

r5 at 614ae1b7: LAND-READY, 0 C/H/M, 1 LOW, 3 INFO. Trees identical, no trailers, O4/O6/sort correct
and mutant-killed (record-incoming-hash now fails SYNC-S04). Gates identical to r4. Report
`sc694-r5-rereview-report.md`.

**O8. R5-LOW-1 FOLD:** O5's parent/name still collides in real data (`fury/level-2/perk` vs
`summoner/level-2/perk` → "level-2/perk" twice; 399/667 shared-basename files collide at
parent/name). Show the shortest path suffix unique within the kept list; fix the doc comment.
Test with the r5 probe R2 pair and a 3-deep collision.
**O9. R5-INFO-1 FOLD:** assert the exact sorted `keptEditedNotes` console array.
**O10. R5-INFO-2 FOLD:** `docs/compendium-sync.md` "edited since the last sync" → "edited since Sync
installed it". INFO-3: no action.
- r6 fix round: implementer a07ec3404ce4c614e (no trailers). r7 scoped re-review: a126ec616b07e79cc.
- 2026-11-27 r6 DONE: dse head 1eb38754 (O8 shortest unique suffix, O9, O10), no trailers; superproject 7c04393a unchanged. jest 15031/2 fresh; sync 93/103 ok 10 known-bug; styles.css identical. r7 scoped re-review → a126ec616b07e79cc.

## Owner rulings on the r7 re-review (2026-11-27)

r7 at 1eb38754: LAND-READY, 0 C/H/M, 1 LOW, 1 INFO. O8 unique over all 3093 shipped paths; O9/O10
correct; mutants killed. jest 15031/2, sync 93/103 ok 10 known-bug, styles.css identical. Report
`sc694-r7-rereview-report.md`.
**O11. R7-LOW-1 FOLD:** `keptNoteNames` is quadratic on the UI thread (3093 kept → ~2.25 s freeze;
plausible after a whole-vault reformat by another plugin). Same output, linear-ish: count suffixes
per depth in one Map (O(n × depth)), or compute names only for the ≤5 shown, checked against the
whole list. Add a jest timing guard only if it is not flaky (e.g. 3000 paths well under 200 ms);
otherwise a correctness-equivalence test old-vs-new over a generated list.
**O12. R7-INFO-1 drop:** shipped tree has no extension-less files.
- r8 fix round: implementer a07ec3404ce4c614e. r9 scoped re-review: a126ec616b07e79cc.
- 2026-11-27 r8 DONE: dse head dcfc44be (O11: per-depth suffix Map, 1083 ms → 12 ms on 3093 paths, 3200-case equivalence 0 diffs; +2 jest incl 300 ms guard), no trailers. jest 15033/2 fresh; sync 93/103 ok 10 known-bug; styles.css identical. r9 scoped re-review → a126ec616b07e79cc.

## r9 re-review → LAND-READY (2026-11-27)

r9 at dcfc44be: LAND-READY, 0 C/H/M, 1 LOW, 2 INFO. Output identical to 1eb38754 (3093 real paths +
5000 fuzz, 0 diffs); 1249 ms → 12 ms; guard catches the quadratic mutant (719-890 ms); export leaks
nothing. jest 15033/2 fresh, sync 93/103 ok 10 known-bug, styles.css identical. Report
`sc694-r9-rereview-report.md`.
**O13.** R9-LOW-1 (300 ms guard headroom ~2.4x) → drop: the guard passed under dse-verify's 1-core /
11-worker load repro at 126 ms max, and `xvfbOwned.test.ts:148` is the precedent. INFO-1/2: no action.

LAND-READY: dse `sc694-sync-replaces-edited-note` @ dcfc44be on develop 17187e4c (7 commits, no
trailers); superproject @ 7c04393a on ddda07ec (workspace CHANGELOG only; submodule pointer unstaged
for wt-finish). Gates: tsc/lint clean; jest 15033/2 fresh; e2e full 938/957 ok, 0 failed, 19
known-bug, 540/540 at 614ae1b7 (later commits touch src/data naming + jest + docs only; sync element
93/103 ok 10 known-bug re-run at dcfc44be); lifecycle 64/64 at r2; styles.css 50436d6b…37e98 =
17187e4c, so shots 636 / freeze 280/280 / parity 0/0/24 carry. Scott's design ask (D1 option A) is
posted and unanswered; ticket stays In Progress + Needs Review.

## After S1 (2026-12-10)

**O14.** S1's "new ticket to resolve later" → filed **SC-714** (Medium, Backlog, DSE 7.0.0, related
SC-694/SC-710): revisit keep-vs-replace and an easier way to take a release update for an edited note.
Needs Review removed; SC-694 → Awaiting for the rebase.
**O15. Rebase round (r10):** dse onto develop 545a4804 (SC-692 + SC-707 landed: authoring code only;
overlap with our branch = dse CHANGELOG.md only). Superproject onto origin/main a8e7976d (overlap:
CHANGELOG.md). Full battery re-run (new base). Expected at 545a4804 + our delta: jest 15101 + 15 =
15116 / 2; e2e 951/970 ok, 0 failed, 19 known-bug, 540/540; lifecycle 64/64; styles.css must equal a
clean 545a4804 build's → shots 636 / freeze 280/280 / parity 0/0/24 carry. Implementer
a07ec3404ce4c614e. No trailers.
- 2026-12-10 r10 DONE: dse head 1c7e9c73 on develop 545a4804 (range-diff: 6 commits `=`, changelog
  commit `!` CHANGELOG context only — owner verified). Superproject 26771cdd on origin/main a94537f8
  (moved past a8e7976d), CHANGELOG only, pointer unstaged (also ` M v2`, ` M steelCompendium.github.io`:
  lagging checkouts vs new pins, not staged). No trailers. tsc/lint 0; jest 15116/2; e2e full
  951/970 ok, 0 failed, 19 known-bug, 540/540 (3rd run; runs 1-2 one authoring flake each, AUTH-C12 /
  AUTH-S14, both pass alone, loadavg ~9); sync 93/103 ok 10 known-bug; styles.css = clean 545a4804
  build (shots/freeze/parity carry). Lifecycle 63/64: G-S112 fails all 7 cells, ALSO on clean
  545a4804 and clean 17187e4c builds (passed 2026-11-27) → host/environment, not our delta.
**O16.** G-S112 → filed **SC-719** (High, Backlog, DSE 7.0.0). Report land-ready with lifecycle 63/64
  explained; the dispatcher decides whether 63/64 with a base-identical failure meets the gate.
  Authoring e2e flakes under load → drop (pass alone; not our code; SC-668-class load flakes known).

## LANDED (2026-12-10)

Landed by the dispatcher: dse develop 545a4804..1c7e9c73 (pushed); workspace main merge 765d6ac1
(bookkeeping ca49e16e). Worktree removed. Ledger preserved here. dse-verify CURRENT carries the
numbers: jest 15116/2, e2e 951/970 ok 0 failed 19 known-bug 540/540, lifecycle 63/64 (G-S112 →
SC-719, base-identical), shots/freeze/parity carry. Follow-ups filed: SC-710 (migrated edited note
trashed after upstream removal), SC-714 (revisit keep vs replace; Scott's S1), SC-719 (G-S112 gate).
SC-694 → Done.
