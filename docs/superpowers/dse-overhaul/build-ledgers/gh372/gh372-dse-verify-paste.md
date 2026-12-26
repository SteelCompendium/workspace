# dse-verify paste for #372

One exact replacement, in `.claude/skills/dse-verify/SKILL.md`. The old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

This assumes #372 lands on `a1e7fc3b`. If another change lands first, the anchor, the sha and the numbers are out of date.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `a1e7fc3b` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `53d5ae53` (2026-12-25; GitHub #372 on `a1e7fc3b`; the folded line of a finished montage says "complete" in place of the round, `src/elements/montage/definition.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16450 passed / 2 skipped** (352 suites passed + 1 skipped) in a fresh worktree (+11: 8 in `montage.test.ts`, 3 rows in `chromeRollout.test.ts`); expect 16451 / 1 with the shots cache (not run) · e2e **`OBSIDIAN-E2E done: 1050/1057 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (+1: `MONT-C08`, `e2e/specs/montage/chrome.e2e.ts`; no new pair) · lifecycle **66/66** (no new scenario) · shots **656**, `shots strict: OK` with the private HOME · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `64c6bf872fe569f921d5c3bd0bb38476a16b77643634c88ad75a91a8e7a057c7` (**changed**), `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (unchanged). Every gate ran once on this commit, no reruns. A fold lasts for the session and outlives an e2e scenario, so a scenario that folds a card must unfold it again (`MONT-C08` does, in a `finally`). Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh372/`.

**PREVIOUS — dse develop @ `a1e7fc3b` (2026-12-25;
````
