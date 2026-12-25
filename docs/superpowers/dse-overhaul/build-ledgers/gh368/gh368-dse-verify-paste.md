# dse-verify paste for #368

Two exact replacements, both in `.claude/skills/dse-verify/SKILL.md` (checked against workspace main `b456e9c4`). Each old text occurs exactly once. Replace only the quoted text; the rest of the line stays.

The Plugin CI result for the landed commit is not in the entry. Add it once it is known. If the landing changes the sha `22a84995`, change it in both replacements.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

Old:

````text
**CURRENT — dse develop @ `5c15674e` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `22a84995` (2026-12-25; GitHub #368 on `5c15674e`; Space on a card's button counts even when the card is redrawn before the key comes up, and collapse headers and tabs no longer lose such a press with either input, `src/framework/host/pressCarry.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16421 passed / 1 skipped** (351 suites passed + 1 skipped) with the shots cache (+73, all in `test/dom/framework/pressCarry.test.ts`, now 161); expect 16420 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1045/1052 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (no new scenario) · lifecycle **66/66** (no new scenario; `G-S342` now presses with Space too) · shots 656, `shots strict: OK` with the private HOME · freeze 320/320 · parity 0 / 0 / 24 · `main.js` sha256 `39c8ccaa2392821f5c137e55f5cd10fd5764c61bcc702a0a4bb5cefe51a96978`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (unchanged). Lifecycle, e2e, shots, freeze and parity ran once on `f419d93b`; the one commit after it adds 3 tests, and tsc, lint, `lint:review`, jest and the build ran again on `22a84995` with the same `main.js`. **`G-S342`** has 6 keyboard cells: Reading view and Live Preview, Space on the saved card, on its twin, and with the focus moved to `-` before the key up (nothing may happen); its 4 Space positives are red on `29829577`. Enter needs no cover: the browser clicks at its key down. A clone outside a workspace skips 2 more jest tests (`token-coverage`). Still lost: Space on a task checkbox or `<details>` summary in a card's text in Live Preview when that card's own save redraws it, one press on a card collapsed and expanded since it was last drawn, and blocks pinned in the sidebar. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh368/`.

**PREVIOUS — dse develop @ `5c15674e` (2026-12-25;
````

## 2. `29829577` entry: Space is covered now

Old:

````text
Not covered by #342: the Space key (#368) and blocks pinned in the sidebar.
````

New:

````text
Not covered by #342: the Space key (fixed at `22a84995`, #368) and blocks pinned in the sidebar.
````
