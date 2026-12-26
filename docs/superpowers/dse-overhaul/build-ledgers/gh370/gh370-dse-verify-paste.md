# dse-verify paste for #370

Two exact replacements, both in `.claude/skills/dse-verify/SKILL.md`. Each old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

This assumes #370 lands on `647e826d` as `b3f6e448`. If another change lands first, the anchor, the sha and the numbers are out of date.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `647e826d` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `b3f6e448` (2026-12-26; GitHub #370 on `647e826d`; what is typed or ticked in a party or project card's boxes is kept when the card is drawn again, `src/framework/host/draftBoxes.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16712 passed / 1 skipped** (356 suites passed + 1 skipped) with the shots cache (+27 and one suite, `test/dom/framework/draftBoxes.test.ts`); expect 16711 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1064/1070 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`** (no new scenario: both cards are behind `experimental`) · lifecycle **68/68** (new `G-S370`, part 1; per part 22 · 16 · 9 · 4 · 7 · 4 · 6) · shots **656**, `shots strict: OK` · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `77f03cff20321ea233272cd9e6401d58e079859faf2ed1db4aa6f77281717018` (**changed**), `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (unchanged). Every gate ran once on this commit, no reruns. **`setTimeout(0)` is not the end of the task:** after a real key press or click Chromium holds timers back until the next frame (measured: up to 51 ms), so code that must be over "right after" something can still be live when the next thing happens. Only real input on a machine with little load shows it: `G-S370` cell 6 (leave the note and come back) was red 4 of 10 before the fix, and a loaded battery had hidden it. So repeat a new timing scenario alone, about 10 times, at low load; a red cell 6 is a finding, not a flake. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh370/`.

**PREVIOUS — dse develop @ `647e826d` (2026-12-26;
````

## 2. Battery table, row 4: the lifecycle count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
`OBSIDIAN-LIFECYCLE done: 67/67 ok, 0 failed` (**67 since GitHub #367 (`G-S367`, part 7, which now has 6 scenarios);
````

New:

````text
`OBSIDIAN-LIFECYCLE done: 68/68 ok, 0 failed` (**68 since GitHub #370 (`G-S370`, part 1, which now has 22 scenarios); 67 since GitHub #367 (`G-S367`, part 7, which now has 6 scenarios);
````
