# SC-393 r8 report

## Executive summary
- STATUS: DONE. dse head `16720a04` (`sc393-stamina-nan`, 16 commits on **origin/develop a6dc9321**, unchanged since r6), tree clean, nothing pushed. Superproject worktree `f67b19c3`; v2 and steelCompendium.github.io at its pins. All gates measured on a6dc9321 at the final HEAD.
- Fixed the r7 MED-1: in `parse`, a squad group with any string `statblock:` ref no longer builds its pool (`initMinionPool`) or reconciles an orphaned captain bonus (`reconcileOrphanedCaptainBonus`) (`deferSquadDerivations`, `src/elements/initiative/model.ts`). `resolveRefs` phase 3 already runs both, after refusals are known, so a captain with no `captain_of` binds to the first LIVE minion.
- Tests (`test/unit/model/initiative-stamina-state.test.ts`, "r8"): Q1 (Gorrre refused first / second / absent: pool 28, `captain_bonus_active`, pool max 28 in all three), Q5 (persisted bonus kept on load; an unrelated hero write saves the squad byte-for-byte), and a test that an inline squad (no ref) still builds its pool in `parse`. With the `model.ts` change stashed Q1 and Q5 fail.
- Gates: tsc 0, lint clean, jest 15384 passed / 1 skipped, lifecycle 63/64 (G-S112 only, SC-719), e2e 1005/1021 ok 0 failed 16 known-bug 558/558, shots 656, freeze 280/280, parity 0/0/24.
- Existing byte-identity tests (jest, lifecycle, e2e) are unchanged and green, which covers ref-bearing blocks with no refused creature.

## Gates (base a6dc9321, final HEAD 16720a04)
- tsc (incl. `-p e2e`): 0 errors. Lint: clean.
- jest: `Tests: 1 skipped, 15384 passed, 15385 total`, 331 suites passed.
- Lifecycle (one flock hold): 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, part 7 2/3 (G-S112 FAIL, SC-719). Union 63/64. G-S59 passed. SC-725: `demo-vault/DS Compendium` and `demo-vault/Harness` absent, nothing moved.
- e2e (same flock hold): `OBSIDIAN-E2E done: 1005/1021 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs`.
- shots: rc 0, 656 PNGs. Freeze: `freeze OK (280/280 ...)`. Parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0.

## Artifacts
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r8-impl/` (`life1..7.log`, `e2e-final.log`, `jest-full-a.log`, `shots1.log`, `freeze1.log`, `parity1.log`).
- Docs: one sentence added to `.repo-docs/architecture.md`.

## Drive-by fixes
- none.

## Follow-ups
- none new.
