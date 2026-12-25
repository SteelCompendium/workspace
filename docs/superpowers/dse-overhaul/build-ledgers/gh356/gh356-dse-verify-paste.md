# dse-verify paste for #356

One exact replacement in `.claude/skills/dse-verify/SKILL.md`. The old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

The sha is the reviewed branch head `2ed07425`. If landing changes it, change it here too. The Plugin CI result is not in the entry: add it once it is known.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `22a84995` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `2ed07425` (2026-12-25; GitHub #356 on `22a84995`; a narrow statblock wraps its five stats and five characteristics, usually 3 + 2, instead of cutting off Free Strike and Presence, `styles-source.css` only; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16421 passed / 1 skipped** (351 suites passed + 1 skipped) with the shots cache (no new test); expect 16420 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1049/1056 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (+4: `SBR-N01` to `SBR-N04`, `e2e/specs/sidebar/narrow-statblock.e2e.ts`; no new pair) · lifecycle **66/66** (21 · 16 · 9 · 4 · 7 · 4 · 5) · shots **656**, `shots strict: OK` with the private HOME · freeze **320/320** (no baseline line changed or added; `statblock-narrow` was already in it) · parity **0 / 0 / 24** · `main.js` sha256 `39c8ccaa2392821f5c137e55f5cd10fd5764c61bcc702a0a4bb5cefe51a96978` (unchanged), `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (**changed**, was `9209e985…`). Every gate ran once on `2ed07425`, no reruns. **Fold rule:** each row has a fold width, `--dse-sb-fold` (one per row and characteristics preference pair); below it a cell's basis is 28%, above it 0 as before. Any change to a cell's font, padding, gap or box must re-measure the fold widths, or the fifth cell drops to a line of its own (4 + 1). Knowingly left, nothing cut off: 4 + 1 in small bands at Large text 120% and for Stamina "SPECIAL" (real champions 394-411 px cards at 16 px); 2 + 2 + 1 on cards too narrow for three cells. Screen only: narrow print is still cut off, because fixing it moves frozen print bytes. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh356/`.

**PREVIOUS — dse develop @ `22a84995` (2026-12-25;
````
