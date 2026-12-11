# SC-393 r10 report

## Executive summary
- STATUS: DONE. dse head `5561e4c3` (`sc393-stamina-nan`, 17 commits on **origin/develop a6dc9321**, not moved since r6), tree clean, nothing pushed. Superproject worktree `f67b19c3`; v2 and steelCompendium.github.io at its pins. All gates measured on a6dc9321 at the final HEAD.
- Fix (option a): `deferSquadDerivations` in `src/elements/initiative/model.ts` now needs a squad group with TWO OR MORE minion entries and at least one `statblock:` ref. A group with one minion entry (the builder shape) builds its pool and settles its bonus in `parse` again, so the Edit form's preview (parse output, no `resolveRefs`, SC-729) shows the pool. The form preview was not changed.
- Test: "r10: the builder shape (ONE minion entry with `statblock:` + `max_stamina:`, plus a captain) builds its pool in parse alone": pool 28, bonus active, with `parse` only. It fails with the change stashed. The r8 Q1/Q5 tests stay green.
- Gates: tsc 0, lint clean, jest 15385 passed / 1 skipped, lifecycle 63/64 (G-S112 only, SC-719), e2e first full run 1004/1021 ok with 1 failed (CTR-W12, unrelated counter test; passes alone under the lock; the full run is not re-claimed as green), shots 656, freeze 280/280, parity 0/0/24.

## Gates (base a6dc9321, final HEAD 5561e4c3)
- tsc (incl. `-p e2e`): 0 errors. Lint: clean.
- jest: `Tests: 1 skipped, 15385 passed, 15386 total`, 331 suites passed.
- Lifecycle (one flock hold): 21/21, 16/16, 9/9, 4/4, 7/7, 4/4; part 7 2/3 (G-S112 FAIL, SC-719). Union 63/64. G-S59 passed. SC-725: `demo-vault/DS Compendium` and `demo-vault/Harness` absent, nothing moved.
- e2e (same flock hold): `OBSIDIAN-E2E done: 1004/1021 ok, 1 failed, 16 known-bug, coverage: 558/558 pairs`. The one failure is CTR-W12 (counter, "after the write, reopening the note shows the counter at 1"): the reopened counter read empty. Nothing in this change touches the counter. Rerun alone under the lock: `CTR-W12 ok`, `1/1 ok` (partial run, coverage gate skipped). In r6 and r8 the same full run was 1005/1021 with 0 failed.
- shots: rc 0, 656 PNGs. Freeze: `freeze OK (280/280 ...)`. Parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0.

## Artifacts
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r10-impl/` (`life1..7.log`, `e2e-final.log`, `e2e-w12.log`, `jest-full-a.log`, `shots1.log`, `freeze1.log`, `parity1.log`).
- Docs: `.repo-docs/architecture.md` sentence updated.

## Drive-by fixes
- none.

## Follow-ups
- CTR-W12 looks like a load flake of the counter e2e (not seen in r6/r8); worth a ticket only if it recurs.
