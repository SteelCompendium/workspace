# gh378 r2: production version (implement)

## Executive summary
- READY_FOR_REVIEW. Head `68b0a51a` on base `ebc24649`, four commits, branch `gh378`, not pushed.
- (a) `3131ea4b`, (b) `aaac9655` (removable: `git revert` applies cleanly, jest of the new file then 15/15).
- Quick gates: tsc and tsc -p e2e clean; lint 0 errors 1 warning; lint:review 0 errors 42 warnings; jest 16691 passed / 2 skipped.
- `G-S378`: red on `ebc24649` in all of a-f; with (b) reverted exactly e and f red; 5/5 green on head; part 1 22/22.
- Found in the prototype: (b) closed an open block edit form (typed text lost), seen in real Obsidian. Fixed in (b).
- Found: (b) made a save 2 to 4 times slower in a whole-note embed of 50 counters. Fixed: (b) now acts only in part-of-note embeds and previews.
- Left: 50 identical counters in a HEADING embed save 58 / 106 ms slower (the redraws that (b) exists for).
- Not run: full lifecycle, e2e, shots, freeze, parity (owner resumes).

## Commits (base `ebc24649`; develop had not moved at the end)
| sha | what |
|---|---|
| `3131ea4b` | (a): the record counts only on the block it was written on; 15 jest tests; CHANGELOG bullet #378; architecture sentence |
| `aaac9655` | (b): a card handed to a twin in a part-of-note embed or preview is drawn again; open form kept; 5 more jest tests (3 of (a)'s heading tests flip from refused to saved); CHANGELOG bullet #376; architecture sentence |
| `cb722e98` | `G-S378` cells a-d, part 1, count 67 to 68 in AGENTS.md, CONTRIBUTING.md, .repo-docs/development.md, visual-harness/README.md, lifecycle-parts.mjs |
| `68b0a51a` | `G-S378` cells e, f (belong to (b)) |

To drop (b): revert `68b0a51a` and `aaac9655`.

Files: `src/framework/host/ReadingModeBlockHost.ts`, `src/framework/host/remountReused.ts` (comments only), `test/dom/framework/twin-embed-move.test.ts` (new, 20 tests), `visual-harness/obsidian-lifecycle.mjs`, `visual-harness/lifecycle-parts.mjs`, the docs above, `CHANGELOG.md`, `.repo-docs/architecture.md`. No CSS.

No drive-by fixes.

## Differences from the prototype (`c16fceae`)
1. **(b) only in an embed or preview of PART of a note** (link with `#`, or a link that cannot be told). In a whole-note embed the handed card is not redrawn: `ownWrite` already puts its clicks in the right block. This is the cheap early exit the brief allowed, and it changes which cards are redrawn. r1's close trials: all 3 wrong outcomes of (a) alone were on heading surfaces (`lp-head-p2`, `rv-head-c2`, `rv-hovh-c2`), none on a whole note. VETO POINT.
2. **An open block edit form stays open** through (b)'s redraw (`handedOn`, `keepFormOpenOn`). The prototype closed it. Real Obsidian, heading embed, + on the lower, its pencil, the upper then set to the same from outside, Reading view and Live Preview: base keeps the form and saves [6,46]; prototype bundle closes it, note stays [6,6]; head keeps it and saves [6,46] (`evidence/r2/logs/form.jsonl`).
3. `movedToTwin` judges the fence `reconcile` already read and answers "not moved" when section text and line are unchanged. It no longer calls `drawnPosition` (which refreshes the durable position from a method documented as read-only).
4. New helper `drawnInPart`, also used by `strictIfPart`.
5. Comments (`lastWrite`, `reusedBlockBody`, `takePinFromSection`, `reconcile`, `remountReused.ts` header, `keepFormOpenOn`).

(a) is the prototype's source, comments aside.

## Rules and tests (`twin-embed-move.test.ts`; break = one source edit, then restored)
Measured on the final head unless said (`mutations-head.json`, 20 tests).

| Rule (r1 section 7) | Tests | Break | Red |
|---|---|---|---|
| 1 issue order: callouts, quotes, two counters each, surges, hover | 5 `every click lands in its own block` | `ownWrite` returns `lastWrite` | all 5 |
| 2 the edit form of the handed card | `block edit form of the card that was handed up` | same | yes |
| 3 record counts while the section is behind, twin holds the number | `still counts while the section is behind` | record dropped whenever behind | yes, only it |
| 4 moved and outline changed (text above; identical callout above) | 2 `outline changed` | cannot tell: record counts | both, plus rule 6 |
| 5 moved while the section is behind | `handed on while its section is behind` | another place + behind: record counts | yes, only it |
| 6 a form's Save leaves no place | `a form's Save leaves no place` | Save keeps a place; a placeless record counts | yes, only it (both edits) |
| 7 part, link not placeable | `link cannot be placed` | `rebaseCardPin(..., this.lastWrite)` | yes, only it |
| 8 (a) alone: heading embed refused | at `3131ea4b`: `refused with the Notice` x3 | `ownWrite` removed | callouts, quotes red; plain stays green (base refuses too) |
| 8 (b): saved, also #376 plain and a never-written card | 3 `drawn again` + `never wrote` | `movedToTwin` not asked; judged by last write | 4, plus the cost test |
| accepted cost of (b) | `the accepted cost` | `movedToTwin` not asked | yes (then it saves) |
| (b) a card not handed on stays | `not handed on is not drawn again` | unknown place counts as moved | yes, only it |
| (b) whole note: no redraw | `it needs no redraw` | `drawnInPart` check removed | yes, only it |
| form stays open | `form stays open` | no `handedOn`; pane check kept | yes (both edits) |

At `3131ea4b` without (a) (file of `ebc24649`): 13 of 15 red (`mutations-commit-a.json`).

Note: with (b) narrowed, rules 1 and 2 are red without (a) on the final head, not only at (a)'s commit.

## Lifecycle `G-S378`
Cells: a whole-note embed RV, b LP, c hover RV, d pencil + Save (46) on the handed card, e heading embed RV with callouts, f #376's plain counters in a heading embed LP (1,0,0,1,0,1). Each asserts the move, the note and the cards after each step, no Notice, nothing outside the blocks changed.

"The move": the element the LOWER card is in after the first save is the one card 0 is in after the second. r1 section 8 says "before the first click"; that element is discarded by the first save.

| Run | Result | Log |
|---|---|---|
| base `ebc24649` `src`, cells a-d | a, b, c: [6,7] then [6,8], want [7,6], [7,7]; d: [6,46], want [46,6] | `base-ad.log` |
| (a) only, a-d | ok | `a-ad.log` |
| base, a-f | all six red; f also refuses with the Notice | `base-af.log` |
| (b) reverted (`src` of `3131ea4b`), a-f | a-d ok, e and f red (refused, Notice) | `a-af.log` |
| head, 5 in a row | 5/5 ok (`acd7542d`: same `src` and cells; only the part table moved after) | `final-1..5.log` |
| `--part=1/7` on `68b0a51a` | 22/22 ok, 4 min 25 s with build | `p1b.log` |
| `--part=7/7` (when `G-S378` was still in it) | 7/7 ok, 8 min | `part-7.log` |

The base and (b)-reverted runs used the scenario before the part move and before (b)'s early exits; neither touches the cells or the `src` those runs used.

Part choice: part 7 is now the longer one (about 8 min), so `G-S378` is in part 1. `--check-parts`: 68 scenarios, each in exactly one part.

## Cost: ms from the note's `modify` to the last card drawn (median of 4, Obsidian 1.15.1, base and head alternated, load 3 to 4)
50 identical counters. "first" = + on card 30, "second" = then + on card 0.

| Layout | first base / head | second base / head |
|---|---|---|
| whole-note embed, plain, RV | 27 / 36 | 52 / 38 |
| whole-note embed, plain, LP | 36 / 40 | 54 / 46 |
| whole-note embed, one callout, RV | 1978 / 1922 | 2008 / 1880 |
| whole-note embed, one callout, LP | 3234 / 3095 | 3425 / 3078 |
| heading embed, plain, RV | 38 / 96 | 50 / 156 |
| heading embed, one callout, RV | 4354 / 4117 | 4226 / 4122 |

- Heading plain: 18 then 49 cards are redrawn (base: 0 then 1). Every card below the written one shifts one element. Inferred: those redraws are most of the cost; `listFences` on that note takes 0.27 ms (node), two calls per judged card.
- Before the early exits (`cost-before-early-exit.jsonl`, load 9 to 30): whole callout first 11.7 s / 16.5 s head against 4.0 s base (RV / LP medians, noisy); whole plain second 251 / 348 ms against 52 / 78.
- The base cost of seconds for one callout of 50 counters is there without this change.

## Gates on `68b0a51a`
| Gate | Result |
|---|---|
| tsc, tsc -p e2e | exit 0 |
| lint | 0 errors, 1 warning |
| lint:review | 0 errors, 42 warnings |
| jest (fresh worktree, no shots cache) | 16691 passed, 2 skipped (baseline 16671/2 + 20) |
| build | exit 0; `main.js` `775a0416276ebd898125c883c61fd872a5eb5cd426aa4e7594d7d52108981e1f`; `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` |
| jest with the shots cache, full lifecycle, e2e, shots, freeze, parity | not run (brief) |

## Not verified
- The gates in the last row. Parts 2 to 6 of the lifecycle.
- Popouts, touch, mobile, other Obsidian versions, canvas.
- A heading HOVER preview with the final (b): no jsdom or lifecycle test of it (jsdom has a whole-note hover; r1 measured heading hovers on the prototype). Block-id embeds likewise.
- An embed inside a callout in Live Preview. A whole-note embed nested in a heading embed.
- Cost in hover previews.

## Follow-ups (none fixed)
1. (b) releases a handed card's view, so a window an element opened from it (stamina, initiative, montage) closes with it, in part-of-note embeds and previews only. Base keeps it open. From reading; not tried.
2. On base, `reconcile` releasing a card whose element was handed to a block with ANOTHER body closes an open block form the same way (`handedOn` is not set there). From reading; not tried.
3. Saving one counter in a callout of 50 takes 2 to 4 s, base and head alike.
