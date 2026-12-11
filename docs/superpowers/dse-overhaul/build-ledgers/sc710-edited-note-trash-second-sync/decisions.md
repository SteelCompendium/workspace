# SC-710 decisions ledger

Ticket: SC-710 "After the 7.0.0 migration, a compendium note you edited goes to the trash on the
second Sync after a release removes it" (High, DSE 7.0.0, Bug + DSE Plugin). Owner: Opus 5.5
ticket-owner (Scott asked for Opus 5.5 owners this wave). Dispatcher session
e255a3cd-5cdb-4dc4-83be-b58e80eb1057.
Worktree: /home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync (branch
sc710-edited-note-trash-second-sync in every submodule). Base: dse develop 1c7e9c73 (SC-694 landed),
superproject 3e77ecd2 (worktree cut; main checkout at ca49e16e).

Baselines at 1c7e9c73 (dse-verify CURRENT): jest 15116 passed / 2 skipped; lifecycle 63/64 (G-S112
fails in all 7 cells on a clean base too -> SC-719, outside any branch); e2e full 951/970 ok,
0 failed, 19 known-bug, coverage 540/540; shots 636, freeze 280/280, parity 0/0/24 (carry when
styles.css is byte-identical to a clean 1c7e9c73 build).

Parallel: SC-653 (the other High; main.ts first-sync branch / LegacyCompendiumModal) runs with its
own owner. Landings serialize via the dispatcher; expect a rebase at landing (main.ts overlap possible).

## Scott rulings

**S0 (2026-12-10, in the dispatcher session, relayed verbatim):**
> "Do the \"HIGH\" ones. others stay in backlog"
SC-710 is one of the two Highs; part of finishing 7.0.0.

## Ticket text (the spec), quoted

> In a vault that ran the 7.0.0 migration, edit a compendium note that the migration moved. Then a
> release removes that note. The first Sync keeps your note, as it should ("skipped to protect your
> changes"). The next Sync moves your note to Obsidian's trash. The Notice says only "1 removed".
>
> **Repro:** migrate an old-layout compendium, Sync. Edit a moved note. Sync a release that removes
> that note (it is kept). Sync again (same release): the note is trashed.
>
> **Expected:** a note you edited is never trashed by Sync. The second Sync keeps it exactly as the
> first did.

Agent notes (ticket): `main.ts:759` reconcile at every Sync start; `CompendiumMigration.ts:708-713`
adopts every `state.migrated` path missing from the manifest at CURRENT bytes, `state.migrated`
only grows; `CompendiumSyncService.ts:259-275` Phase 2 drops keptModified paths from the manifest.
Fix options from the SC-694 r3 review: record dropped paths in migration state; adopt only while
manifest `releaseTag` starts with `migrated:`; prune `state.migrated` when Phase 2 drops a path.
Probes P8c/P8d: `docs/superpowers/dse-overhaul/build-ledgers/sc694-sync-replaces-edited-note/sc694-r3-review-report.md` MEDIUM-2.

## Scope (owner)

Out of scope, other tickets in the same code, do not fix: SC-653, SC-695, SC-696..SC-703, SC-708,
SC-709, SC-714, SC-719, SC-357. Notably SC-698 (old-layout beside new-layout, "nothing to migrate")
and SC-702 (migration window link text) live in CompendiumMigration.ts too.

## Owner rulings

**D1 (owner reading of the spec).** After the first real Sync, a migrated vault behaves exactly like
a never-migrated vault: a path a real Sync dropped from the manifest is never re-adopted by
`reconcile`. In a never-migrated vault the keptModified note leaves the manifest and is silent on
later Syncs; same here (no repeated Notice required on the second Sync).
**D2 (same family, fold).** Any user file at a once-migrated path that a real Sync no longer manages
(user deleted the moved note and later made their own note there; kept-then-dropped) must not be
adopted by the sync-start reconcile either. Same root cause, same fix.

## Rounds

- 2026-12-10 r1 design+probe round dispatched (orchestration:reviewer), brief
  `sc710-brief-r1-design.md`: pick the mechanism with probes, output a build spec. Agent
  aad86a2113a06ae24. Implementer (r2) will be a fresh orchestration:implementer; r3 review a fresh
  orchestration:reviewer (not aad86…, which designed it). Ticket Backlog -> Awaiting.
- 2026-12-10 r1 DONE (aad86a2113a06ae24): report `sc710-r1-design-report.md`, prototype
  `sc710-r1-prototype.diff`. Recommends (c). Probes 18 (migrated + never-migrated control per
  scenario): base 11 fail / 7 pass (all migrated cases fail, all controls pass); prototype 18/18.
  (b1)/(b2) fail Q2 (second migration run); (c) with save-before-prune fails X3 (crash window).
  Jest subsets data/framework/views: base 7490/3, prototype 7508/3 (+18 probes only).

## R1 rulings (owner, 2026-12-10)

**R1. Build mechanism (c) exactly as the r1 build spec says:** `applySync` awaits a
`beforeManifestSave` hook immediately before `store.save(manifest)` (a throw fails the Sync, nothing
saved); `CompendiumMigrationService.forgetMovedPaths()` sets `migrated = []`, leaves `root`,
`declined`, `incomplete`, writes nothing when already empty or no state file; main.ts wires it in
`onload` only (not in `syncCompendium`, to stay clear of SC-653). Order: prune, THEN manifest save.
**R2. Tests:** port the r1 probe scenarios (P8c/d/e, D2a/b/c, Q2, Q3, X1, X2, X3, each with its
never-migrated control) into committed jest tests, plus unit tests U1-U6 and the matrix assertion
from the report. Do NOT commit `zzSc710R1Probes.test.ts` itself. e2e: update SYNC-M32, SYNC-M33,
SYNC-R05 for the state-file write (`[STATE]: null`) only if the e2e run shows they need it, and add
`[SYNC-R06]` in `migration-summary.e2e.ts` for the ticket repro (edited moved note kept on BOTH
Syncs after upstream removal).
**R3. Convergence risk accepted:** moves recorded in state are adopted by the sync-start reconcile
before the prune (Q3), so only never-recorded moves stay user content — already true at base.
**R4. Side observation (run 2 moves legacy bytes onto a still-managed path; next Sync keeps them as a
user edit) -> drop:** pre-existing, safe direction (keeps bytes), SC-698 territory. No ticket.
- 2026-12-10 r2 implementer dispatched (orchestration:implementer ad2976391753840bc), brief
  `sc710-brief-r2-implementer.md` (R1/R2 quoted). r3 review -> fresh orchestration:reviewer (not
  ad29…, not the r1 designer aad86…).
- 2026-12-10/11 r2 interrupted by the 5-hour usage limit after 3 dse commits (2be48635 tests,
  18a85879 fix, 5dc6a399 e2e) and an uncommitted superproject CHANGELOG. 2026-12-11 dispatcher:
  limit reset, Scott said "continue". Resumed ad2976391753840bc via SendMessage to finish docs,
  superproject commit, full battery, report.
- 2026-12-11 r2 DONE (ad2976391753840bc): dse 5dc6a399 (2be48635 tests red-first: 19 fail on base,
  controls pass; 18a85879 fix + dse CHANGELOG; 5dc6a399 e2e SYNC-R06 + [STATE]: null in M32/M33/R05),
  superproject 3af2e967 (CHANGELOG only, pointer unstaged). Owner verified: no trailers on any commit.
  tsc/lint 0; jest 15141/2 (+25); lifecycle 63/64 (G-S112 = SC-719; G-S59 load flake, base-identical,
  passes alone); e2e full 951/971 ok, 1 failed (INIT-W10 at load ~40, passes alone), 19 known-bug,
  540/540; styles.css 50436d6b…37e98 = clean base -> shots/freeze/parity carry. Docs unchanged (true
  as written). Report `sc710-r2-implementer-report.md`.
**R5. r2 follow-up (e2e unreliable above host load ~15; note in dse-verify) -> drop as a ticket:**
  workspace-skill bookkeeping, not this ticket's code; passed to the dispatcher in the land-ready
  report. The e2e gate still needs a clean `0 failed` run: r3 reviewer re-runs it at low load.
- r3 review dispatched to a fresh orchestration:reviewer, review head 5dc6a399 / super 3af2e967.
- 2026-12-11 dispatcher rule (all owners): every FULL e2e / lifecycle run holds
  `flock /tmp/dse-full-gate.lock <cmd>` (host load 35 from overlapping runs; SC-693 failed from it).
  Single-test reruns exempt. Added as an addendum to the r3 brief; sent to r3 reviewer acc93f3a9c577dd91.
  r2 had already finished (no live implementer).
- 2026-12-11 dispatcher: dse develop -> 48b4c2c5 (SC-419 landed: 7.0.0 docs rewrite, docs/*,
  mkdocs.yml, a docs-examples test, CHANGELOG; may touch docs/compendium-sync.md). Workspace main
  0dc852c5. Rebase onto 48b4c2c5 before land-ready. New baselines at 48b4c2c5: jest 15144/1 (with
  shots cache); e2e 950/970 ok, 1 failed (INIT-W10 load flake, passes alone), 19 known-bug, 540/540;
  lifecycle 63/64 (G-S112 = SC-719); shots 636, freeze 280/280, parity 0/0/24. New footgun SC-725:
  G-S97 fails in any worktree once `npm run docs-shots` ran there -> move demo-vault/DS Compendium and
  demo-vault/Harness aside before lifecycle, restore after. Full runs take the flock.
**R6 (owner). Sequencing:** r3 finishes its review at 5dc6a399/1c7e9c73 (not interrupted). Next round
  = implementer ad2976391753840bc: r3 fixes (if any) + rebase onto 48b4c2c5 (dse; superproject onto
  0dc852c5) + full battery at the new base. Then a scoped re-review by acc93f3a9c577dd91 of the
  fix delta + range-diff.
- 2026-12-11 r3 DONE (acc93f3a9c577dd91): FIX REQUIRED at 5dc6a399. 0 C, 0 H, 1 M, 1 L, 5 INFO.
  Ticket repro + D1/D2 hold; integrity probes green; never-migrated vault byte-identical to base.
  Gates: tsc/lint 0; jest 15139/4 (= 15141/2, token-coverage path); e2e full 952/971 ok, 0 failed,
  19 known-bug, 540/540 (under the lock); lifecycle 63/64 (G-S112 only); styles.css = clean base.
  Mutants: all 7 killed by jest. Report `sc710-r3-review-report.md`.

## Owner rulings on the r3 review (2026-12-11)

**O1. MEDIUM-1 FOLD (regression, must fix):** "Sync without moving" (`syncAnyway`, main.ts:942-961) and
"Sync the compendium now" (`syncAfter`, main.ts:963-969) sync without a `reconcile` first, so the
prune forgets moves that were recorded but never adopted (process death mid-run; the run's swallowed
`adopt()` failure) and they stay legacy, "skipped" forever. Fix as the reviewer prescribed and
trialled: `await this.migrationService.reconcile(latest.root)` before `markSettled` in syncAnyway;
reconcile then sync in syncAfter (await sequentially; an error from reconcile must surface the same
way a sync error does on that path, not be swallowed). Then enumerate EVERY call site in main.ts /
src that reaches `syncService.sync`/`applySync` and confirm each is preceded by a reconcile; report
the list. Port the reviewer's probes R1 and R2 as committed tests (red at 5dc6a399, green after).
Do not touch `syncCompendium` (SC-653's hunk).
**O2. LOW-1 FOLD:** retitle X3 (it makes the prune fail) and X1 (it covers the crash-after-prune
window) so each title says what it tests.
**O3. INFO-1 FOLD (verify only):** after O1, `CompendiumMigration.ts:489-493` and
`migrationState.ts:9-14` must be true; reword only if not.
**O4. INFO-2..5: no action** (U1 kills M3 and every real Sync runs with both flags false; non-atomic
state write is pre-existing and harmless here; C1 is SC-357 territory and not worse; jest 15139/4 is
the token-coverage path, = 15141/2).
- r4 (fix + rebase onto 48b4c2c5 / 0dc852c5, R6) -> resume implementer ad2976391753840bc, brief
  `sc710-brief-r4-fix-rebase.md`. r5 scoped re-review -> acc93f3a9c577dd91.
- 2026-12-11 dispatcher: workspace origin/main -> 102fc581 (0dc852c5 + docs-only sc419 ledger/handoff);
  dse develop still 48b4c2c5. Superproject rebase target is 102fc581 (sent to r4 implementer).
- 2026-12-11 dispatcher: SC-691 landed. NEW BASE dse develop c4e67a05, workspace origin/main 0408feb6
  (supersedes 48b4c2c5 / 102fc581). Baselines at c4e67a05: jest 15171/1; e2e 965/984 ok, 0 failed,
  19 known-bug, 549/549 (new MONT-S08..S21); lifecycle 63/64 (G-S112 = SC-719, SC-725 workaround);
  shots 636, freeze 280/280, parity 0/0/24. Sent to r4 implementer: gates count only at c4e67a05.
- 2026-12-11 dispatcher: SC-653 landed (same sync code; also fixes SC-701). NEW BASE dse develop
  bcaf10bc, workspace origin/main 4f85564f (supersedes c4e67a05 / 0408feb6). Baselines: jest 15221/1;
  e2e (at 78cdd364) 978/994 ok, 0 failed, 16 known-bug, 553/553; lifecycle 63/64 (G-S112 = SC-719;
  G-S59 under load = SC-727); shots 636, freeze 280/280, parity 0/0/24.
**O5 (owner).** Real rebase expected. r4 must keep both SC-653's and SC-710's behaviour, redo the O1
  call-site enumeration at bcaf10bc (any sync entry SC-653 added/changed, incl. its "Existing
  compendium folder found" window paths, gets reconcile-before-sync unless provably state-free), list
  each conflict + resolution. r5 re-review must read the conflict resolutions in full (not just
  range-diff `=` lines).
- 2026-12-11 dispatcher: SC-693 landed (authoring/suggest, not sync). NEW BASE dse develop a6dc9321,
  workspace origin/main e2651431 or later (docs-only after). Baselines: jest 15255/2 (no shots cache);
  e2e 999/1015 ok, 0 failed, 16 known-bug, 553/553; lifecycle 63/64 (G-S112 = SC-719); shots 636,
  freeze 280/280, parity 0/0/24; styles.css unchanged. Sent to r4; O5 still applies.
- 2026-12-11 r4 DONE (ad2976391753840bc): dse 8947a18e on a6dc9321 (420dde4e tests, daeda2e2 prune,
  d28e6edc e2e, c061b84f R1/R2/R3 + X1/X3 retitle, 8947a18e reconcile fix); superproject 53832ebb on
  f67b19c3 (CHANGELOG only, pointer unstaged). Owner verified: both on their origin tips, no
  trailers. Conflicts: CHANGELOGs only (both kept); SC-653 added its own [SYNC-R06] -> ours renamed
  [SYNC-R07]. Call sites: 6 in main.ts, all reconcile-first (806/819/894/904 via 765; 1001/1018 new).
  tsc/lint 0; jest 15283/2 (15255 + 28); e2e full 1000/1016 ok, 0 failed, 16 known-bug, 553/553;
  lifecycle 63/64 (G-S112 only); styles.css 4f9379d6… = clean a6dc9321 -> shots/freeze/parity carry.
  Report `sc710-r4-implementer-report.md`. Local backup branches sc710-pre-rebase-r4{,b,c,d} in dse +
  superproject: delete at landing.
**O6. r4 follow-up X2 (title overstates; its injected state-write failure never fires) -> r5 judges:**
  if X2 is vacuous (X3 already covers a failed prune), it must be made to fire or be removed; small
  fix by the implementer after r5. Not a ticket.
**O7. r4 follow-up main.ts:894 (Legacy window click reuses the reconcile from the call that opened
  the window; gap only if a Migrate run starts while the window is open) -> drop:** concurrent
  migration + sync is SC-357's scope.
- r5 scoped re-review -> resume acc93f3a9c577dd91, brief `sc710-brief-r5-rereview.md`, head 8947a18e.
- 2026-12-11 r5 DONE (acc93f3a9c577dd91): FIX REQUIRED, tests only. 0 C/H/M, 3 LOW, 3 INFO at
  8947a18e. O1 holds (6 call sites complete; R1-R3 red without fix); range-diff clean; docs true;
  jest 15283/2; targeted e2e 26/26 (SYNC-R07/M32/M33/R05 + 22 SC-653 ids); styles.css = clean base.
  Report `sc710-r5-rereview-report.md`.

## Owner rulings on the r5 re-review (2026-12-11)

**O8. LOW-1 (reconcile failure on syncAnyway/syncAfter is console-only, no Notice) -> filed SC-732**
  (Low, Backlog, DSE 7.0.0, related SC-710). Same convention on every Sync path incl. syncCompendium
  (`logUnlessSyncReported`, SC-646); not introduced by SC-710. OUT OF SCOPE for SC-710: do not add a
  Notice.
**O9. LOW-2 FOLD:** R3 runs over BOTH controls ("Sync without moving" and "Sync the compendium now")
  with `test.each`, so mutant N5 (syncAnyway swallows the reconcile failure and syncs anyway) is
  killed. Template: reviewer's `probes/zzSc710R5Probes.test.ts`.
**O10. LOW-3 FOLD (answers O6):** X2 is vacuous (injected failure fired 0 times). Replace it with
  X2r from `probes/x2-rework.ts.txt` (second Migrate run makes the list non-empty on a later Sync,
  then the state write fails; asserts `failed > 0`); kills M1, M2, M4.
**O11. INFO-1 (SC-699 current-behaviour test flaked once under a mutant) / INFO-2 (Sync-now reconcile
  before the busy lock, SC-357 territory) / INFO-3 (O7 confirmed): no action.**
- r6 fix round (tests only) -> implementer ad2976391753840bc. Product code unchanged, so full
  e2e / lifecycle / styles carry from r4 at 8947a18e's product tree. r7 scoped re-review ->
  acc93f3a9c577dd91.
- 2026-12-11 dispatcher: SC-393 landed (initiative tracker + visual harness, not sync). NEW BASE dse
  develop 5561e4c3, workspace origin/main 96a9fcaf. Baselines: jest 15385/1; e2e 1005/1021 ok,
  0 failed, 16 known-bug, 558/558; lifecycle 63/64 (G-S112 = SC-719); shots 656 (was 636), freeze
  280/280, parity 0/0/24. SC-710 is the last 7.0.0 ticket in flight.
**O12 (owner).** r6 = tests commit (O9/O10) + rebase onto 5561e4c3 / 96a9fcaf + FULL battery at
  5561e4c3 (new base; prior runs do not count). r7 scoped re-review: the test delta + range-diff.
- 2026-12-11 r6 DONE (ad2976391753840bc): dse 294372be on 5561e4c3 (6 commits; 294372be = O9 R3 over
  both controls + O10 X2r; product commit 90921f28; product tree unchanged by r6); superproject
  f158cf3e on 303e341f (= 96a9fcaf + docs-only sc393 close-out), CHANGELOG only, pointer unstaged.
  Owner verified: both on origin tips, no trailers. Conflict: dse CHANGELOG only (both kept).
  Mutants: N5 killed by new R3 case; X2r fires and fails without the prune wiring. tsc/lint 0; jest
  15413/2 (15384 fresh base + 29); e2e full 1006/1022 ok, 0 failed, 16 known-bug, 558/558; lifecycle
  63/64 (G-S112 only); styles.css cd9f2a2b… = clean 5561e4c3 -> shots 656 / freeze 280/280 / parity
  0/0/24 carry. Backup branches sc710-pre-rebase-r4* and -r6: delete at landing.
- r7 scoped re-review -> acc93f3a9c577dd91, brief `sc710-brief-r7-rereview.md`.
- 2026-12-11 r7 DONE (acc93f3a9c577dd91): LAND-READY at 294372be. 0 C/H/M/L, 1 INFO (SC-699 flake did
  not recur; SC-732 out of scope). O9/O10 hold (N3, N5, M1, M2, M4 killed); tests commit has no product
  change; range-diffs clean (dse commit 2 `!` = CHANGELOG context only; superproject `=`). tsc/lint 0;
  jest 15413/2; targeted e2e 4/4; styles.css = clean 5561e4c3. Report `sc710-r7-rereview-report.md`.

## LAND-READY (2026-12-11)

dse `sc710-edited-note-trash-second-sync` @ 294372be on develop 5561e4c3 (6 commits, no trailers);
superproject @ f158cf3e on origin/main 303e341f (workspace CHANGELOG only; dse pointer unstaged for
wt-finish). Gates at 5561e4c3 (r6, confirmed by r7 where re-run): tsc/lint 0; jest 15413/2 (15384
fresh + 29); e2e full 1006/1022 ok, 0 failed, 16 known-bug, 558/558; lifecycle 63/64 (G-S112 =
SC-719); styles.css cd9f2a2b… = clean base -> shots 656 / freeze 280/280 / parity 0/0/24 carry.
At landing: delete local backup branches sc710-pre-rebase-r4, -r4b, -r4c, -r4d, -r6 (dse +
superproject); preserve this ledger to docs/superpowers/dse-overhaul/build-ledgers/. Follow-up filed:
SC-732. No Scott ask open.

## LANDED (2026-12-11)

Landed by the dispatcher: dse develop 5561e4c3..294372be; workspace pointer bump 1922323c, merge
4d90c515, bookkeeping 4cb7da98 (ledger preserved, dse-verify CURRENT + the load-above-15 note on the
flock bullet, handoff). Worktree removed (dse backup branches went with it); the five superproject
sc710-pre-rebase-* branches deleted. Owner verified origin/develop = 294372be and origin/main has
4cb7da98. Landed comment posted (`sc710-comment-landed.md`), SC-710 -> Done. Follow-up filed during
the effort: SC-732 (Low, Backlog). Workers used: r1 designer aad86a2113a06ae24, implementer
ad2976391753840bc (r2/r4/r6), reviewer acc93f3a9c577dd91 (r3/r5/r7).
