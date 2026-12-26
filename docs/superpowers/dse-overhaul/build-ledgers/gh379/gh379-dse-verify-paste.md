# dse-verify paste for #379

Three exact replacements, all in `.claude/skills/dse-verify/SKILL.md`. Each old text occurs exactly once in the file as it stands at workspace `e30bd59d`. Replace only the quoted text; the rest of the line stays.

This assumes #379 lands on `beae1017`. If another change lands first, the anchor, the sha and the numbers are out of date.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `beae1017` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `e79bb5b1` (2026-12-26; GitHub #379 on `beae1017`; `recoveries_max: .inf` in a stamina bar or a hero sheet is an error card and no longer crashes the tab, a `maximum` in both block schemas; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16559 passed / 1 skipped** (353 suites passed + 1 skipped) with the shots cache (+24: 9 in `test/dom/elements/staminaRecoveries.test.ts`, 12 in `test/dom/elements/heroSheet.test.ts`, 3 in `test/unit/elements/deriveHeroStats.test.ts`); expect 16558 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1055/1061 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`** (+1: `STAM-W01`, `e2e/specs/stamina-bar/stamina-recoveries.e2e.ts`; no new pair) · lifecycle **66/66** (no new scenario) · shots **656**, `shots strict: OK` · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `42d25e6f96bb3d7eb20bc507db46485edac80391e85b243c2148580f43325c9f` (**changed**), `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` (unchanged). Every gate ran once on this commit, no reruns. **A schema's `type: integer` accepts `.inf` and `1e999`** (the validator runs with `strict: false`, which turns ajv's `strictNumbers` off); a count that is drawn needs a `maximum` too. A compendium class note has no schema check, so `deriveRecoveriesMax` checks its `recoveries` itself. Known and left: a huge finite pool still draws one marker each, and in a hero sheet Respite writes a max Stamina of `.inf` or `.nan` into the note. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh379/`.

**PREVIOUS — dse develop @ `beae1017` (2026-12-26;
````

## 2. Battery table, row 4b: the count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
(today `1054/1060 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #262 (+2: `CTR-N02`, `STAM-SF04`; `CTR-N01` is fixed, so 6 known-bug);
````

New:

````text
(today `1055/1061 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #379 (+1: `STAM-W01`); 1054/1060 since GitHub #262 (+2: `CTR-N02`, `STAM-SF04`; `CTR-N01` is fixed, so 6 known-bug);
````

## 3. `426b9cee` entry: #379 is no longer open

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
Open: #379, the same endless drawing from `recoveries_max: .inf`.
````

New:

````text
The same endless drawing from `recoveries_max: .inf` is fixed by #379.
````
