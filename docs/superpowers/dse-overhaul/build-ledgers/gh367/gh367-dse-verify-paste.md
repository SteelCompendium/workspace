# dse-verify paste for #367

Two exact replacements in `.claude/skills/dse-verify/SKILL.md`. Each old text occurs exactly once in the file as it stands now (CURRENT is `e79bb5b1`). Replace only the quoted text; the rest of the line stays.

No replacement is needed in `.claude/orchestrate/PROJECT.md`. The e2e row stays too: this branch adds no e2e test. The Plugin CI result is not in the entry; add it once it is known.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

Old:

````text
**CURRENT — dse develop @ `e79bb5b1` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `fae3f94f` (2026-12-26; GitHub #367 on `e79bb5b1`; quick clicks on a card are kept when another card's slow save, or its own, redraws it before they are saved, `src/framework/host/ReadingModeBlockHost.ts` and `viewRegistry.ts`; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16635 passed / 1 skipped** (354 suites passed + 1 skipped) with the shots cache (+76 and one suite: 74 in the new `test/dom/framework/edit-follows-block.test.ts`, 2 in `test/unit/framework/anchor.test.ts`); 16634 / 2 without it, as in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1055/1061 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`** (no new scenario) · lifecycle **67/67** (new `G-S367`, part 7, which now has 6; per part 21 · 16 · 9 · 4 · 7 · 4 · 6) · shots **656**, `shots strict: OK` · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `3d8d9b94277f6657cc37bc1f11d8e38789f27cf5737c2f1ae38e10ea7a1d2f42` (**changed**), `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` (unchanged). Every gate ran once on this commit, no reruns. **An unsaved edit belongs to a block by its place** (its number among the note's fenced blocks), never by its text, and only while no block or line was added or removed outside. **For any change to this code, jsdom and the fuzz are not enough:** they missed a freeze of Obsidian, clicks written into an identical block, and lost clicks that only real Obsidian with EVERY save held (150 to 1000 ms) showed. The trial plans and scripts are named in the ledger. **`G-S367`** holds the saves with gates, no timers; its `inline` cells report a frozen page as a FAIL and reload the window. `G-S64` (n) and (o) accept that the moved card has already written. Known and left: #376, #378, and clicks refused when lines are added or removed outside during a slow save. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh367/`.

**PREVIOUS — dse develop @ `e79bb5b1` (2026-12-26;
````

## 2. Battery table, row 4: the count

Old:

````text
`OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed` (**66 since GitHub #342 (`G-S342`, part 7, which now has 5 scenarios);
````

New:

````text
`OBSIDIAN-LIFECYCLE done: 67/67 ok, 0 failed` (**67 since GitHub #367 (`G-S367`, part 7, which now has 6 scenarios); 66 since GitHub #342 (`G-S342`, part 7);
````
