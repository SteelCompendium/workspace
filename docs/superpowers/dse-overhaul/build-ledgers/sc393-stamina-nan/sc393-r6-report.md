# SC-393 r6 report

## Executive summary
- STATUS: DONE. dse head `810d577c` (`sc393-stamina-nan`, 15 commits on **origin/develop a6dc9321**), tree clean, nothing pushed. Superproject worktree `f67b19c3` (contains origin/main e2651431); v2 and steelCompendium.github.io at its pins. All gates measured on a6dc9321 at the final HEAD.
- P5 fixed: a refused entry is now persisted exactly as the note had it. Parse still resizes/fills/repairs the live copy, but `serialize` writes a refused creature from a deep copy taken before parse touches it (`authoredCreatures` in `src/elements/initiative/model.ts`). Commit `810d577c`.
- Test (`test/unit/model/initiative-stamina-state.test.ts`, "r6"): refused squad entry with amount 4 and 2 instances; Advance round + a condition edit on another group + Set max on a hero; the entry's YAML (followed at once by the next group) is byte-for-byte the source's. Mutation-checked: with the `model.ts` change stashed the test fails. A second test pins that a `.nan` the refused entry holds is not rewritten.
- Gates: tsc 0, lint clean, jest 15381 passed / 1 skipped, lifecycle 63/64 (G-S112 only, SC-719), e2e 1005/1021 ok 0 failed 16 known-bug 558/558, shots 656, freeze 280/280, parity 0/0/24.
- Rebase onto a6dc9321: no conflicts; no package.json change; no duplicate e2e ids.

## Gates (base a6dc9321, final HEAD `810d577c`)
- tsc (incl. `-p e2e`): 0 errors. Lint: clean.
- jest: `Tests: 1 skipped, 15381 passed, 15382 total`, 331 suites passed (shots cache present, hence 1 skip).
- Lifecycle (one flock hold): parts 21/21, 16/16, 9/9, 4/4, 7/7, 4/4; part 7 2/3 with G-S112 FAIL (SC-719). Union 63/64. G-S59 passed first time, no rerun needed. SC-725: `demo-vault/DS Compendium` and `demo-vault/Harness` absent, nothing moved.
- e2e (flock): `OBSIDIAN-E2E done: 1005/1021 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs`.
- shots: rc 0, 656 PNGs (636 + 20). Freeze: `freeze OK (280/280 ...)`. Parity: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`, rc 0 (this run overlapped the lifecycle run).

## Artifacts
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r6-impl/` (`life1..7.log`, `e2e-final.log`, `jest-full-a.log`, `shots1.log`, `freeze1.log`, `parity1.log`).
- Screenshots: unchanged (`sc393-r3-shots/`).

## Drive-by fixes
- none.

## Follow-ups
- none new. (Earlier: MED-1 option (a) is Scott's call; SC-715 will want the squad exclusion revisited.)
