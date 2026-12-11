# SC-710 r2 implementer report

## Executive summary
- Status DONE_WITH_CONCERNS (host-load flakes only; no product concern). dse head `5dc6a399` on `1c7e9c73` (origin/develop unchanged); superproject `3af2e967` (CHANGELOG only; dse pointer left UNSTAGED).
- dse commits: `2be48635` tests (red on base: 19 fail), `18a85879` fix + docs/CHANGELOG, `5dc6a399` e2e.
- Mechanism (c) exactly as r1 spec: `applySync` awaits `beforeManifestSave` right before `store.save`; `forgetMovedPaths()` sets `migrated = []`; wired in `onload` only.
- Gates: tsc 0, lint 0; jest 15141 passed / 2 skipped (+25 over 15116); lifecycle 63/64 (only G-S112, SC-719); e2e full 951 ok / 1 failed (INIT-W10, load-40 flake, passes alone) / 19 known-bug, coverage 540/540, 971 total (+SYNC-R06).
- styles.css sha256 identical to a clean 1c7e9c73 build (`50436d6b...e37e98`): shots 636 / freeze 280/280 / parity 0/0/24 carry (not re-run).
- Deviations: none from the spec. docs/*.md untouched (already true after the fix).

## Commits
- dse `2be48635` test(SC-710): `test/unit/data/compendiumSyncMigrationState.test.ts` (U1-U6 + can-fail control, 8 tests), `test/dom/framework/syncCompendiumMigrationAfterSync.test.ts` (P8c/d/e, D2a/b/c each migrated+never; Q2, Q3, X1, X2, X3 = 17 tests), matrix assertion `migrated: []` in `syncCompendiumMatrix.test.ts`. `zzSc710R1Probes` not committed; its diagnostic test dropped.
- dse `18a85879` fix: `main.ts` (1 wiring line in onload), `src/data/CompendiumSyncService.ts` (hook field + call), `src/data/CompendiumMigration.ts` (`forgetMovedPaths`, reconcile doc), `src/data/migrationState.ts` (doc), dse `CHANGELOG.md` ([FIX] entry, 7.0.0 section).
- dse `5dc6a399` e2e: `[SYNC-R06]` added; SYNC-M32, SYNC-M33, SYNC-R05 got `[STATE]: null`.
- superproject `3af2e967`: workspace CHANGELOG `## Unreleased` bullet.

## Red on base
Tests committed first, run on 1c7e9c73 product code: 19 failed / 70 passed over the 3 files. All 11 migrated DOM probes (P8c/d/e, D2a/b/c, Q2, Q3, X1, X2, X3), the matrix assertion, and U1-U6 (7 unit tests incl. U6 P8c/P8d) fail; all never-migrated controls and the can-fail control pass. After the fix: 89/89. Log: scratchpad `jest-new-base.log`, `jest-new-fixed.log`.
e2e: SYNC-M32/M33/R05 failed before `[STATE]: null` (the state file is rewritten by the first Sync after a run), pass after. SYNC-R06 passes; with the main.ts wiring commented out it fails (at its `migrated: []` state assertion, so the later trash assertions were not reached in that mutant run; the trash path itself is pinned by jest P8c/P8d and the U6 can-fail control).

## Gates (measured)
- tsc (incl. e2e) rc 0; lint rc 0.
- jest full: Tests 15141 passed, 2 skipped (15143), 326 passed + 1 skipped suites. Delta +25 = 8 unit + 17 DOM.
- lifecycle, 7 parts: p1 21/21, p2 16/16, p3 9/9, p4 4/4, p5 6/7 (G-S59 FAIL at host load 12-20), p6 4/4, p7 2/3 (G-S112 FAIL = SC-719). G-S59: failed identically on a clean 1c7e9c73 build at the same load (latency 5.5 s), then PASSED alone at lower load (`lifecycle-s59b.log`). Union 63/64; the one failure is G-S112 (SC-719).
- e2e full: `OBSIDIAN-E2E done: 951/971 ok, 1 failed, 19 known-bug, coverage: 540/540 pairs` (--shards=4, load 17-40 from other efforts). The 1 failure: INIT-W10 (initiative, `expected 1 received 0`); passes alone (`e2e-w10.log`, 1/1). Not a Sync spec. Earlier full attempts (shards 4/3/2/1) died on `SevereServiceError: Failed to download and setup Obsidian` (60 s wait, host overload) and are not counted; the last of them was 780/969 with 171 startup failures. No test assertion failed in them.
- styles.css sha256: head build `50436d6ba738d5cf7411181f3305c861e321abed761e7168206b0d4c50e37e98`; clean 1c7e9c73 build `50436d6ba738d5cf7411181f3305c861e321abed761e7168206b0d4c50e37e98`. Identical, so shots 636 / freeze 280/280 / parity 0/0/24 carry; not re-run.

## Drive-by fixes:
None.

## Follow-ups:
- Full e2e is unreliable at host load above ~15 (wdio-obsidian 60 s startup wait): worth a retry/serialization note in dse-verify.
- r1 Q2 side observation (run 2 moves legacy bytes onto a still-managed path) dropped per ruling R4.

## Artifacts
- Scratchpad: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc710-r2-impl/ (jest-new-base.log, jest-new-fixed.log, jest-full.log, tsc2.log, lint2.log, lifecycle-part1..7.log, lifecycle-s59.log, lifecycle-s59-base.log, lifecycle-s59b.log, e2e-subset1/2/3.log, e2e-mutant.log, e2e-full6.log (the counted run), e2e-w10.log, styles-head-lifecyclebuild.css)
- Worktree: /home/scott/code/steelCompendium/worktrees/sc710-edited-note-trash-second-sync
