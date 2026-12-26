# dse-verify paste for #181

Two exact replacements. Each old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

This assumes #181 lands on `ebc24649`. If another change lands first, the anchor, the sha and the numbers are out of date.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `ebc24649` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `647e826d` (2026-12-26; GitHub #181 on `ebc24649`; with no usable max Stamina a hero sheet's bar is read-only and says why, and the Stamina window refuses a max of 0 or below, `src/elements/hero/view.ts` and `src/views/StaminaEditModal.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16685 passed / 1 skipped** (355 suites passed + 1 skipped) with the shots cache (+13); expect 16684 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1064/1070 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`** (+2: `STAM-N01`, `STAM-N02`; no new pair) · lifecycle **67/67** (no new scenario) · shots **656**, `shots strict: OK` · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `dcd36e6110c861ea62e56945f3b97bcd93602f9818d1a517ea6410836aac38ea` (**changed**), `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (**changed**: one new hero rule). Every gate ran on this commit; the counted e2e run is the second, the first was aborted after 6 minutes (four Obsidian sessions hung at start-up, before any test, while another effort ran Obsidian outside the host lock). **A max Stamina that is not a finite number is written "?", not 0** (`maxText`, `src/framework/kit/StaminaBarPanel.ts`); a typed 0 is still written 0. A test that needs the Stamina window needs a max above 0: a hero whose class does not resolve must author `max_stamina`. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh181/`.

**PREVIOUS — dse develop @ `ebc24649` (2026-12-26;
````

## 2. Battery table, row 4b: the e2e count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
(today `1062/1068 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #200 (+7: `INIT-S02` to `INIT-S08`)
````

New:

````text
(today `1064/1070 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #181 (+2: `STAM-N01`, `STAM-N02`); 1062/1068 since GitHub #200 (+7: `INIT-S02` to `INIT-S08`)
````
