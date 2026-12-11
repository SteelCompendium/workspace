# SC-710 r5 scoped re-review (fix round + rebase)

## Executive summary
- **Verdict: FIX REQUIRED, tests only.** The product code is land-ready. The two test changes are below; the Notice in LOW-1 is the owner's call. Head: dse `8947a18e` on develop `a6dc9321`; superproject `53832ebb` on `f67b19c3` (both still the origin tips).
- Findings: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 3 · INFO 3.
- **O1 holds.**
  - Both bare Sync paths now reconcile before the Sync.
  - I checked all 6 `syncService.sync` call sites in the new main.ts; the list is complete, and each one is preceded by a reconcile. `applySync` has one caller, `sync()`.
  - My r3 probes R1 and R2 pass at head.
  - The committed R1/R2/R3 all fail without the fix: 3 failed with main.ts from c061b84f.
- **Test changes:**
  - **LOW-2:** R3 only exercises "Sync now". Mutant N5 (the "Sync without moving" reconcile failure swallowed, Sync runs anyway) survives every committed test.
  - **LOW-3 (O6):** X2 is vacuous. Its injected failure fired 0 times, and the "failing" Sync succeeded and saved v6. A reworked X2r is tested: it fires, passes at head, and kills M1, M2 and M4.
- **LOW-1:** a reconcile failure on these paths goes to console.error only. No Notice is shown, while a Sync failure on the same click shows one.
- **Rebase:**
  - dse range-diff: commit 1 `=`; commit 2 `!` (CHANGELOG context and hunk offsets only; product diff identical); commit 3 `!` (only R06→R07); commits 4 and 5 new.
  - Superproject: `!` for CHANGELOG context only.
  - The docs SC-419 rewrote are true.
- **Gates at 8947a18e:**
  - tsc 0, lint 0.
  - jest 15283 passed / 2 skipped (= r4; base 15255 + 28).
  - Targeted e2e (SYNC-R07, M32, M33, R05 plus the 22 SC-653 sync ids) 26/26 ok.
  - styles.css `4f9379d6…a239` = clean a6dc9321 build.
  - Full e2e and lifecycle were not re-run. The O1 delta only touches `offerMigration` callbacks, and r4 ran both at this head (1000/1016 ok, 0 failed; 63/64).
- Hygiene: `%(trailers)` is empty on all 5 dse commits and on 53832ebb. 53832ebb is `CHANGELOG.md` only; the dse pointer is unstaged and `diff --cached` is empty. The worktree is unchanged.

## 1. O1: reconcile before every real Sync (new main.ts)

| main.ts | path | reconcile before it |
|---|---|---|
| 806 | `syncCompendium`, manifest here | 765 |
| 819 | `syncCompendium`, SC-653 empty folder (`filesInRoot === 0`) | 765 |
| 894 | SC-653 window click ("Sync into" / trash then sync) | 765, in the call that opened the window (O7: dropped, SC-357) |
| 904 | `syncCompendium` fall-through | 765 |
| 1001 | `syncAnyway` | 998 (new) |
| 1018 | `syncAfter` | 1016 (new) |

- No other caller exists. I grepped `src/` and `main.ts` for `.sync(` and `applySync(`. `SettingsTab`, `CompendiumSearchModal` and `compendiumInsert` all go through `plugin.syncCompendium()`. SC-653 added no new sync entry point.
- The doc comments that say "only `syncAfter` calls `sync` bare" (`main.ts:748`, `CompendiumSyncService.ts:320`) are still true: it passes no busy token.

**Mutants** (jest over the SC-710 file, the matrix, `syncCompendiumBugs` and my r3+r5 probes; `logs/mut-*.log`):

| mutant | committed tests that kill it |
|---|---|
| N0: main.ts from c061b84f (no O1) | R1, R2, R3 |
| N1: drop the syncAnyway reconcile | R1 |
| N2: drop the syncAfter reconcile | R2, R3 |
| N3: syncAfter `.catch(() => {})` (swallow) | R3 |
| N4: syncAfter reconcile not awaited | R2, R3 |
| N5: syncAnyway reconcile failure swallowed (`.catch(() => 0)`), Sync proceeds | **none** (only my probe). This is LOW-2. |

- Under N2, one more test failed: `syncCompendiumBugs` SC-699 "current behaviour". It passes 3/3 alone under N2 and 3/3 at head, so it was a one-off flake in the 5-file run (INFO-1).

### LOW-1: a reconcile failure on these two clicks shows no Notice
- Where: `main.ts:998` (syncAnyway) and `main.ts:1016` (syncAfter), both caught by `logUnlessSyncReported` (`main.ts:363-365`). With `syncStarted` false, that function does `console.error` only.
- Probe facts (`logs/probe-facts.jsonl`), for both clicks:
  - no Sync and no `markSettled`;
  - `console.error("… compendium sync could not start:", EIO)`;
  - no Notice that mentions the failure;
  - the lock is free.
  - The user clicks "Sync the compendium now" or "Sync without moving", the window closes, and nothing visible happens. O1 asked that this error "surface the same way a sync error does on that path", and a Sync error shows `compendium sync failed — <msg>`.
- This matches SC-646's convention for failures before the Sync starts. `syncCompendium`'s own reconcile at 765 behaves the same way, so this is not a regression.
- Fix (owner's call): on these two paths, when `!syncStarted`, also show `new Notice(\`Draw Steel Elements: compendium sync failed — ${message}\`, 8000)`. Assert the Notice in R3. If the owner accepts SC-646's convention instead, no change.

### LOW-2: R3's title names both buttons but drives only "Sync now"
- `test/dom/framework/syncCompendiumMigrationAfterSync.test.ts`, R3. N5 survives.
- Fix: run R3 as `test.each` over `migration.preview.sync-anyway` and `migration.summary.sync-now`. My `probes/zzSc710R5Probes.test.ts` ("reconcile failure on the two bare paths") is a working template: open the preview for sync-anyway, or the summary for sync-now. Assert no `sync` call, no `markSettled` call, the console.error, and a free lock.

## 2. O2 / O3
- O2: the X1 and X3 titles now say what each tests. X1: "crash AFTER the prune: the prune succeeded, then the manifest write fails". X3: "the PRUNE fails on the first Sync". Both are accurate.
- O3: both doc comments are true after O1, and no edit was needed.
  - `CompendiumMigration.ts:539-543`: "adopted on the next run". Every real Sync now reconciles first too.
  - `migrationState.ts:9-14`: convergence after an interrupted run.

### LOW-3 (O6): X2 is vacuous. Prescribed fix tested
- Facts (`logs/probe-facts.jsonl`, an X2 copy with a counter):
  - the list after the first Sync has 0 entries;
  - the injected state-write failure **fired 0 times**;
  - the "failing" Sync did not throw and saved manifest `v6`, with the normal Notices.
  - So X2 duplicates P8d (migrated), and in r3 it killed no mutant that others did not.
- Fix: replace X2 with X2r, `probes/x2-rework.ts.txt`, which drops into the file as-is. X2r makes the list non-empty on a LATER Sync, via a second Migrate run that moves c's reappearing legacy file, as in Q2. It then fails the state write and asserts `failed > 0`, an unchanged manifest file, b kept through two more Syncs, c updated to C6, and an empty list at the end.
  - Head: pass.
  - M1 (no wiring): fail.
  - M2 (prune after save): fail, because a manifest was saved.
  - M4 (not awaited): fail, an unhandled `EIO state`.
  - Logs: `logs/x2r-*.log`.
  - The other option is to delete X2, since X3 covers a failed prune. X2r is better because it adds the later-Sync, non-empty-list case, which nothing else covers.

## 3. Rebase
- dse `git range-diff 1c7e9c73..5dc6a399 a6dc9321..8947a18e` (`logs/range-diff-dse.txt`):
  - 1 `=`.
  - 2 `!`: CHANGELOG context only. The product diff with CHANGELOG excluded is identical except for hunk offsets (348→362, 676→725, 92→94, 285→287).
  - 3 `!`: identical after normalising R06/R07.
  - 4 and 5 are new.
- The dse CHANGELOG SC-710 [FIX] bullet sits after SC-419's [FEATURE] bullet in the 7.0.0 section. Both are intact.
- Superproject `range-diff 3e77ecd2..3af2e967 f67b19c3..53832ebb` (`logs/range-diff-super.txt`): `!` for context only. The bullet sits after SC-653's "Move old compendium to trash" bullet. Both are intact, and the text is unchanged.
- ID rename: `[SYNC-R06]` is SC-653's (`legacy-window.e2e.ts:258`), and ours is `[SYNC-R07]` (`migration-summary.e2e.ts:237`). Each id appears once.
- Docs after SC-419 and SC-653:
  - `docs/compendium-sync.md:65-68` ("files removed upstream (that you haven't edited) are trashed. Only an unmodified compendium file is ever removed") is now true in migrated vaults too.
  - `:70` ("A note you edited is kept") is true.
  - `docs/migrating-to-7.md:160-161` ("After that first sync the usual rule applies: a note you edit later is kept, not replaced") is true.

## 4. Gates (scratch clone at 8947a18e)

| gate | result |
|---|---|
| tsc (incl. e2e) | rc 0 |
| lint | rc 0 |
| jest fresh (token-map path set) | 15283 passed / 2 skipped / 15285, the same as r4 |
| e2e `--only` 26 ids, `--shards=2`, load 7.4 | `26/26 ok, 0 failed`: SYNC-R07, M32, M33, R05 and SC-653's E01-E10, E12-E18, R03, R06, K01, K02, K08 |
| styles.css | head `4f9379d6…a239` = my clean a6dc9321 build |
| full e2e / lifecycle | not re-run. The delta is two `offerMigration` callbacks, which no lifecycle scenario exercises; r4 ran both at this head. |

## INFO
1. **SC-699 flake.** `syncCompendiumBugs.test.ts` SC-699 "current behaviour" (`:306`, `windowTitles()` empty) failed once in a 5-file jest run under N2. It passed 3/3 alone under N2 and at head. This is not SC-710 code. Watch it.
2. **syncAfter's reconcile runs before `sync()` takes its busy token,** the same bare pattern as before. A concurrent Sync reconciles for itself (SC-357 territory, not worse).
3. **O7 confirmed.** Line 894 relies on the reconcile at 765 from the call that opened the window.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r5-rereview/`:
- `dse-clone/` (8947a18e, clean), `dse-mut/` (8947a18e, clean), `dse-base/` (a6dc9321)
- `probes/zzSc710R5Probes.test.ts`, `probes/x2-rework.ts.txt`
- `scripts/`
- `logs/`: `tsc.log`, `lint.log`, `jest-full.log`, `mut-{head,N0..N5}.log`, `probe-head.log`, `probe-facts.jsonl`, `sc699-*.log`, `x2r-{head,M1,M2,M4}.log`, `e2e-targeted.log`, `base-build.log`, `range-diff-dse.txt`, `range-diff-super.txt`
