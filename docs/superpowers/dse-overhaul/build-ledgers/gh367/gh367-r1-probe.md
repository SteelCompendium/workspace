# gh367 r1: a neighbour's slow save loses quick clicks

- **Root cause confirmed, and wider than the issue says.** The redraw builds the card from a note without its unsaved edit. Later clicks count from the old number.
- **Base `5c15674e` loses clicks in 214 of 576 trials** with a save held 60 to 900 ms, and in 0 of 120 with no held save (565 of 4944 clicks in all).
- **The prototype loses 0 of 696, and 0 of 640** in a harder plan on identical blocks. Branch `gh367-r1-proto`, head `e634c550`, +396/-13 in 6 source files.
- **Reach: identical blocks, any two persisting cards in one callout, and one card alone in Live Preview.** Different cards outside a callout are safe.
- **Design: the edit follows its block.** A live card is moved to its block's new element. A card Obsidian already threw away hands its unsaved body to the next one.
- **No click landed in a wrong block and no outside edit was undone by the design**, with two limits that develop shares (section 3, Outside edits). Base put clicks in a wrong block in 3 trials.
- **A lifecycle check without timing exists:** base red 50/50, prototype green 50/50.
- **One shipped scenario needs a small change:** G-S64 (n) and (o) assume the write is still waiting after the redraw.
- jest: 16347 passed, 2 skipped (the no-shots-cache baseline). One old assertion changed. No decision by Scott is needed.

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh367-r1-probe`. All runs: Obsidian 1.15.1, real mouse input unless stated. Bundle `p13` is the branch head; `p12` is the commit before it, which differs only for a card whose write was refused.

## 1. Root cause: event order

Clicks on A (writes 6), then on B (5 to 8). A's write is held 150 ms. Times are from the start of A's write.

**Two identical cards, Reading view embed (base, 1 click lost)**

| ms | Event |
|---|---|
| 34 to 114 | 3 clicks on B's card v2: it shows 8, waiting out its 400 ms |
| 151 | A's write lands. Obsidian gives A's old element to B and drops B's |
| 164 | New card v3 for B, built from the note: **5** |
| 179 | v2 released; its flush queues 8 |
| 182 | Click on v3: 5 becomes **6** |
| 183 | 8 is on disk |
| 213 | Redraw: v4 from 8. v3's 6 is refused ("changed on disk first") |

**Three identical cards (base, 3 clicks lost), both modes.** Worse: B's card is not thrown away. Obsidian moves its element to block C.
- The card keeps its 8 and shows it at C. Position B shows a fresh 5.
- The window is the whole 400 ms debounce, not about 30 ms.
- The fresh card writes 7. The real 8 is then refused.
- A click on C during that time counts in B's card.

**Live Preview** has the same order with one difference: the old card is released inside the editor's state update, before the new one is drawn. Nothing is left to move.

The owner's reading was right about the two-card case. It missed the three-card case and the single card.

## 2. Reach on `5c15674e`

Trials with a lost click / trials, by how long the first save was held (ms). Six click patterns: before, during, across the redraw, after, alternating between cards, and with the second save slow too.

| Layout | 0 | 60 | 150 | 500 | 900 | Clicks lost | Prototype |
|---|---|---|---|---|---|---|---|
| Reading, one card | 0/5 | 0/6 | 0/6 | 0/6 | 0/6 | 0/206 | 0/29 |
| Reading, 2 identical | 0/5 | 3/6 | 3/6 | 3/6 | 2/6 | 42/206 | 0/29 |
| Reading, 3 identical | 0/5 | 3/6 | 4/6 | 4/6 | 3/6 | 27/206 | 0/29 |
| Reading, 3 identical, no text between | 0/5 | 4/6 | 3/6 | 3/6 | 3/6 | 26/206 | 0/29 |
| Reading, 2 different | 0/5 | 0/6 | 0/6 | 0/6 | 0/6 | 0/206 | 0/29 |
| Reading, identical in 2 callouts | 0/5 | 2/6 | 3/6 | 2/6 | 3/6 | 28/206 | 0/29 |
| Reading, identical in 1 callout | 0/5 | 4/6 | 3/6 | 3/6 | 2/6 | 34/206 | 0/29 |
| Reading, **different** in 1 callout | 0/5 | 2/6 | 3/6 | 4/6 | 2/6 | 23/206 | 0/29 |
| Reading, counter + initiative in 1 callout | 0/5 | 4/6 | 3/6 | 3/6 | 2/6 | 32/206 | 0/29 |
| Reading, embed, identical | 0/5 | 2/6 | 3/6 | 3/6 | 2/6 | 31/206 | 0/29 |
| Reading, embed, different | 0/5 | 0/6 | 0/6 | 0/6 | 0/6 | 0/206 | 0/29 |
| Reading, embed of one heading, identical | 0/5 | 4/6 | 4/6 | 3/6 | 3/6 | 33/206 | 0/29 |
| Live Preview, **one card** | 0/5 | 2/6 | 2/6 | 1/6 | 1/6 | 26/206 | 0/29 |
| Live Preview, 2 identical | 0/5 | 3/6 | 2/6 | 2/6 | 1/6 | 29/206 | 0/29 |
| Live Preview, 3 identical | 0/5 | 4/6 | 3/6 | 3/6 | 3/6 | 22/206 | 0/29 |
| Live Preview, 3 identical, no text between | 0/5 | 3/6 | 3/6 | 4/6 | 3/6 | 24/206 | 0/29 |
| Live Preview, 2 different | 0/5 | 0/6 | 0/6 | 0/6 | 0/6 | 0/206 | 0/29 |
| Live Preview, identical in 2 callouts | 0/5 | 3/6 | 4/6 | 3/6 | 2/6 | 30/206 | 0/29 |
| Live Preview, identical in 1 callout | 0/5 | 3/6 | 2/6 | 3/6 | 1/6 | 27/206 | 0/29 |
| Live Preview, different in 1 callout | 0/5 | 3/6 | 3/6 | 3/6 | 1/6 | 31/206 | 0/29 |
| Live Preview, counter + initiative in 1 callout | 0/5 | 4/6 | 3/6 | 2/6 | 1/6 | 32/206 | 0/29 |
| Live Preview, embed, identical | 0/5 | 4/6 | 2/6 | 4/6 | 3/6 | 35/206 | 0/29 |
| Live Preview, embed, different | 0/5 | 0/6 | 0/6 | 0/6 | 0/6 | 0/206 | 0/29 |
| Live Preview, embed of one heading, identical | 0/5 | 3/6 | 4/6 | 3/6 | 3/6 | 33/206 | 0/29 |

- **By pattern (base):** before 0/120, after 0/120, during 35/120, alternating 36/120, across the redraw 67/120, second save slow too 76/96.
- **Harder plan on the prototype:** 8 layouts with identical blocks, alternating and slow-second-save patterns only: 0/640 trials, 0 of 6880 clicks lost.
- These trials choose their timing. The rates are not rates of loss in play.

**Other elements** (negotiation and montage, beside a counter in a callout and as two identical blocks, both modes; an edit during the save and another after the redraw): base lost one of the two edits 24/24, prototype 0/24. No per-element code.

## 3. Design

**One rule says which block an edit belongs to** (`isEditedBlock`, `ReadingModeBlockHost.ts:745` on the branch). Take the note as it was when the edits began, apply only this card's own writes, and map the block's line onto the new section with the rule that already places writes (`mapLine`; `placedUniquely` among twins). The section must hold a body this block had before one of its own unsaved writes. Anything else means no hand-over, so develop's behaviour.

1. **Live card, element dropped or moved to a twin** (`adoptEdit`, `viewRegistry.ts:299`): move the card to its block's element with the existing SC-340 adoption, redraw the element it left, and start its write at once.
2. **Card already gone** (`takeOverEdit`, `:323`; Live Preview): the new card is built from the unsaved body.
3. **A card without edits sitting on that block** (`hasStrayEdit`, used by `reconcile`): replaced, so step 1 or 2 runs.
4. **A later edit is placed where the previous write landed**, not from the section that is behind it (`takePin`, `:1144`).
5. **`claim` does not give a view an identical twin's section** (`isTwin`, `:756`).

**Who writes a handed-over edit:** the old card, exactly once, as on develop. The new card only shows it, and its own later edits wait for that write. If that write is refused or fails, the new card is redrawn from the note. If it already has an edit of its own, it writes over the body the note still holds and carries the earlier clicks with it; a body changed outside is still refused.

**Rejected**

| Option | Why it loses |
|---|---|
| Hand-over only | Closes the live card. Keyboard focus was lost with 3 identical cards: 8 where base reached 11 |
| Adoption only | Live Preview has already unloaded the card when the new one is drawn |
| Join or follow the running write | Leaves the clicks between the redraw and that write's own redraw |
| Move the card but keep its 400 ms wait | An outside edit in that time costs clicks base kept (measured, bundle `p5`) |
| Key by body text | The blocks are identical |

**Answers to the brief**

| Question | Result |
|---|---|
| Twins swap elements | Prototype: no click in a wrong block in 1336 forced trials. Base: 3 of 696 |
| Outside edits: value, limit, delete, twin added, text added, swap, undo | 455 pairs against base, plus 272 aimed at the write itself. See below |
| Two panes (4 mode pairs x 3 layouts) | Base lost clicks 12/12, prototype 0/12; both panes show the note |
| Note closed, Source mode, mode switched, plugin off (24 each) | Same as base: every click saved, right number on return |
| The other write fails | Same as base |
| The edit's own write fails on disk, then more clicks | Base loses the failed clicks; prototype saves all of them |
| Edit form opened in the window (SC-519) | Base opens with the old number and Save is refused. Prototype opens with the new one and saves |
| Keyboard, 6 presses across the redraw | Reading view: 2 layouts improved, none worse. Live Preview: focus lost, as on base |
| `ownWriteAwaitingRedraw` (#249) | False while a taken-over edit is on its way, true once it lands. jest only |
| Chrome hold (#334) | G-S83 green, unchanged |

**Outside edits**
- **More clicks kept than base in 119 pairs, fewer in 8.** The 8 are clicks made on a card before it showed the outside change, refused with the usual Notice.
- "Delete" and "swap" can end with different numbers in the two builds (26 pairs). Limit 1 aside, none of them put an edit in another block.
- **Cards that disagree with the note afterwards:** 25 against 62 on base.
- **I found and fixed a wrong-block write late.** With 3 identical counters, B deleted outside just before its write, and one more click, B's edit was written into C (6 of 63 trials on `p11`). Fixed: 0 of 64 on `p12`, 0 of 272 aimed trials on `p13`. This is rule 9; test it first.
- **Limit 1, both builds:** text typed in Live Preview at the same moment. Obsidian merges the typed text with the save by itself and can move values between identical blocks (3 identical cards, block deleted or its value retyped: 6 of 6 on both).
- **Limit 2:** another program writing the file in the few ms between Obsidian's read and write is lost (3 of 136 aimed deletions). That window belongs to `Vault.process` and is the same for any save; the prototype's save just comes earlier than base's here.

**#368 and the new `pressCarry.ts` (`22a84995`): no conflict in behaviour.** I merged the branch onto it in scratch. The only text conflict is one comment line in `viewRegistry.ts`.

| Press held across the redraw | New develop | Merged |
|---|---|---|
| Mouse | 14/44 wrong | 0/44 |
| Space | 10/44 wrong | 5/44 |

The 5 (base too) are Live Preview, with Space pressed after the redraw had already dropped focus. No press counted twice.

## 4. Rules to test

1. An edit in its debounce on B survives A's redraw: 2 cards, 3 cards, one callout, embed; both modes.
2. An edit whose write is running, or landed but not yet redrawn, survives the same way.
3. After the redraw B shows the unsaved number at once, never the old one.
4. With 3 identical cards, B's card returns to B, and C shows its own number.
5. A and B both changed to the same number in one callout: a click on B during B's save never reaches A.
6. A handed-over edit is written once, by the old card.
7. That write refused because of an outside edit: Notice, outside text kept, card shows the note.
8. That write rejected by the disk: the next click saves both edits.
9. **B deleted outside before its write, its card now on twin C, one more click: nothing of B reaches C.** The later edit must not take its place from C's section.
10. No hand-over when: the value was changed outside, the two twins cannot be told apart, or the new card is in another pane while the edited card is still live on its block.
11. A card whose write was refused and that is moved to a twin afterwards shows the twin's own number.
12. A twin inserted above in the same redraw: the writer's card is still claimed, and the inserted one shows its own number. (An earlier version of rule 5 broke this.)
13. A fence end line is not read as an opening. A thrown-away Live Preview widget reports old line numbers, and the write was then refused.
14. In embeds and previews, the pin of the card's own landed write stays as SC-584/594/607 define it. Applying rule 4 there broke 491 jest cases.
15. A form opened on a handed-over card starts from the new body and saves.
16. `enabled: false` turns all of it off.
17. A failed write leaves the known body unchanged.

## 5. Lifecycle check `G-S367`: gates, no timers

Working code: `$S/scripts/r1_gate.mjs`. Base 50/50 red, `p13` 50/50 green, on 5 layouts x 2 modes x 5.

1. Wrap `app.vault.adapter.fsPromises.writeFile` for the note: do the real write, then hold its promise in a queue.
2. Click + on A. Wait until one write is held.
3. Click + on B 3 times. Remember A's element, release the held write.
4. Wait until A's card is in a different element, then two animation frames.
5. Assert B shows 8 (base shows 5).
6. Click + on B twice while the next write is still held. Open the gate, wait until idle.
7. Assert note and cards are 6 and 10 (and 5 for a third). Base gives 8, or 7 with three cards.

**G-S64 (n), (o):** `fireHeld` calls a held debounce timer, but the moved card has already written. Let it accept an empty queue; with that change the scenario is green and both results are right.

## 6. Other checks

- Unforced quick clicking (`p10`), 110 trials x 15 clicks: base 3 bad, prototype 1 bad. The 1 is an older bug, base alike (Follow-up 1).
- One press of 11824 never reached a card in the final forced runs (base: 2 of 4944). It fell on a redraw.
- 13 shipped scenarios on `p13`: all green (G-S1, S6g, S9a, S9b, S57, S61, S62, S63, S64, S83, S92, S340, S342), G-S64 with the change above.
- tsc 0, eslint on `src/framework` 0.

## 7. Not verified

- Full or part lifecycle, e2e, shots, freeze, parity; full `lint` and `lint:review`. No CSS was touched.
- The reach table and the harder plan ran on `p12`; unforced clicking on `p10`; the press trials on a merge of `p7`. Everything else ran on `p13`.
- Stamina bar, undo toasts, and the negotiation menu (#249) in the running app.
- Hover previews, popouts, touch, mobile, other Obsidian versions.
- Cost in a note with many cards.
- Elements behind the experimental switch. Sidebar cards are out of scope.
- That a held write behaves like a really slow disk.

## 8. Follow-ups

1. **Older bug at normal speed:** in an embed of one heading, two identical counters clicked to the same number swap cards, and the first one's later clicks are all refused (9 of 15 lost, base and prototype).
2. Live Preview: another card's save drops keyboard focus from a card with an unsaved edit.
3. Live Preview: the pencil pressed while the card's own save is running can open nothing (SC-519; base alike). With 3 identical cards the prototype did this where base opened a form with the old number.
4. SC-524 is fixed on the branch for card writes (rule 17); check whether that ticket can close.

Drive-by fixes: none outside the prototype branch.

## Artifacts

- Branch `gh367-r1-proto`: 12 commits, `6812dc83` to `e634c550`. The worktree is back on `gh367` at `5c15674e`, clean, nothing pushed.
- `$S/logs/*.jsonl`, one line per trial. Final: `reachb`, `reach12`, `hard12`, `out3` (base outside edits), `neg` (base, other negatives; ignore its outside edits in callouts), `neg13`, `del12`, `del13`, `del14`, `form11` (base), `form13`, `press`, `unf9` (base), `unf10`, `gate` (base), `gate13`. Also `gs-p13.log`, `jest-p13.log`.
- `$S/scripts/`: `r1_scn.mjs` (reach), `r1_neg2.mjs` and `r1_neg3.mjs` (negatives, forms), `r1_press.mjs`, `r1_gate.mjs`, plans `r1_plan_*.py`, tables `r1_tab.py`, `r1_pair.py`. Bundles: `$S/bundle-*`. Merge onto `22a84995`: `$S/merged` (made from `2e5854a8`, not the head).
