# gh367 r5: re-review of `e55d1239..c2be4421` (base develop `53d5ae53`)

- **Verdict: FIX.** H1, M1, M2 and L1 are closed for the right reason. The new place rule adds two faults, and one older fault of the branch showed up.
- **F1 (HIGH, new in r4):** Obsidian freezes. It needs a line that starts with inline code in three backticks (```` ```2d10``` ````) above the cards, a slow save and quick clicks. 9 freezes; none on develop or `e55d1239`.
- **F2 (HIGH by the brief's rule):** two identical blocks swapped from outside during a slow save: the moved block's clicks are also saved into the other one. 8 of 8 in real Obsidian.
- **F3 (MEDIUM, also in `e55d1239`):** after some outside edits a card stays dead: it shows 10, the note holds 5, every later click is refused.
- **F4 (MEDIUM, needs a ruling):** after an outside edit that adds or removes lines, the head is not "as develop": it lost clicks develop keeps in 15 of 132 pairs, and kept more in 28.
- **Tried fix for F1, F2 and F3:** about 8 changed lines, `$S/r5-fix.diff`. Full jest 16513 passed, none of the freezes, swaps or dead cards left.
- **What holds:** H1 0 of 90 bad (`e55d1239` 25). Every save slow, 400 to 1000 ms: 0 of 152 bad (develop 121). Normal speed: 176 trials, 1 bad (#376), 1 not judged.
- jest on the head: 16511 passed, 4 skipped. `main.js` is byte-identical to r4's.

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r5-rereview`. Obsidian 1.15.1, real mouse input. "Held" = the save's promise is kept back after the real write.

## 1. Findings

### F1 (HIGH): two blocks without a number count as the same block, and Obsidian freezes

`src/framework/host/ReadingModeBlockHost.ts:763` (`placeOf`), `:771` (`isSamePlace`), `:524` (`placeIn`).

- `listFences` reads a line such as ```` ```2d10``` is a power roll ```` as an opening fence. It then swallows the lines up to the next closing fence.
- A block inside that range is not in the list, so `findIndex` gives -1. With two such blocks, `-1 === -1` makes each "the place" of the other's edit.
- `adoptEdit` moves the card from one to the other, `redraw` fills the element it left, which moves the card back, and so on for ever.

**One such line is enough** when callouts follow it: it swallows every callout up to the next plain code block.

**Ran** (`$S/plans/hang.json`, `hang2.json`, `shape.json`):

| Note | Head | `e55d1239` | Develop |
|---|---|---|---|
| Such a line above each of three plain counters, save held 150 ms | freezes, Reading view and Live Preview | no freeze | no freeze |
| One such line, one callout with two counters, a plain block below | freezes in 1 of 8 slow-save trials | no freeze | no freeze |
| The same notes at normal speed | no freeze in 6 | no freeze | no freeze |

- The renderer stays at 99% CPU and answers nothing for 30 s and more. Only ending the process helps.
- jsdom fuzz with such notes: endless redraw in 24 of 300 and 17 of 404 seeds on the head, 0 on the others.
- Rare: it needs the odd line and a slow save. But the user loses the whole app, not a click.

**Fix (tried), two parts:**
1. `placeOf` returns null when the index is below 0. This stops the freeze. In such notes the card then behaves as on develop.
2. `src/framework/sidebar/anchor.ts:321` (`iterateFences`): a backtick line with another backtick after the marker opens nothing. That is CommonMark's rule, and `fenceLanguage` already states it. With it, all 24 trials keep every click. Develop loses clicks in such notes too, so this part could be its own ticket.

### F2 (HIGH by the brief's rule): a taken-over edit is carried into the other block

`ReadingModeBlockHost.ts:824-829` (`continueFrom`).

**Ran** (`$S/plans/perm.json`): three identical counters. B (second) is clicked, its save of 6 is held 500 ms, B is clicked three times more. Another program swaps the first two blocks during the save. Then one click on the first card and one on the second.

| | Note | What it means |
|---|---|---|
| Head, 8 of 8 (both modes) | [9, **10**, 5] | A holds B's 4 clicks and its own one; B's are saved as well |
| `e55d1239`, 8 of 8 | [10, 5, 5] | nothing in A |
| Develop, 8 of 8 | [9, 7, 5] | one stray click in A |

- **Cause:** r4's L1 fix treats "landed in another block" as "lost". A lost edit is carried by the next click, so it is written a second time, into the wrong block.
- **Same fault when the save is refused** because of an outside edit, instead of landing elsewhere. This one is in `e55d1239` too. Test: `$S/r5-findings.test.ts`, green on develop, red on `e55d1239` and the head.
- It needs a swap that keeps the line spacing. In the fuzz with only such edits, writes into a never-clicked block are level: develop 206, head 202 of 2777. So the rule is not worse overall, but this case is.

**Fix (tried):** keep `result = null` when the edit landed elsewhere, but set `knownBody` back only when the disk failed, not when the write was refused (`from.lastWriteReported`) or landed elsewhere. The next click is then refused with the Notice and the card is drawn from the note.

### F3 (MEDIUM, also in `e55d1239`): a dead card after an outside edit

`ReadingModeBlockHost.ts:836` (`twinBehindLostEdit`).

**Ran** (`perm.json`, op `shiftin`): the clicked block is removed and an identical one added above, same spacing, during a slow save. In the usual two-counter case the head shows 10 while the note holds 5. A click 3 s later is refused, and the card stays wrong.

| | Trials with a dead card, this plan | Mixed outside edits (`late`, 224 pairs) |
|---|---|---|
| Head | 14 of 48 | 12 |
| `e55d1239` | 18 of 48 | not run |
| Develop | 2 of 48 | 29 |

- Overall the head is better than develop here. This one shape is worse, and it repeats every time.
- The Notice shows at most once in 5 s per note, so quick clicks after the first are lost without a word.
- **Cause:** the block holds a body the card once had, so it counts as "own", but not the body the card knows. Every write is refused and nothing draws the card again.

**Fix (tried):** also redraw when the block does not show the known body. Dead cards in this plan: 0 of 42. Fuzz, cards that differ from the note at the end: 63 to 23 of 1393 (develop 194).

### F4 (MEDIUM, for the owner): after lines are added or removed outside, the head is not as develop

`ReadingModeBlockHost.ts:1171-1177` (`takePin`) and `:1634-1635` (`writeBlock`).

**Ran** (`$S/plans/moved.json`, `fewer.json`): 132 pairs. Same 83, head more 28, moved 6, head fewer 15. I repeated the 15 three times each: the same result every time.

Plainest case, 3 of 3: two **different** counters in one callout, a text line added above during an 800 ms save.

| Right answer | Develop | `e55d1239` | Head |
|---|---|---|---|
| [8, 10] | [8, 10] | [8, 10] | **[8, 9]**, with the Notice |

- **Cause, from the timeline:** a click behind a running save waits for that save before it enters the write queue. Obsidian's read slips in between, so the card is redrawn without the click, and the changed outline blocks the hand-over.
- The owner accepted "develop's behaviour" and three pairs with fewer clicks. This is a little less than that, and `closing-comment.md` says "as before this fix".
- **Options:** accept it and correct the sentence (below), or let the write enter the queue at once and pick its pin inside the callback. I did not try the second.

### Low

- **L-a. Wrong claim in a comment and the docs.** `:521-522` and `.repo-docs/architecture.md:620` say an unchanged outline means no block was moved. A swap of two blocks with equal spacing keeps the outline (F2).
- **L-b. Docs contradict themselves.** `architecture.md:620`: after an outside edit "the claim and the pin are those of a card without #367". While the card's save runs, `isTwin` refuses the claim. I found no harm from that: 78 trials with an added line kept card and focus on all three builds.
- **L-c.** jsdom only, seed 200583: a click in a shared callout behind a landed save, then an identical block added above. The section gives no pin, so the search by body picks the new twin. Develop's code takes the same path; I did not reproduce it there.

## 2. The brief's questions

**1. Do the fixes close their findings?** Yes.

| Check in real Obsidian | Develop, bad | `e55d1239` | Head |
|---|---|---|---|
| H1: 11 layouts, either twin first, 2 to 4 blocks, saves of 400 to 1000 ms | 1/90 | 25/90 | 0/90 |
| M1: 19 layouts, every save 400 to 1000 ms | 121/152 | not run | 0/152 |
| M1 in embeds, 150 to 800 ms | 65/96 | not run | 0/96 |
| Frontmatter, longer fence around an example, CRLF, unclosed fence, list, four blocks | 79/112 | not run | 0/112 |
| The note embedded twice, or a note embedding its own section (32 trials) | clicks lost in some | not run | no freeze, no wrong block |

M2 and L1 I checked through their tests and the fuzz, not with new trials of the original case.

**2. Did the fixes break anything?** Besides F1, F2 and F4, no. The same view was adopted and kept its focus in all 78 trials with an outside line.

**3. Fuzz with new seeds** (200001 to 203000 and 300001 to 303000, one pane counted). Trials with:

| | Develop | `e55d1239` | Head |
|---|---|---|---|
| No outside edit: clicks lost | 566 | 18 | 14 |
| Outside edits: write into a never-clicked block | 26 | 17 | 22 |
| Outside edits: card differs at the end | 383 | 148 | 120 |
| Outside edits: later click into a wrong block | 13 | 13 | 10 |
| Edits that keep the outline: write into a never-clicked block | 206 | 199 | 202 |
| Edits that keep the outline: card differs at the end | 425 | 85 | 61 |
| Failed saves: write into a never-clicked block | 3 | 0 | 0 |

- Of the head's later wrong clicks without an outside edit, all 7 are in embeds with callouts. The one I traced follows #378's old rule.
- Real Obsidian, 303 pairs that keep the outline: same 183, head more 91, fewer 9, moved 20. I traced about ten of the differing pairs by hand; the head was right in most, and wrong in the swaps of F2 and in F3's shape.

**4. Removed lines, the three I judged riskiest:**
- The callout lookup by place in `findOwnFence`: no loss in 32 aimed trials and the embed runs.
- `noteEdited`'s fallback to the landed place: no loss in the slow runs.
- The strict landed pin in embeds: no loss in the embed runs.

**5. New tests:** 20 new test titles. Each is red in at least one of r4's 75 one-line breaks, which I repeated. 7 tests are red on `e55d1239`. `G-S367` on `e55d1239`: red in `twin` and `again` only. On the head: green.

**6. Texts:**
- CHANGELOG bullet: true, with F4 as an exception.
- Docs paragraph: L-a and L-b.
- Closing comment: the numbers match r4's logs. The second veto point is not quite true. Proposed: "If lines or blocks are added, removed or moved from outside during a slow save, clicks can still be lost, in some cases one that was kept before."

**The added points:**
- **`takenFrom`:** with 600 ms saves and 30 s of clicks without a pause it reached 40 cards. It follows the saves still waiting, and was empty once they had drained (15 s run: about 10 s after the last click). It does not grow at normal speed. Every click was kept in the 15 s runs, where develop lost 72 of 147 on two counters.
- **`leaving` at unload:** by reading only. The registry goes with the plugin and each entry leaves when its write settles.
- **`replacedBodies` in `continueFrom`:** the host is always new there, so there is nothing to reset. Its failure path is F2.

**Normal speed** (r3's plan `unf`, other work running on the machine): head 2 of 176, develop 8. One is #376. In the other the note file was read while a save was still being written; the cards were right, so I count it as not judged.

**Cost,** ms from the save to the last card, median of 4, an unsaved edit pending:

| Layout | Develop | `e55d1239` | Head |
|---|---|---|---|
| Reading view, 50 identical in one callout | 156 | 2935 | 386 |
| Reading view, 20 identical in one callout | 151 | 310 | 171 |
| Reading view, 50 identical, no callout | 15 | 50 | 75 |
| Live Preview, 50 identical in one callout | 86 | 260 | 259 |
| Reading view, long note | 82 | 102 | 123 |

## 3. The tried fix

`$S/r5-fix.diff` against `c2be4421`; tree `$S/fix6tree`.

- tsc and eslint clean; full jest 16513 passed, 4 skipped (two of them my own test files).
- F1: 24 of 24 trials right, no freeze; fuzz with such notes 0 of 900 endless, 3 clicks lost.
- F2: no copy into the other block; the F2 test is green.
- F3: no dead card.
- Without the parser line (`fix5`): H1 0 of 30 and slow saves 0 of 14 bad; fuzz level with the head or better, except one row by one trial (17 against 16).

**For the implementer:** `$S/r5-findings.test.ts` (F2) and `$S/r5-fuzz-stray.test.ts` with `R5_STRAY=1 R3_KIND=clean R3_FROM=400003 R3_TO=400003` (F1: `redraws` over 400 is the endless loop). The freeze needs a plain test with a redraw limit, or jest itself hangs.

## 4. Not verified

- M2 and L1 again in real Obsidian; r4's 160 outside-edit pairs again.
- F4's second option.
- Failed saves, closing the note, plugin off, two panes and forms: only through jest and the fuzz (no forms in the fuzz).
- Full lifecycle, e2e, shots, freeze, parity, as the brief says. Popouts, touch, mobile, other Obsidian versions.
- Lists with cards inside: my list note has the cards outside the list.
- develop has moved to `beae1017`. I reviewed the sha, not the rebased branch.

Drive-by fixes: none.

Follow-ups: if part 2 of F1's fix is left out, a ticket for it: `iterateFences` takes a line of inline code with three backticks for an opening fence. On develop this can put clicks into the wrong counter in such notes.

## Artifacts

- Plans, logs, scripts: `$S/plans/`, `$S/logs/*.jsonl`, `$S/scripts/`. Tables: `r5_tab.py`, `r5_pair.py`, `r5_late.py`, `r5_fz.py`, `r5_stray.py`, `r5_cost.py`; timelines: `r5_tl.py`, `r5_tr.py`.
- Fuzz data `$S/fuzz/`; line breaks `$S/mut.log`; jest `$S/logs/jest-full.log`, with the fix `$S/logs/fix6-jest.log`; `G-S367` `$S/logs/gs367-{head,e55}.log`.
- My checkout is removed and was clean. The branch worktree was only read. No commits, nothing pushed.
