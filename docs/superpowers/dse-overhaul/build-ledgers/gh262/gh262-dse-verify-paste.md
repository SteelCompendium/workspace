# dse-verify paste for #262

Two exact replacements, both in `.claude/skills/dse-verify/SKILL.md`. Each old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

This assumes #262 lands on `426b9cee`. If another change lands first, the anchor, the sha and the numbers are out of date.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `426b9cee` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `beae1017` (2026-12-26; GitHub #262 on `426b9cee`; the mouse wheel no longer changes a focused number box in any card or window, `display: none` on the spin buttons in `styles-source.css`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16535 passed / 1 skipped** (353 suites passed + 1 skipped) with the shots cache (+5); expect 16534 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1054/1060 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`** (+2: `CTR-N02`, `STAM-SF04`; `CTR-N01` is no longer a known bug, so **6** known-bug, not 7; no new pair) · lifecycle **66/66** (no new scenario) · shots **656**, `shots strict: OK` · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `a609a3632965dcc495ff35678bd4a47dd15ae44c50a1b690c275b08101188ae6` (unchanged), `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` (**changed**). e2e, lifecycle, shots, freeze and parity ran once at `ca23ca76`; the last commit on top changes one jest file and one comment in `shoot.mjs`, and both built files are identical. **`appearance: none` hides a number box's spin button but does not disable it:** it stays in the layout, 0 px wide, and Chromium 150 still steps the focused box through it on a wheel notch, only when nothing under the pointer can scroll that way. So a wheel test needs a page that cannot scroll, and a real wheel (`e2e/driver/wheel.ts`), or it is green without the fix. Never look up an installed Obsidian's version by running it (`/opt/Obsidian/obsidian --version` starts the app on the real screen with the real profile). Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh262/`.

**PREVIOUS — dse develop @ `426b9cee` (2026-12-26;
````

## 2. Battery table, row 4b: the count (it was three count changes behind)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
(today `1045/1052 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, since GitHub #249 (+5: `NEGO-O20` to `NEGO-O23`, `NEGO-L10`);
````

New:

````text
(today `1054/1060 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`, since GitHub #262 (+2: `CTR-N02`, `STAM-SF04`; `CTR-N01` is fixed, so 6 known-bug); 1051/1058 since GitHub #377 (+1: `MONT-W13`); 1050/1057 since GitHub #372 (+1: `MONT-C08`); 1049/1056 since GitHub #356 (+4: `SBR-N01` to `SBR-N04`); 1045/1052 since GitHub #249 (+5: `NEGO-O20` to `NEGO-O23`, `NEGO-L10`);
````
