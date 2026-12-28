# dse-verify paste for #359

Two exact replacements. Each old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays. If the landed sha is not `f70afc0b`, change it in section 1. Plugin CI on the landed commit is not in the entry; add it once it is known.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `c3bf15d7` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `f70afc0b` (2026-12-27; GitHub #359 and the CHANGELOG entries for 7.1.0, on `28e575db`, which is `c3bf15d7` plus the outside PRs #363, #362, #364, #329, #382, #383, #384; release recipe, version check, docs, no plugin code; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16814 passed / 2 skipped** in a fresh worktree (`28e575db`: 16805 / 2; +9 and one suite, `test/unit/build/checkVersions.test.ts`); expect one more passed and one fewer skipped with the shots cache · `main.js` sha256 `e89a16b2b76e99ce5671450eb182a7bf2a439721b2739850d0d557f543eafde3`, `styles.css` `bd055e86e67b52e15da0945365d6054d88d6e2666e3b669c95aecac6670ab22b`, both identical to `28e575db`'s. Not run on this commit, because the bundle is identical; taken from Plugin CI on `28e575db` (run 52223225421, green): e2e **`OBSIDIAN-E2E done: 1069/1074 ok, 0 failed, 5 known-bug, coverage: 569/569 pairs`** · lifecycle **69/69** (per part 23 · 16 · 9 · 4 · 7 · 4 · 6) · `shots strict: OK` · freeze **320/320**. **A version is bumped only with `just prep_release <x.y.z>`:** it writes `package.json`, `package-lock.json`, `manifest.json` and `versions.json`, and commits and publishes nothing; `just release` is gone. `checkVersions.test.ts` is red when the four disagree, or when an rc version is committed. **Flake on record:** e2e `NEGO-O22` (pinned sidebar) was red once on GitHub (run 52223180923 on `5cc328c0`), "Reset negotiation" not interactable; cause unknown, #385. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh359/`.

**PREVIOUS — dse develop @ `c3bf15d7` (2026-12-26;
````

## 2. Battery table, row 4b: the e2e count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
(today `1064/1070 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #181 (+2: `STAM-N01`, `STAM-N02`);
````

New:

````text
(today `1069/1074 ok, 0 failed, 5 known-bug, coverage: 569/569 pairs`, since the outside PRs up to #384; 1064/1070 since GitHub #181 (+2: `STAM-N01`, `STAM-N02`);
````
