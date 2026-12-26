# dse-verify paste for #371

One exact replacement, in `.claude/skills/dse-verify/SKILL.md`. The old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

Nothing else in the skill or in `.claude/orchestrate/PROJECT.md` needs a change: no gate, scenario count, freeze line or flake rule moved, and neither file names the deleted function.

This assumes #371 lands on `9e399530`. If another change lands first, the anchor and the numbers are out of date.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `9e399530` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `a1e7fc3b` (2026-12-25; GitHub #371 on `9e399530`; `parseNegotiationData`, a parser only the tests called, is deleted, no user-visible change; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16439 passed / 2 skipped** (352 suites passed + 1 skipped) in a fresh worktree (-2: the two tests of the deleted function); expect 16440 / 1 with the shots cache (not run) · e2e **`OBSIDIAN-E2E done: 1049/1056 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (no new scenario) · lifecycle **66/66** (no new scenario) · shots **656** (`shots strict: OK`), freeze **320/320**, parity **0 / 0 / 24** · `main.js` sha256 `15375c81de734d772ec0fc90d64df3d5819ef3ba5f60b8b14c8508a1428292cd` (**changed**, 25 bytes smaller: one unused `require("obsidian")` is gone, nothing else but renamed short identifiers), `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (unchanged). Every gate ran once on this commit, no reruns. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh371/`.

**PREVIOUS — dse develop @ `9e399530` (2026-12-25;
````
