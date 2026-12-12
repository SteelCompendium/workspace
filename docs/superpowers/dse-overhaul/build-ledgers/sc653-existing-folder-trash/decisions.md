# SC-653 decisions ledger — "Existing compendium folder found" offers to trash any non-empty Destination folder

Ticket: SC-653 (Bug, High). Owner: ticket-owner (Opus 5.5), session be71a0a9-199f-4e14-967b-191935312b05.
Worktree: `/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash` (branch
`sc653-existing-folder-trash` in every submodule). Cut from dse develop `7b9e82cf`, workspace main `66b04168`.

Baseline at `7b9e82cf`: jest 12681 passed / 2 skipped fresh · lifecycle 64/64 · e2e `484/504 ok, 0 failed,
20 known-bug, coverage: 287/287 pairs` · shots 592, host-leak 163/978, modal host-leak 40/240, capture clip 147 ·
freeze 280/280 · parity 0/0/24. Lifecycle id if needed: G-S128.

## Spec (the ticket's own "Expected", filed by the SC-643 owner, 2026-11-14)

> **Expected:** the window only offers to trash a folder that really looks like an old compendium, or it asks
> again before trashing. It never deletes notes permanently.

## Scott rulings (verbatim, dated)

None yet.

## Scott, 2026-12-10 (dispatcher session, relayed verbatim by the dispatcher)

> Do the "HIGH" ones. others stay in backlog

(on the sync/migration bugs; SC-653 is one of the two Highs; part of finishing 7.0.0). Q1 itself was never answered on
the ticket (only comment is the owner's 2026-11-14 ask).

## Standing safety rule (from the dispatcher, 2026-11-14)

- **S1. Never run a real Sync, move or trash against any vault but a throwaway test vault, and never click the
  trash button in a real vault** (Scott's live vault is `draw-steel-elements/demo-vault/` in the MAIN checkout).
  Tests use mocks / the lifecycle or e2e scratch vaults only; no network.

## Owner decisions (2026-11-14) — within the ticket's "Expected"; Scott may override

- **D1 (survey option A). The trash button is offered only for a folder that looks like a compendium:** it holds at
  least 20 compendium files (`detect().legacyPaths + newLayoutPaths`, the same 20 used by the SC-125 migration check),
  optionally also counting files whose frontmatter `file_dpath`/`file_basename` names their own path. The window
  wording stops saying "downloaded by an older version" (since SC-125 that case goes to the migration offer).
- **D2 (option C). The folder trash never deletes permanently:** `vault.trash(folder, false)` (the vault's own
  `.trash` folder; plain rename, never overwrites, measured in 1.14.4) instead of `fileManager.trashFile`, with a
  justified `eslint-disable` for `obsidianmd/prefer-file-manager-trash-file`. The Notice says where it went.
- **D3 (option B). No second confirmation by default;** the compendium window states the folder's file count and
  how many are not compendium files. Asked of Scott as part of Q1 (he may want B).
- **D4 (P4). Sync's per-file removals (`CompendiumSyncService.ts:245`) keep using `trashFile`** (they only remove
  unmodified compendium files, which can be downloaded again, and so follow the user's "Deleted files" setting);
  their false comments (`:74` "recoverable", `:245` "never vault.delete") are corrected.
- ~~**Open: Q1 (P1)** what a non-empty folder that does NOT look like a compendium gets — asked of Scott on the ticket
  2026-11-14 (options (i) window "Cancel / Sync into this folder" with no trash button, recommended; (ii) refusal
  Notice). Parked until he answers.~~ superseded by D5 (2026-12-10).

## Cross-effort

- SC-441 (queued after this) owns real-Obsidian e2e for the sync / migration modals. Not ours.
- SC-646 (a failed Sync leaves an "Uncaught (in promise)" error). Not ours.
- SC-440 (settings tab e2e, carries settings-tab Sync tests) and SC-637 (negotiation) are parallel owners.

## Rounds

- **r1 (2026-11-14)** — survey (orchestration:reviewer, id a6008e7b5f33351d7), brief `sc653-brief-r1-survey.md` →
  `sc653-r1-survey-report.md`.
- **r1 result (2026-11-14)** — survey DONE, no source change. Recommends A + C. Window added `1dc8f654`; since
  SC-125 (`85761dfe`) the >=20-legacy-paths migration check runs first (`main.ts:763`), so the window now only sees
  user folders, pruned old trees, and 7.0.0 compendiums whose manifest was lost. 1.14.4: `trashFile` under
  "Permanently delete" = `vault.delete(e,true)`; `vault.trash` never deletes (falls back to `.trash/` rename).
  "Keep everything" never overwrites/deletes user files. No shot/e2e/lifecycle covers the window
  (`shoot.mjs:3802` declares it unreachable; a new Modal class needs a registry entry there). Jest tests that encode
  the bug: `legacy-compendium-modal.test.ts`, `syncCompendiumBusy.test.ts` (:51-57, :127, :169),
  `syncCompendiumDestination.test.ts` (:85, :142-152). Stale docs: `compendium-sync.md:63-80`,
  `migrating-to-7.md:170-177`, plugin CHANGELOG `:1195-1199`, ADR `:44-46`, comments `LegacyCompendiumModal.ts:1-13`,
  `main.ts:696-701`.
- **Parked (2026-11-14)** — Q1 asked on the ticket; In Progress + Needs Review.

## Resumed 2026-12-10 — new owner (Opus 5.5, session e255a3cd-5cdb-4dc4-83be-b58e80eb1057)

Worktree RECREATED (old one was clean, no commits): `wt-rm` + `wt-new` → superproject `3e77ecd2`, dse
`1c7e9c73` on branch `sc653-existing-folder-trash`. Baselines at `1c7e9c73` (dispatcher): jest 15116/2; lifecycle
63/64 (G-S112 fails in all 7 cells on a clean base: SC-719, not ours); e2e 951/970 ok, 0 failed, 19 known-bug,
540/540 pairs; shots 636, freeze 280/280, parity 0/0/24.

**D5 (owner, 2026-12-10). Q1 → option (i)** (the recommendation posted 2026-11-14), on Scott's "Do the \"HIGH\" ones".
A Destination folder that does NOT look like a compendium and holds at least one file gets a window with NO trash
button: title "This folder already has files in it", text naming the folder and its file count and saying Sync adds
the compendium beside them and never changes or removes their files; buttons **Cancel** (default, focused) and
**Sync into "<folder>"**. Scott may still switch to (ii) at review.

**D6 (owner, 2026-12-10). Both entry paths.** The same decision applies on the first-sync path (no manifest) AND the
SC-706 changed-Destination path (manifest root differs from the Destination). SC-706 relay (verbatim): "a Sync into a
changed Destination that already holds files now opens the \"Existing compendium folder found\" window, trash button
included — a parent-folder move (`Notes/DS Compendium` → `Notes`) offers to trash `Notes`; \"Keep everything\" is
safe; SC-653's fix should cover both paths." The parent-folder case must get the no-trash window (compendium paths
are counted relative to the Destination, so `Notes/DS Compendium/feature/...` is not a compendium path of `Notes`).

**D7 (owner, 2026-12-10). A folder with zero files (only empty subfolders) counts as empty:** Sync runs with no
window, as a first sync into an empty folder. This is SC-701 (Low), folded because it is the same predicate and the
D5 window would otherwise say "holds 0 files". Flip SC-701's markers.

**D8 (owner). Out of scope** (Scott: "others stay in backlog"): SC-695 (trash happens before the download),
SC-708 (old folder left behind / A→B→A), SC-698, SC-699, SC-700, SC-702, SC-719. SC-710 runs in parallel in the same
sync code (own owner) — keep `CompendiumSyncService.ts` changes to comment fixes (D4); expect a rebase at landing.

## Rounds (resumed)

- **r2 (2026-12-10)** — implementer (orchestration:implementer, agent a91fa93a8d4549091), brief
  `sc653-brief-r2-implementer.md` → `sc653-r2-implementer-report.md`. Ticket: comment posted (option (i) being built;
  Scott may switch to (ii)); In Progress + Needs Review → Awaiting, `Needs Review` removed (labels now DSE Plugin, Bug).
- r3 independent review goes to a fresh orchestration:reviewer (never the r2 author).
- 2026-12-11 — r2 implementer hit the 5-hour usage limit mid-battery (dse 23c6b88b: 4158cce8 fix, d7966e71 e2e, 23c6b88b docs; tree clean, no live processes). Resumed via SendMessage to finish the battery + report.
- **r2 DONE (2026-12-11)** dse `23c6b88b` (4158cce8 fix+jest, d7966e71 e2e, 23c6b88b docs), superproject `92e109c2`
  (CHANGELOG). jest 15160/2; lifecycle 62/64 (G-S112 = SC-719; G-S59 also fails, implementer says identically on
  clean 1c7e9c73 on this host); e2e no single clean full run (union 963 ok / 0 failed / 16 known-bug / 544/544);
  shots 636; freeze 280/280; parity 0/0/24. One class, two variants via `assessFolder`; strings in the r2 report.
  Owner rulings on r2 follow-ups: G-S59 → reviewer measures head vs base, rule after; D4 per-file removals → drop
  (by decision); `dse-7.0.0-release-audit.md:278` → drop (dated audit snapshot); TOCTOU at trash click → reviewer
  judges.
- **r3 (2026-12-11)** independent review → fresh orchestration:reviewer, brief `sc653-brief-r3-reviewer.md`.
  r3 reviewer agent a093b482c0e4c6c02; r2 implementer a91fa93a8d4549091 (fix-round target).

## Standing host rule (dispatcher, 2026-12-11) — goes in every brief that runs a FULL gate

Every FULL e2e or lifecycle run holds the shared lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock
<usual command>` (blocks until free). Single-test reruns don't need it. Failures outside our code under load are likely
flakes: rerun only those tests alone. Relayed to the r3 reviewer 2026-12-11 mid-run (its in-flight run was left to finish).

## Base moved (dispatcher, 2026-12-11)

dse develop → `48b4c2c5` (SC-419 landed: DSE 7.0.0 docs rewrite — docs/*, mkdocs.yml, a docs-examples test, CHANGELOG;
may touch docs/compendium-sync.md → expect conflicts with our `23c6b88b` docs commit). Workspace main → `0dc852c5`.
**Rebase onto 48b4c2c5 before land-ready** (owner plan: in the r4 fix round, after the r3 review of 23c6b88b; the
reviewer keeps reviewing 23c6b88b — not disturbed mid-run).
New baselines at 48b4c2c5: jest 15144/1 (with shots cache); e2e 950/970, 1 failed (INIT-W10 load flake, passes alone),
19 known-bug, 540/540; lifecycle 63/64 (G-S112 = SC-719); shots 636; freeze 280/280; parity 0/0/24. Full runs take the flock.
**Footgun SC-725:** G-S97 fails in any worktree once `npm run docs-shots` has run there — move `demo-vault/DS Compendium`
and `demo-vault/Harness` aside before lifecycle and put them back after. Goes in every lifecycle brief.

## r3 result + owner rulings (2026-12-11)

r3 verdict LAND-READY at 23c6b88b: 0 C / 0 H / 0 M / 3 LOW / 7 INFO. Reviewer measured: jest 15161/1 (CSS cached);
e2e full #2 under lock `963/979 ok, 0 failed, 16 known-bug, 544/544` (run 20261211-072840-23de); lifecycle 63/64
(G-S112 = SC-719); shots 636; freeze 280/280; parity 0/0/24. 13 mutants: all caught by jest; M4 (threshold >) survives e2e.
Report `sc653-r3-review-report.md`.

- **R1. LOW-1 (TOCTOU at the trash click) → FOLD.** At the click: re-resolve the folder by path, require the same
  TFolder, re-run `assessFolder`; refuse with a "the folder changed, run Sync again" Notice if it no longer looks like
  a compendium or has more other files than the window said. Two jest tests (files added while open; folder renamed).
- **R2. LOW-2 (threshold only pinned in jest) → FOLD:** one e2e boundary case — exactly 19 compendium files → the
  no-trash window (and/or 20 → the compendium window, whichever is cheaper; at least one boundary).
- **R3. LOW-3 (fake models trash-twice wrongly) → FOLD the fake fix** (`HarnessVault.trash` renames the FOLDER,
  `.trash/DS Compendium 2`, as 1.14.4 does) + a jest trash-twice test. e2e trash-twice → drop (jest + bundle read cover it).
- **R4. INFO-1 → in the fix round:** rebase onto `48b4c2c5`; carry SC-653's doc content into SC-419's new structure
  of `docs/compendium-sync.md` and `docs/migrating-to-7.md` (no "always recoverable"; describe both windows).
- **R5. INFO-2 (G-S59 load flake) → filed SC-727** (Backlog, Low, related SC-653/SC-719). Out of scope.
- **R6. INFO-3 (SET-X03/X04 flake) → drop:** already SC-657.
- **R7. INFO-4 (before the metadata cache fills, the window overstates "other files") → drop:** first open on a fresh
  device only; errs toward caution (makes the trash look less safe, never more).
- **R8. INFO-5 (comment says 3070/3093; measured 3092/3093) → FOLD** (comment fix).
- **R9. INFO-6 ("never changes or removes" wording) → drop:** true for anything the user wrote; byte-identical
  compendium copies only.
- **R10. INFO-7 (whole compendium + many user notes still gets the trash window) → D3 as decided; mention to Scott in
  the land-ready comment** (he can ask for a second confirmation).
- **r4 (2026-12-11)** fix round + rebase onto 48b4c2c5 → r2 implementer resumed (a91fa93a8d4549091), brief
  `sc653-brief-r4-implementer-fix.md` → `sc653-r4-implementer-report.md`. r5 scoped re-review of the delta → the r3
  reviewer (a093b482c0e4c6c02; not an author).

## Base moved again (dispatcher, 2026-12-11) — supersedes "Base moved" above

~~dse develop `48b4c2c5`, workspace `0dc852c5`~~ superseded: SC-691 landed → **dse develop `c4e67a05`, workspace
origin/main `0408feb6`.** Rebase onto these before land-ready (relayed to the r4 implementer mid-round).
Baselines at c4e67a05 (SC-691 owner): jest 15171/1; e2e 965/984 ok, 0 failed, 19 known-bug, 549/549 (new MONT-S08..S21);
lifecycle 63/64 (G-S112 = SC-719; SC-725 workaround applied); shots 636; freeze 280/280; parity 0/0/24.
Expected for SC-653 at c4e67a05: e2e 0 failed, 16 known-bug, coverage ≥553/553.
- **r4 DONE (2026-12-11)** dse `78cdd364` on `c4e67a05` (894146ae fix, ffef81f0 e2e, 1052905e docs, 05cfe916 R1/R3/R8,
  78cdd364 R2 SYNC-E18); superproject `5922be23` on origin/main `47c9f4c9`. jest 15220/1; lifecycle 63/64 (G-S112);
  e2e full under lock `978/994 ok, 0 failed, 16 known-bug, 553/553`; shots 636; freeze 280/280; parity 0/0/24.
  R1 Notice: "Draw Steel Elements: the folder changed while that window was open, so nothing was moved or synced. Run
  Sync again." M4 now red in e2e (E18). No new follow-ups.
- **r5 (2026-12-11)** scoped re-review → r3 reviewer resumed (a093b482c0e4c6c02), brief `sc653-brief-r5-rereview.md`.
- **r5 DONE (2026-12-11)** LAND-READY at 78cdd364: 0 C/H/M/L, 4 INFO. range-diff: r2 fix/test commits identical, docs
  commit changed only by conflict resolution. jest 15220/1; e2e --element=sync 106/113 ok 0 failed 7 known-bug.
  Report `sc653-r5-rereview-report.md`.
  - **R11. r5 INFO-1 (`main.ts:875` `root.path !== now.path` untested; matters only when the folder is renamed away and
    another appears at the old path) → FOLD:** one jest test for that case (a safety guard on a trash path should not be
    a surviving mutant). Jest/tsc/lint only; no full e2e/lifecycle needed for a test-only commit. Scoped check by the
    r5 reviewer (mutant goes red).
  - **R12. r5 INFO-2 (count-based re-check, a same-count swap still trashes) → drop:** recoverable from `.trash`;
    needs outside-Obsidian file swaps while the window is open.
  - **R13. r5 INFO-3 (SC-699 `test.failing` marker passed unexpectedly 1 of 3 runs) → comment on SC-699** (its fixer
    owns the marker); not ours.
  - **R14. r5 INFO-4 (fake's folder-suffix placement for dotted names) → drop:** no effect on any tested name.
- **r6 DONE (2026-12-11)** dse `bcaf10bc` (test-only, +18 lines in syncCompendiumDestination.test.ts); mutant (guard
  removed) → exactly that test red (54/1); tsc/lint 0; jest 15221/1. Owner verified the diff stat + logs; no further
  review round (test-only, mutant evidence in `<scratchpad>/sc653-r6-impl/`). SC-699 got the flaky-marker note (R13).
- **LAND-READY (2026-12-11)** dse `bcaf10bc` on develop `c4e67a05`; superproject `5922be23` on origin/main `47c9f4c9`
  (dse pointer unstaged). Comment posted (ask: close once landed? + optional second confirmation, INFO-7); ticket
  In Progress + Needs Review. On landing SC-701 is fixed too (D7) — close it with SC-653.

## LANDED + close-out (2026-12-11)

Landed by the dispatcher: dse develop `bcaf10bc`; workspace merge `95fd1c14`, bookkeeping `4f85564f`; worktree removed;
ledger preserved at `docs/superpowers/dse-overhaul/build-ledgers/sc653-existing-folder-trash/`.
Close-out (owner): landed note posted on SC-653; SC-653 stays **In Progress + Needs Review** (ask stands: "can this
close?" + optional second confirmation / wording — Scott's call). SC-701 (folded, D7): landed note posted, state
**Done** (verified). Filed during the effort: SC-727 (G-S59 load flake, Backlog, Low). Note posted on SC-699 (flaky
`test.failing` marker). No open workers.

## Scott, 2026-12-12 (relayed verbatim by the dispatcher)

> There are still sc tickets that are marked "in progress" - can we land those?  Im not gonna lie, I dont have much energy to look at all that text.  Can you go with the recommended approach for them unless they desperately need my attention

Applied to SC-653's open asks: close once landed → yes (landed bcaf10bc); second "are you sure?" step → no (D3, the
recommendation); window wording → as shipped. No code needed. Ticket → Done, `Needs Review` removed.
