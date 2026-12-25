# GH358 r3 brief: fix round + rebase (implementer)

Context: `decisions.md`, `gh358-r1-brief.md` (sections 3 and 5: gates and footguns still apply), `gh358-r1-report.md`, `gh358-r2-review.md`, all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh358/`. Worktree `/home/scott/code/steelCompendium/worktrees/gh358/draw-steel-elements`, branch `gh358` at `d4499ed6`. Never call any tracker, never push, no AI attribution in commits.

## 1. Rebase first
`git -C <plugin dir> fetch origin && git -C <plugin dir> rebase origin/develop`; origin/develop must be `2a920d51`. If it is something else, stop and report. Both sides touch only `test/fakes/fakeObsidian.ts`; keep #366's code and our comment fix. After the rebase, grep the files #366 changed for the deleted names (the Step G list).

## 2. Fixes: the findings in `gh358-r2-review.md`, applied as prescribed there
- LOW-1: both places (the comment, and the test title together with its copy in `resolve-refs.json`).
- LOW-2: option (b), the key order check in `expectRecorded`, with the SC-186 case as a named exception whose reason is stated (SC-592 keeps the author's key order). Then make the README sentence match. Show that mutant M22 (hero `temp_stamina` filled before `current_stamina` in `parse`) is now red, and revert it.
- LOW-3 with FU2: rename `legacyBytes` to `expectedBytes` in `test/dom/elements/initiative.test.ts`, correct the listed header, comments and titles, and replace the self-comparison at line 2566 as prescribed. Leave `negotiation.test.ts` alone.
- NIT-1, NIT-2: as prescribed.
- FU1: the four line pointers in `src/elements/initiative/view.ts`, and the `dom-setup.test.ts:51` title.
- Survivors M25 and M26: add assertions in `initiative-resolve-refs.test.ts` that a creature's own `image` and own `name` win over the statblock's. Hand-written expectations, no recorded data. Show each mutant red, and revert.
- NIT-3 (`parseNegotiationData`) is OUT of scope: a separate issue covers it. Do not touch it.

If a prescription is wrong when you apply it, say so instead of forcing it.

## 3. Gates on the rebased head
tsc clean; lint 0 / 1 warning; `lint:review` 0 errors / at most 42 warnings; jest (base at `2a920d51` as reported by its owner: 16202 passed / 2 skipped; expected here = 16202 - 17 + the tests you add; account for any other difference); build, with `main.js` sha256 and size, `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`. The shots run may have cached `visual-harness/dist/obsidian-app.css`; then jest reads one more passed and one fewer skipped. Not lifecycle, e2e, shots, freeze, parity.

## 4. Report
`gh358-r3-report.md` in the same folder, executive summary of at most 10 lines first; inline if the write is blocked. Include the new shas, the old-to-new sha map, a finding-by-finding result, jest accounting, mutant results, and `Drive-by fixes:` / `Follow-ups:`. Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/gh358-r3-impl/`. Final text to the ticket-owner: raw facts only.
