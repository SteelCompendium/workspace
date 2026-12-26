# gh370 r1 — probe and prototype

## Executive summary
1. Prototype committed on local branch `gh370-r1-proto`, head `136a7950` (3 commits on `beae1017`): new `src/framework/host/draftBoxes.ts` (115 lines) + 19 lines in the two views + 1 comment line in `pressCarry.ts`. No file #367 rewrites is touched.
2. Base (Obsidian 1.15.1, 13 causes x 2 cards x 2 modes, 3 tries each): 36 of 52 cells lose the boxes 3/3, 16 lose them 0/3 (no redraw of the card, or Reading view's own save, which moves the card). Prototype: 0/3 in all 52. Sidebar, hover preview and embeds: lost on base, kept on the prototype.
3. Order: Reading view / embed / hover = new card first, old one released 10-20 ms later. Live Preview = old released first, new card built in the same task. So no clock is needed: a card hands over only while it is alive or until the end of the task it was released in. That answers SC-605's "abandoned draft" warning and gives D4 for close, navigate away and back, delete and retype.
4. Same block = same place (`isDrawnFrom`, already there from #342), or moved but still the only block that reads so before and after; same Reading view / editor / embed. Otherwise: fresh boxes.
5. Held press on Add / Award (mouse and Space) over the redraw is now delivered once with the typed numbers (3/3 each, both modes; base: lost).
6. 48 attacks (93 mode cells). A draft in the wrong block is left in 2 of them, identical on develop: Obsidian moves an element without telling the plugin. The prototype also fixes two wrong-block cases develop has.
7. Judgment calls for you: (a) "identical twin deleted, its element handed to the survivor" stays as on develop; (b) a draft waits in the hidden mode of a pane; (c) focus is not kept.
8. Combined with #367's `src` patch (head `2e6f7cb9`): applies, tsc clean, same results.
9. Not run: full jest, full lifecycle, e2e, shots, freeze, popout windows, mobile.

## 1. Base results (bundle of `beae1017`, sha256 `a609a363...`)
n lost / n tried. "same card" = no redraw. Typed with real clicks and inserted text; project = all five boxes, party = the one box.

| Cause | project RV | project LP | party RV | party LP |
|---|---|---|---|---|
| neighbour's save, in one callout | 3/3 | 3/3 | 3/3 | 3/3 |
| neighbour's save, card alone in the note | 0/3 (same card) | 0/3 | 0/3 | 0/3 |
| other pane: neighbour saves (callout) | 3/3 | 3/3 | 3/3 | 3/3 |
| other pane: this card saves (callout) | 3/3 | 3/3 | 3/3 | 3/3 |
| other pane: this card saves (alone) | 3/3 | 3/3 | 3/3 | 3/3 |
| own save, typed after the press (callout) | 0/3 (card moved, SC-340) | 3/3 | 0/3 | 3/3 |
| own save, typed after the press (alone) | 0/3 | 3/3 | 0/3 | 3/3 |
| own button that uses no box (Log respite / Convert) | 3/3 | 3/3 | 3/3 | 3/3 |
| outside: line added above (callout) | 0/3 (same card) | 0/3 | 0/3 | 0/3 |
| outside: line added above (alone) | 0/3 | 0/3 | 0/3 | 0/3 |
| outside: own block edited (callout) | 3/3 | 3/3 | 3/3 | 3/3 |
| outside: own block edited (alone) | 3/3 | 3/3 | 3/3 | 3/3 |
| project card above logs a roll (its lines grow) | 3/3 | 3/3 | 3/3 | 3/3 |

One check each, both cards: pinned sidebar, outside edit of the block: lost; its own button: lost; line above / neighbour in the note: kept (not redrawn). Hover preview, embed in Reading view, embed in Live Preview, each with neighbour's save and own block edited: lost.

### Order (ms after vault `modify`, one representative trace per surface; the other causes had the same order)
| Surface | trace |
|---|---|
| Reading view | new card's view built 4.9; old element out of the page 4.8; old view released 16.0. The old card no longer has a section when the new one is built (`drawnPosition()` null) |
| Live Preview | old view released 3.2 (element still in the page, old position still readable); new view built 8.8; both in one task (the page's MutationObserver callback, a microtask, runs after both) |
| Embed / hover preview, in either mode | as Reading view |
| Navigate away and back, RV | old released at 7-9, new built at 24 at the earliest, in a later task |
| Navigate away and back, LP | old released at 1 (the pane already names the other note, no position); new built at 28 at the earliest |

In Live Preview a plain (not callout) card whose identical twin sits below already reports the TWIN's line when it is released. So the place must be read before the redraw, never at the release.

### Focus while typing (measure only; same on base and prototype; party in Live Preview was not reached)
- Redraw caused by anything but the own save: focus falls to `<body>` (RV and LP). Real key presses after that are dropped; nothing is typed into the note.
- Own save, RV: focus and further typing kept (typed 1, redraw, 5, 5 = 155). Own save, LP (project measured): focus goes to the card's root (`dse-chrome-anchor`), because the box has no `data-dse-control` id; keys dropped.
- Consequence with the fix: someone typing "15" as the redraw falls between the keys is left with "1" (develop: an empty box). Visible, but it looks like a finished number.
- Proposal, not built: control ids on the six boxes give LP own saves for free (SC-602 carries by id; inferred, not tried). For the other causes: `keep` notes which box had focus (focus / blur), the successor focuses the same-named box when focus is on `<body>`: about 8 lines in `draftBoxes.ts`. A number box has no caret API, so where the caret lands must be measured first. I would leave it to #256.

## 2. The design
`DraftBoxes`, one per view: `new DraftBoxes(this, this.cx)`, `keep(name, box, owner)` when a box is built, `reset(...names)` in the button that uses it.
- What is typed is recorded on `input` (value and checked, so an emptied box stays empty) in the view's own object. Own rebuilds (`update()`, the sidebar's refresh) therefore keep it with nothing more: D3 is two lines of `reset`.
- A new view takes over in its constructor, from the one card that qualifies. The old card's boxes go back to how they were built, because its element may live on at an identical block.
- Usually nobody has typed anything: then the cost is one `Set.size` check per card, plus one vault `modify` listener per party / project card.

**When** (the SC-605 warning). A draft is not abandoned if its box is on the card at the moment that card is replaced. "At that moment" is structural: the old card is still loaded, or was released earlier in the same task (`setTimeout(0)` ends it).

**Which block, exactly.** The place P (note text, language, fence lines, body) is read at each `input`, and again at each `modify` of the note, before that change is drawn. A new card N takes the draft of card O when all hold:
1. same note path;
2. same embed, else same editor (`.cm-content`) or Reading view (`.markdown-reading-view`) element; if one of the two is drawn off the page (scrolled away), same `docId`;
3. O does not itself still stand on N's line (then N is a second copy);
4. same block: EITHER N's body equals P's body and exactly one block of the language reads so in P's text and exactly one in N's text (moved), OR `N.isDrawnFrom(P, O.lastKnownBody)`: the fence line maps the same way head-first and tail-first, and the body is P's or the one O wrote or nothing outside the block changed, and if the number of blocks of the language changed, no twin exists;
5. exactly one card qualifies.
At a `modify`, if O's place no longer passes rule 4 against its previous P, P is dropped: the boxes stay as they are on screen, but nothing is handed over until something is typed again.

**Not told apart:** a project block replaced in place by a different project in one edit reads as "this block was edited" (D2 asks for that): the draft stays.

**Why not the SC-605 seam:** Live Preview only, own save only, keyed by line, 1.5 s clock, and its claim sits in `pipeline.ts`, which #367 rewrites. Widening it would touch four shared files and still need all of the above. `SessionStore` has no end of life short of plugin unload.

**#232 later:** works as is if the view is built without waiting for the disk. A view whose parse waits (reference resolving) is constructed in a later task: in Live Preview it would take nothing. Check this first for the initiative tracker. (inferred, from the pipeline's awaits)

## 3. Prototype results (final commit `136a7950`)
- The 52 cells of table 1, same three tries each: **0/3 lost in every cell**.
- Sidebar, hover, embed RV, embed LP (one try each, both cards): all kept.
- Navigate away and back (awaited / 150 ms / history back), leaf rebuilt, other mode: boxes fresh, both modes.

## 4. Attacks
3 tries per cell on the prototype, 2 on base (base ran 45 of the 48; the three rows marked * were not run there). RV and LP gave the same unless said.

| Attack | base | prototype |
|---|---|---|
| twins in a callout, 15 and 22, neighbour saves | both lost | 15, 22 |
| twins in a callout, one filled, upper logs a respite in the other pane | lost | right box, other box and other pane empty |
| plain twins, upper filled, upper logs a respite in the other pane | **15 shows in the LOWER twin** | 15 in the upper |
| plain twins, both filled, same | **upper empty, 15 in the lower** | 15 in the upper, lower fresh (22 lost) |
| plain twins, both filled, upper's own Log respite | both lost | 15, 22 |
| **plain twins, upper filled, upper deleted outside** | **survivor shows 15** | **same as base** |
| * then the next save of the survivor | not run | fresh |
| plain twins, lower filled, upper deleted | fresh | fresh |
| twins in a callout, one filled, upper deleted | fresh | fresh |
| identical card added above in the callout | fresh | fresh |
| identical card added elsewhere, then mine deleted | fresh | fresh |
| other card above removed / added; two cards swapped; mine moved below another | lost | follows its card |
| my card deleted, another project moves to its line (callout, plain) | fresh | fresh |
| two panes, different drafts / one draft | lost | each its own |
| note embedded twice in one note, 15 and 22 | lost | 15, 22 |
| block deleted, put back 100 ms later; cut and undone in the LP editor | fresh | fresh |
| **deleted and put back at once (two writes back to back), RV** | **15 (never redrawn)** | same (LP: fresh) |
| box emptied just before the redraw (party: "" not 1) | party back to 1 | stays empty |
| typed between the press on + and its save | lost | kept |
| Add pressed right after the redraw | row `roll 0, points 0` | row 15 / 37 with breakthrough, one row |
| Add held across the redraw, mouse / Space | press lost | one row 15 / 37 |
| Award held across the redraw, mouse | press lost, 0 victories | 5 victories, box back to 1 |
| Add, own save, then another save | all empty | used three stay empty, Characteristic and Skill stay |
| Roll / Convert | wipe everything | Roll: only Characteristic and Skill reset; Convert: box stays |
| 20 outside edits 0-12 ms apart; 12 more with the goal lookup slowed to 60 ms | lost | kept |
| own Log respite and neighbour's + at once | box lost, both saved | kept, both saved |
| scrolled away, other pane saves, scrolled back | lost | RV kept, LP lost |
| neighbour and own block changed in one edit | lost | lost |
| own block broken YAML for 400 ms | lost | lost |
| cursor put into the block in LP (source shows), then out | lost | lost |
| note closed and opened in a new tab | fresh | fresh |
| * card copied below by hand in the LP editor (nothing saved yet), original deleted 0.3 s later | not run | 15 followed the copy 1 of 3, fresh 2 of 3 |
| * party twins, lower filled, neighbour saves twice | not run | 1, 5 |

**Reading view to Live Preview and back.** The pane keeps both cards alive, one hidden. A switch shows the other mode's card, with its own (fresh) boxes; back again, the first text is still there. That is develop's behaviour. New: a save in the meantime no longer wipes the hidden card, so a number typed in Reading view and then logged by hand in Live Preview is still in the box on return. I recommend leaving it (it is the box as the user left it); carrying across modes would put two live drafts of one card in play. Veto point.

## 5. What stays lost or wrong, and why
Wrong block, both as on develop:
- Upper of two identical PLAIN cards deleted from outside: Obsidian gives its element, typed text and all, to the survivor and calls no processor. The two cards read the same, so the user sees one of two equal cards go. At the survivor's next redraw it is fresh. Closing it needs a check after Obsidian has drawn, with no event to hang it on; I advise against it.
- Delete and restore back to back in RV: the card was never redrawn, so nothing of ours runs.

Lost (fresh boxes):
- twins that cannot be told apart; the lower of two filled plain twins when the upper one is saved elsewhere (its element is dropped);
- one edit that changes the card's block AND something outside it (a sync of several changes): text alone cannot tell it from a swap;
- the block unreadable for a moment (error card), or opened as source in Live Preview;
- LP, card scrolled off the page when the redraw comes (the new one is drawn only on scrolling back);
- a card inside another card's text (no position of its own; inferred), and text a number box cannot hold ("1e": its value reads empty; inferred).

## 6. Tests for r2
Lifecycle, red on base (one new scenario, `G-S370`; it must also be named in `lifecycle-parts.mjs`; the count "66" stands in several texts, `grep -n "66"`):
1. RV and LP: project in a callout, five boxes filled, neighbour's +: all five kept; then Add: exactly one row 15 / 37.
2. RV and LP: party, 5, save from the other pane; Award gives 5; the other pane's box stays 1.
3. RV and LP: real mouse press on Add held over the redraw: one row with the typed numbers (`gs342Hold` / `gs342Probe` give the timing).
4. RV and LP: plain twins, 15 in the upper, upper saved in the other pane: 15 in the upper, lower empty (base: 15 in the lower).
5. LP: own save, number typed in the debounce: kept.
Lifecycle, green on base, guards D4:
6. RV and LP: away and back; block deleted, put back after 100 ms: fresh.
7. identical card added elsewhere, then the original deleted: fresh (red on `fd6b78c7`).

Jest (`draftBoxes.test.ts`, on the host harness of `test/dom/framework/pressCarry.test.ts`; views in `party.test.ts` / `project.test.ts`):
- each of the five rules has a case that fails without it: other path, other surface with the same text, `docId` when off the page, second copy while the old one stands, two candidates;
- moved unique block; identical block added or removed: refused; swapped bodies;
- released, one macrotask later: nothing; same task: taken;
- old card's boxes back to as built after the hand-over; emptied box; checkbox;
- position dropped at a `modify` that makes the place doubtful, back after new input (red on `72c0d619`);
- D3 per button, on a fake host too: Add, Roll, Award reset their own; Log respite, Convert reset nothing; Award with 0 changes nothing;
- hand-over while the successor's boxes are not built yet (slow `resolveGoal`), then a second hand-over;
- `refreshFromOutside` keeps the draft (sidebar);
- press carry: `shownOn` equal after a hand-over, so the click is delivered.

## 7. Files
| File | lines |
|---|---|
| `src/framework/host/draftBoxes.ts` (new) | +115 (19 of them header) |
| `src/elements/project/view.ts` | +13 |
| `src/elements/party/view.ts` | +6 |
| `src/framework/host/pressCarry.ts` | 1 comment line |

Gates run: `tsc --noEmit` clean; eslint on the touched files clean, with the review config too; jest `party`, `project`, `test/dom/framework`: 78 suites, 6531 passed. `tsc -p e2e`, full lint and full jest not run. r2 should squash the three commits.

## 8. Where it meets #367
Its `src` diff at `2e6f7cb9` applied with no conflict over the prototype; tsc clean. Table 1 (one try per cell) was run on the merge with `72c0d619`: 0 lost of 52. The attacks (one try per cell) with the final commit: same verdict in every cell (the hand-copy one, which varies, aside).
- `adoptEdit` moves the old card itself: same view, boxes and text come along.
- `takeOverEdit` builds a new view after a second `prepareModel`: still the same task for these two elements, so the hand-over works. If #367 ever awaits a real disk read there, Live Preview loses the draft (fresh, never wrong).
- `drawnPosition`, `isDrawnFrom`, `renderChildGone`, `lastKnownBody`, `docId`, `countByBody` are what the helper reads; #367 keeps all of them. Two shift slightly: `findOwnFence` (used by `readSection`) skips bare fences, and `lastKnownBody` can be the body of a taken-over edit not yet on disk.
- It has its own idea of "same block" (`placeIn`, by outline and index) and of "same pane" (`scopeOf`). They could be one later; not now.
- Text conflicts will come only in the lifecycle files: both add a scenario and a count.

## 9. Limits of this round
- `setTimeout(0)` in the main window ends the hand-over. If Obsidian throttles the main window's timers while a popout is used, the Live Preview window grows to the throttle interval. Not measured.
- One run on a loaded machine failed at start-up ("timed out waiting for layoutReady") and was repeated.

Drive-by fixes: none.
Follow-ups: none beyond #256 (focus) above.

## 10. Evidence
Folder `/tmp/claude-1000/s/281410877227/scratchpad/gh370-r1-probe7k/`
- `gh370-gen.mjs` (makes a runnable copy of the lifecycle harness with a probe's scenarios), `run.sh <tag> <bundle> <probe> <ids>`, `gh370-order.mjs` (prints the traces)
- probes: `gh370-probe.mjs` (table 1), `gh370-nav.mjs` (navigation, sidebar, hover, embeds), `gh370-attack.mjs`, `gh370-focus.mjs`
- logs, base: `base1.log`, `nav1.log`, `att-base.log`, `att-base2.log`, `foc-base.log`; traces in `t1.json`, `nav1.json`
- logs, final: `final-base.log`, `final-nav.log`, `final-att.log`, `final-merged-att.log`; `merged3-base.log` and `foc-proto.log` (commit `72c0d619`)
- bundles: `bundle-base/`, `bundle-proto/`, `bundle-merged/`
