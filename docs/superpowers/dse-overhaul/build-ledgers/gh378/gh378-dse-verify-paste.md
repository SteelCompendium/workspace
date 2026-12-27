# dse-verify paste for #378

Two exact replacements. Each old text occurs exactly once in the file as it stands now (CURRENT is `b3f6e448`). Replace only the quoted text; the rest of the line stays. No replacement is needed in `.claude/orchestrate/PROJECT.md`. The Plugin CI result is not in the entry; add it once it is known.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `b3f6e448` (2026-12-26;
````

New:

````text
**CURRENT — dse develop @ `c3bf15d7` (2026-12-26; GitHub #378 on `b3f6e448`; in an embed or hover preview a click is saved in the card it was made on, not in an identical one, `src/framework/host/ReadingModeBlockHost.ts`; also most of #376; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16735 passed / 1 skipped** (357 suites passed + 1 skipped) with the shots cache (+23 and one suite, `test/dom/framework/twin-embed-move.test.ts`); expect 16734 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1064/1070 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs`** (no new scenario) · lifecycle **69/69** (new `G-S378`, part 1; per part 23 · 16 · 9 · 4 · 7 · 4 · 6) · shots **656**, `shots strict: OK` · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `db3bbc20ecd61e6b3df1d8bc0b10b05e6dec86b101e601e77e50b25b93de8f2f` (**changed**), `styles.css` `264d5aa69acb9caa5a4ea21e279920dc40c0ddb50e0d6e2a722cd02d9efbc5ed` (unchanged). Every gate ran once, on `86eb9129`; the commit on top of it changes only `CHANGELOG.md`. **When two identical blocks come to read the same, Obsidian hands the drawn element of one to the other, with our card in it and no processor call.** So anything a card remembers about its block (last write, drawn line, an open window, an undo) can name the wrong block afterwards. Ask where the card is drawn now (`ownWrite`, `isSamePlace`), and test with the LOWER block clicked first: the other order does not show it. In an embed of one heading such a card is drawn again (`movedToTwin`); in a whole note it is not needed. **Check the note after each click:** a wrong click followed by a right one hides in a sum. Known and left: after a line or block is added or removed under an embedded heading, clicks on a handed card are refused with the Notice (rest of #376; redrawing it there too was tried and wrote into a wrong block in the fuzz, seed 21104); Undo toasts and open Stamina windows, #381. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh378/`.

**PREVIOUS — dse develop @ `b3f6e448` (2026-12-26;
````

## 2. Battery table, row 4: the count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
`OBSIDIAN-LIFECYCLE done: 68/68 ok, 0 failed` (**68 since GitHub #370 (`G-S370`, part 1, which now has 22 scenarios);
````

New:

````text
`OBSIDIAN-LIFECYCLE done: 69/69 ok, 0 failed` (**69 since GitHub #378 (`G-S378`, part 1, which now has 23 scenarios); 68 since GitHub #370 (`G-S370`, part 1);
````
