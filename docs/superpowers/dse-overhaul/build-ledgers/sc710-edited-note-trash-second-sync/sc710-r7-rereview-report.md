# SC-710 r7 scoped re-review (r6 tests-only fix + rebase onto SC-393)

## Executive summary
- **Verdict: LAND-READY.** dse `294372be` sits on develop `5561e4c3` and the superproject commit `f158cf3e` sits on main `303e341f`; both bases are the origin tips (ls-remote).
- Findings: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0 · INFO 1.
- **O9 holds.** R3 now runs for both buttons, and the committed tests kill both my mutants:
  - N5 ("Sync without moving" swallows the reconcile failure) is killed by R3 "Sync without moving".
  - N3 ("Sync now" swallows the error) is killed by R3 "Sync the compendium now".
- **O10 holds.** X2r's injected state-write failure fires: `failed > 0` passes at head. X2r kills M1, M2 and M4.
- No product change in the tests commit: `git diff 90921f28 294372be -- src main.ts styles-source.css` is empty. The commit changes 1 test file.
- **Range-diff:**
  - dse: 1, 3, 4, 5 are `=`; 2 is `!` (CHANGELOG context only, where SC-393's bullet replaced SC-419's as the neighbour; the product diff is identical); 6 is new.
  - Superproject: `=`.
- **Gates at 294372be:**
  - tsc 0, lint 0.
  - jest 15413 passed / 2 skipped (= r6; base 15385 with the cache or 15384/2 fresh, plus 29).
  - e2e `--only=SYNC-R07,SYNC-M32,SYNC-M33,SYNC-R05` gives 4/4 ok.
  - styles.css `cd9f2a2b…49d1` equals my own clean 5561e4c3 build.
  - I did not re-run full e2e or lifecycle: the product tree is unchanged, and r6 ran both at this head.
- Hygiene: no trailers on any of the 6 dse commits or on f158cf3e. f158cf3e changes `CHANGELOG.md` only; the dse pointer is unstaged and `diff --cached` is empty. The worktree is unchanged.

## Mutants against the committed tests
The tests run are `syncCompendiumMigrationAfterSync`, `compendiumSyncMigrationState` and `syncCompendiumMatrix` (103 tests). Logs are in `logs/mut-*.log`.

| mutant | killed by |
|---|---|
| head | 103/103 pass |
| N0: main.ts from ddf468aa (no reconcile fix) | R1, R2, R3 ×2 |
| N1: drop the syncAnyway reconcile | R1, R3 "Sync without moving" |
| N2: drop the syncAfter reconcile | R2, R3 "Sync the compendium now" |
| N3: syncAfter `.catch(() => {})` | R3 "Sync the compendium now" |
| N4: syncAfter reconcile not awaited | R3 "Sync the compendium now" |
| N5: syncAnyway reconcile failure swallowed, Sync proceeds | R3 "Sync without moving" (survived at r5) |
| M1: prune wiring removed | 12 tests, including X2r, X1, X3, P8c/d/e, D2a/b/c, Q2, Q3 and the matrix cell |
| M2: prune after the manifest save | U4, U5, X3, X2r |
| M4: prune not awaited | U5, U6 P8c, X3, X2r |

## Delta read
**R3 at `syncCompendiumMigrationAfterSync.test.ts`.**
- It is a `test.each` over both controls. For "Sync without moving" it opens the preview; for "Sync the compendium now" it runs the move and opens the summary.
- It asserts that no `sync` call happens, the `could not start` console.error, and `isBusy() === false`.
- It is the same as my r5 probe template, minus the `markSettled` assertion, which is harmless because N1 and N5 are covered.

**X2r.** It is the r5 rework verbatim, apart from the title wording. X2 is gone.

**O8.** SC-732 (no Notice) is out of scope; nothing was added, which is correct.

**Range-diff `!` on commit 2.**
- The 4 changed lines are the 2 lines of CHANGELOG context above the SC-710 bullet (SC-393's initiative bullet instead of SC-419's).
- The product diff of daeda2e2 and f9499448 with CHANGELOG excluded is identical (`diff` empty, `index` lines stripped).

## INFO
1. **Unchanged from r5.** The SC-699 jest flake (O11) did not recur in these runs. SC-732 tracks the console-only reconcile failure.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r7-rereview/`:
- `dse-clone/` (294372be), `dse-mut/` (294372be, clean), `dse-base/` (5561e4c3)
- `scripts/`
- `logs/`:
  - gates: `tsc.log`, `lint.log`, `jest-full.log`
  - mutants: `mut-{head,N0..N5,M1,M2,M4}.log`
  - e2e and builds: `e2e-targeted.log`, `base-build.log`
  - range-diffs: `range-diff-dse.txt`, `range-diff-super.txt`
