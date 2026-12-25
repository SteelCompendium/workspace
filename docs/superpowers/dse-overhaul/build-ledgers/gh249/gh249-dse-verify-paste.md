# dse-verify paste for #249

Two exact replacements in `.claude/skills/dse-verify/SKILL.md`. Each old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

All numbers are for `5c15674e` on `b16117e2`. If another landing goes first, this branch has to be rebased: the sha, the counts and the `main.js` hash then change.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `b16117e2` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `5c15674e` (2026-12-25; GitHub #249 on `b16117e2`; a negotiation's options menu closes when an outside change replaces its card, and "Negotiation reset to initial state" is shown only once the write has landed, `src/elements/negotiation/view.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16348 passed / 1 skipped** (351 suites passed + 1 skipped) with the shots cache (+15 and one suite, `test/dom/elements/negotiation-options-menu.test.ts`); expect 16347 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1045/1052 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (+5: `NEGO-O20` to `NEGO-O23`, `NEGO-L10`) · lifecycle **66/66** · shots 656, `shots strict: OK` with the private HOME (1.15.1 asar; a plain local run exits 1 on #349) · freeze 320/320 · parity 0 / 0 / 24 · `main.js` sha256 `0d732a7f1b3189bb9d2d84099ce9faec5fe9a89139e858521c49f18481a5100e`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (unchanged). All gates ran once on this commit, no reruns. A test that looks for the reset Notice must wait for the write: it comes after the 400 ms save debounce, no longer at the click. `NEGO-L10` guards the case that must NOT close the menu: the card's own save redrawing it in Live Preview (`BlockHost.ownWriteAwaitingRedraw`). Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh249/`.

**PREVIOUS — dse develop @ `b16117e2` (2026-12-25;
````

## 2. Battery table, row 4b: today's e2e count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
(today `1040/1047 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, since GitHub #246 (+1: `MONT-W12`);
````

New:

````text
(today `1045/1052 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, since GitHub #249 (+5: `NEGO-O20` to `NEGO-O23`, `NEGO-L10`); 1040/1047 since GitHub #246 (+1: `MONT-W12`);
````
