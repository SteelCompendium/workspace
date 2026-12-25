# dse-verify paste for #342 / #365

Six exact replacements: five in `.claude/skills/dse-verify/SKILL.md`, one in `.claude/orchestrate/PROJECT.md`. Each old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

The Plugin CI result for `29829577` (run 51780749696) is not in the entry: it was still running when this was written. Add it once it is known.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `2a920d51` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `29829577` (2026-12-25; GitHub #342 and #365 on `2a920d51`; a mouse press on a card's button counts even when a save redraws the card before the button comes up, `src/framework/host/pressCarry.ts`; NOT released):** tsc clean · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16291 passed / 1 skipped** (352 suites passed + 1 skipped) with the shots cache (+88 and one suite, `test/dom/framework/pressCarry.test.ts`); expect 16290 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1039/1046 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (no new scenario) · lifecycle **66/66** (new `G-S342`, part 7, which now has 5; per part 21 · 16 · 9 · 4 · 7 · 4 · 5) · shots **656** (no FAIL), freeze **320/320**, parity **0 / 0 / 24** · `main.js` sha256 `6ce7fa8bf1bd43fb7783e46324184d105a6cdeded5445f5657d8af301f232bab`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (unchanged). All gates ran on this commit. **The `G-S61` flake (#365) is fixed by #342; `G-S61` itself is unchanged.** With the second write stalled by 116 to 123 ms, the timing that made it red, 0 of 192 clicks were lost on the prototype, 0 of 192 at `79e8ccff` and 0 of 96 at `cd8548ee` (this branch, before its last rebase and fix), against 9 of 192, 5 of 192 and 12 of 96 on develop. So the rerun rule in the `9117187e` entry below no longer applies: a red `G-S61`, those exact lines included, is a finding. **`G-S342`** forces the redraw into a real mouse press (it holds the note's write and lets it go after `pointerdown`) and fails if the pressed button did not leave the page in between; it is red on `9117187e`. Its two-pane tracker trials check that the press never reaches the other creature. Not covered by #342: the Space key (#368) and blocks pinned in the sidebar. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh342-press-lost-on-redraw/`.

**PREVIOUS — dse develop @ `2a920d51` (2026-12-25;
````

## 2. Battery table, row 4: the count

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
`OBSIDIAN-LIFECYCLE done: 65/65 ok, 0 failed` (**65 since GitHub #340 (`G-S340`, part 7).**
````

New:

````text
`OBSIDIAN-LIFECYCLE done: 66/66 ok, 0 failed` (**66 since GitHub #342 (`G-S342`, part 7, which now has 5 scenarios); 65 since GitHub #340 (`G-S340`, part 7).**
````

## 3. Battery table, row 4: the flake note

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
one lifecycle scenario is known to be flaky, G-S61 (#365, caused by #342)**
````

New:

````text
`G-S61` #365 is fixed by the #342 plugin fix; no lifecycle scenario is known to be flaky**
````

## 4. CI section, #347 bullet

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
One lifecycle flake is known open: G-S61 (#365).
````

New:

````text
No lifecycle flake is known open (`G-S61` #365 is fixed by #342).
````

## 5. `9117187e` entry: the rerun rule that later entries point to

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
0 of 60 each unforced. A red with exactly those lines: rerun part 4. Any other `G-S61` failure is a finding. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh360/`.
````

New:

````text
0 of 60 each unforced. **Fixed at `29829577` (#342): from there on, those lines are a finding too.** Before it, a red with exactly those lines: rerun part 4; any other `G-S61` failure is a finding. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh360/`.
````

## 6. Adapter, gates section

File: `.claude/orchestrate/PROJECT.md`

Old:

````text
One lifecycle scenario is known to be flaky, G-S61 (#365) (`G-S11`, #347, is fixed).
````

New:

````text
No lifecycle scenario is known to be flaky (`G-S61`, #365, and `G-S11`, #347, are fixed).
````
