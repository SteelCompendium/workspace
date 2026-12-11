# SC-710 r3 independent adversarial review

## Executive summary
- **Verdict: FIX REQUIRED.** One MEDIUM convergence regression. The ticket fix itself is correct. Review head dse `5dc6a399` on `1c7e9c73`; superproject `3af2e967`.
- Findings: CRITICAL 0 · HIGH 0 · MEDIUM 1 · LOW 1 · INFO 5.
- **MEDIUM-1:** two Sync paths run no `reconcile` before syncing: "Sync without moving" (`syncAnyway`) and "Sync the compendium now" (`syncAfter`), both in `main.ts:942-968`. The prune then forgets moved files that were never adopted. They stay at legacy text and are "skipped" on every later Sync. Base recovered on the next Sync.
  - Probe R1: process death, then the Migrate command, then "Sync without moving". Probe R2: the run's final manifest write fails, then "Sync now". Both pass at base and fail at head.
  - A 2-line fix passes R1, R2 and the data+framework jest subsets (6146 passed / 3 skipped).
- The ticket repro and rulings D1/D2 hold: P8c/d/e, D2a/b/c, Q2, Q3 and X1-X3 are green. My probes I1-I5, S1-S3, G1-G3, C1 and M2 are green at head. A never-migrated vault is byte-identical to base (only timestamps differ).
- Gates (scratch clone at 5dc6a399): tsc 0, lint 0; jest 15139 passed / 4 skipped, which equals 15141/2 (see INFO-5); e2e full `952/971 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs` (lock held, load 23.6 at start); lifecycle 63/64 (G-S112 only, = SC-719, base-identical; load 0.2-3.2); styles.css sha matches a clean 1c7e9c73 build, so shots/freeze/parity carry.
- Mutants: committed jest tests kill all 7. In e2e (`--only` on the 4 SYNC ids), M1 kills all 4. With R06's state assertions removed it still fails on the second v5 Sync ("1 removed"), so R06 is a real behavioural repro. M2 and M4 survive e2e, as expected: they need injected write failures, which jest covers.
- Hygiene: no trailers on 2be48635, 18a85879, 5dc6a399 or 3af2e967. The superproject commit is `CHANGELOG.md` only; the dse pointer is unstaged. The worktree is untouched.

## Findings

### MEDIUM-1: after this change, the two bare Sync paths can leave the migration's own moves unmanaged for good

**Where.**
- `main.ts:942-961` (`syncAnyway`, "Sync without moving") goes from `markSettled` straight to `syncService.sync`.
- `main.ts:963-969` (`syncAfter`, "Sync the compendium now") calls bare `syncService.sync(latest)`.
- Neither runs `migrationService.reconcile`. `syncCompendium` does run it (`main.ts:761`).
- The prune itself is at `src/data/CompendiumSyncService.ts:299` and `src/data/CompendiumMigration.ts:359-364`.

**Mechanism.**
- Moves can be recorded in `state.migrated` without being adopted into the manifest in two ways:
  - write-ahead claims with no adoption yet, after process death (adoption only happens at 200-entry checkpoints or in the `finally`);
  - the run's `adopt()` failing. `adopt()` swallows the error and only warns (`CompendiumMigration.ts:554-559`), so the run still reports success.
- The Sync on these two paths sees those files with no manifest entry. It skips them as user content, and then the SC-710 hook empties the list.
- At base the list survived. The next `syncCompendium` reconcile adopted the files at their current bytes, and that same Sync updated them.
- At head nothing ever adopts them again. They stay frozen at legacy text, and every Sync reports them as "skipped to protect your changes".
- R3's premise ("moves recorded in state are adopted by the sync-start reconcile before the prune") is false on these two paths. The r1 report's Q3 answer covers only the `syncCompendium` route. R2 needs no crash at all.

**Failure scenarios (probes in `probes/zzSc710R3Probes.test.ts`):**
- **R1:**
  1. A 25-file migration. Obsidian dies on the 3rd move: 2 files moved, all 25 claimed, `incomplete: true`, no manifest.
  2. The user runs "Migrate compendium", and the preview opens.
  3. The user clicks "Sync without moving" (v4).
  4. Two more Sync commands.
  - Base: both moved files end at `official …`.
  - Head: both stay `legacy Abilities/Common Actions/…` and are absent from the manifest.
- **R2:**
  1. A 3-file migration whose final manifest write fails (EIO / EBUSY on the `.tmp` file). The run still shows "Compendium moved".
  2. The user clicks "Sync the compendium now".
  3. Two more Syncs.
  - Base: all 3 end updated.
  - Head: all 3 stay legacy, and the manifest's `files` is `{}`.
- Nothing is lost or trashed. This is the safe direction. But a migrated compendium can be pinned to pre-7.0.0 text, with a permanent "N skipped" Notice that blames the user ("your changes"). In R2 the whole compendium is affected (thousands of files in a real vault).
- Logs: `logs/probe-base.log` (R1/R2 pass), `logs/probe-head.log` (R1/R2 fail), snapshot diff in `logs/snap-base.jsonl` vs `logs/snap-head.jsonl` (R1-end, R2-end).

**Prescribed fix (tried in `dse-fix/`, not committed).** Reconcile before the Sync on both paths. Both hunks are in `offerMigration`, away from SC-653's `syncCompendium` hunk.

```ts
// syncAnyway, under its token, before markSettled:
await this.migrationService.reconcile(latest.root);
// syncAfter:
if (latest !== null) this.migrationService.reconcile(latest.root).then(() => this.syncService.sync(latest)).catch(() => {});
```

- Result: R1 and R2 pass. `test/unit/data` and `test/dom/framework` give 6146 passed / 3 skipped, 0 failed (`logs/fix-trial.log`).
- For `syncAfter`, reconcile writes nothing after a successful run: it returns early when nothing is added. So the e2e SYNC-M32/M33 file sets should be unchanged. I predict this but did not run it on the fix.
- Port R1 and R2 as committed DOM tests.
- Alternative, engine-side: pass the old and new manifests to the hook, and prune only the paths that one of them holds. Rejected: a claimed but never-arrived path then stays in the list, and a note the user writes there later is adopted, which is a D2 hole.
- If the owner prefers to accept the risk instead, R3 needs re-ruling with the correct premise.

### LOW-1: X3's title says "crash between the prune and the manifest save", but the test injects a failed prune

- `test/dom/framework/syncCompendiumMigrationAfterSync.test.ts` ("Q4b … X3"). The test makes the state write throw, so the prune fails and nothing is saved. That pins the order (it kills prune-after-save), but it is not the crash-after-prune window. X1 is the test that covers that window: the prune succeeds, then the manifest `.tmp` write fails, and the old manifest still manages the moved files.
- Fix: retitle X3 to "the prune fails on the first Sync (state write throws) → nothing saved; …", and say in X1's title that the prune already succeeded.

### INFO
1. **Stale doc after MEDIUM-1 (fold into its fix).** `CompendiumMigration.ts:489-493` says a destination "that arrived just before the crash is adopted on the next run". With the prune, that holds only if a reconcile precedes the next real Sync, which is what MEDIUM-1 restores. The `migrationState.ts:9-14` "converge after an interrupted run" has the same dependency. After the fix both are true again.
2. **M3 (the prune also clears `incomplete`, `declined` or `root`) is killed only by unit U1.** That is acceptable. Every real Sync already runs with both flags false: `markSettled` runs before every path that reaches `sync` with a pending offer. A cleared root is not observable once the list is empty.
3. **Non-atomic state write.** `MigrationStateStore.save` is a plain `adapter.write` (`migrationState.ts:83-87`), and now runs on the first Sync after a migration. A crash mid-write leaves JSON that `load` treats as absent. At that moment the flags are false and the list is being emptied, so nothing observable is lost. This is a pre-existing pattern.
4. **Sync concurrent with a run (SC-357).** Probe C1: a bare Sync lands while the run is held on its 3rd move. Head and base trees are byte-identical at every checkpoint (mid, run end, after 2 Syncs). Only the state list differs: the run's `finally` rewrites the full list, and the next real Sync empties it. Not worse.
5. **Clone-only jest skips.** In a clone outside the workspace, `test/dom/framework/token-coverage.test.ts` skips its 2-test describe (`workspaceMapAvailable`). With `DSE_TOKEN_MAP_PATH` set, that file is 9/9 (`logs/jest-tokcov.log`). So 15139/4 in the clone equals the implementer's 15141/2 (15143 total; +25 over base 15116/2).

## Probe results (head vs base, `logs/probe-{base,head}.log`, snapshots `logs/snap-*.jsonl`)

| id | scenario | base | head |
|---|---|---|---|
| R1 | crash mid-run → Migrate command → "Sync without moving" → 2 Syncs: moved files updated | pass | **FAIL** (MEDIUM-1) |
| R2 | run's final adoption write fails → "Sync now" → 2 Syncs: moved files updated | pass | **FAIL** (MEDIUM-1) |
| I1+I2 | unrelated notes (incl. CRLF + non-ASCII) byte-identical; two edited notes (a, b) through change/remove/re-add, no cross-talk, nothing trashed | FAIL (bug: both trashed) | pass |
| I3 | hand-edited moved note across 8 Syncs (remove / re-add / change cycles) | FAIL (trashed twice) | pass |
| I4 | user deletes a managed moved note → re-installed at release bytes → next release updates it (no skip) | pass | pass |
| I5 | never-migrated long sequence: tree, Notices, no state file | pass | pass, byte-identical to base apart from syncedAt |
| S1 | no state file: Sync never creates one | pass | pass |
| S2 | already-empty list: no state write on the next Sync | FAIL (list not emptied at base) | pass |
| S3 ×3 | corrupt state (bad JSON / unknown schema / non-array): Sync succeeds, file bytes left alone | pass | pass |
| G1 ×2 | Destination `/` or `""`: refused before the hook, state bytes unchanged | pass | pass |
| G2 | `applySync` into the vault root throws before the hook is called | pass | pass |
| G3 | SC-706: migrated at A, Sync into B, back to A → same window (legacy ×1), same tree as base | pass | pass (state list only) |
| C1 | Sync concurrent with a run (see INFO-4) | pass | pass, identical tree |
| M2 | Migrate command after a real Sync: "nothing to migrate", no change, list empty | FAIL (list kept at base) | pass |

## Mutants (jest: the 3 SC-710 test files + matrix + `compendiumMigration` + `syncCompendiumBugs` + probes; `logs/mut-*.log`)

| mutant | killed by (committed tests only) |
|---|---|
| M1 wiring removed (revert the prune) | P8c/P8d/P8e (migrated), D2a/b/c (migrated), Q2, Q3, X1, X2, X3, matrix "completed run, then Sync now" (12 committed) |
| M1b `forgetMovedPaths` no-op | the M1 set + U1, U6 P8c, U6 P8d (15 committed) |
| M2 prune AFTER save | U4, U5, X3 |
| M3 prune also clears incomplete/declined/root | U1 only |
| M3i prune also clears incomplete/declined | U1 only |
| M4 hook not awaited (`void`) | U5, U6 P8c, X3 |
| M5 prune writes even when absent/empty | U2, U3, plus 18 existing DOM tests (10 destination-folder cells, 3 next-Sync matrix cells, 1 failed-Sync, 2 legacy-window, 2 migration-window) |

e2e (`npm run e2e -- --only=SYNC-R06,SYNC-M32,SYNC-M33,SYNC-R05 --shards=1`, `logs/e2e-mut-*.log`):

| mutant | e2e |
|---|---|
| M1 | 0/4 ok: M32/M33/R05 fail on the `[STATE]` file set; R06 fails at the `migrated: []` assertion |
| M1, R06's two state assertions removed | R06 FAILS, timing out on the second v5 Sync's Notice. The page events show `compendium v5 synced — 0 new, 0 updated, 1 removed.` (the note went to the trash). `logs/e2e-mut-M1-nostate.log` |
| M2 | 4/4 ok (survives; jest X3/U4/U5 kill it) |
| M4 | 4/4 ok (survives; jest U5/U6/X3 kill it) |

## Gates

Every gate ran in the scratch clone at 5dc6a399.

| gate | result | vs implementer / base |
|---|---|---|
| tsc (incl. e2e) | rc 0 | same |
| lint | rc 0 | same |
| jest fresh | 15139 passed / 4 skipped / 15143; `token-coverage` with the map path is 9/9, so this equals 15141/2 | = r2 15141/2; base 15116/2 + 25 |
| e2e full (`--shards=4`, under `/tmp/dse-full-gate.lock`, load 23.6 at start) | `OBSIDIAN-E2E done: 952/971 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs`; SYNC-M32/M33/R05/R06 ok | r2 had 1 failed (INIT-W10, load); base 951/970 + R06 |
| lifecycle, 7 `--only` parts, each under the lock, load 0.2-3.2 | p1 21/21, p2 16/16, p3 9/9, p4 4/4, p5 7/7 (G-S59 passes), p6 4/4, p7 2/3 (G-S112 FAIL, the CRLF-slice message) = **63/64** | = base 63/64 (SC-719) |
| styles.css | head build and my own clean 1c7e9c73 build are both `50436d6b…e37e98` | shots 636 / freeze 280/280 / parity 0/0/24 carry |

## Commit hygiene and docs
- `git log --format=%(trailers)` is empty for dse 2be48635, 18a85879, 5dc6a399 and superproject 3af2e967.
- Superproject 3af2e967 touches `CHANGELOG.md` only (+4). The dse pointer shows as ` M draw-steel-elements`, unstaged, and `git diff --cached` is empty.
- No `zzSc710R1Probes` file is committed.
- The dse CHANGELOG [FIX] and the workspace bullet are literally true for the ticket path, as checked by I3, D2a-c and the I5 Notices. "Skipped to protect your changes" is the actual keptModified Notice text. Neither CHANGELOG claims anything about the MEDIUM-1 paths.
- The `migrationState.ts:32-35` and `reconcile` doc edits are true. See INFO-1 for the execute doc.
- `docs/` has no statement about the state list (grep), so nothing there is stale.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r3-review/`:
- `dse-clone/` (5dc6a399, clean), `dse-base/` (1c7e9c73 worktree of the clone), `dse-fix/` (5dc6a399 + the MEDIUM-1 trial fix, uncommitted)
- `probes/zzSc710R3Probes.test.ts`
- `scripts/` (every gate/probe/mutant script)
- `logs/`: `tsc.log`, `lint.log`, `jest-full.log`, `jest-tokcov.log`, `probe-base.log`, `probe-head.log`, `snap-base.jsonl`, `snap-head.jsonl`, `mut-M*.log`, `fix-trial.log`, `e2e-full-1.log(.meta)`, `lifecycle-part1..7.log`, `lifecycle.meta`, `base-build.log`, `e2e-mut-*.log`
