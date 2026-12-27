# gh378 r1: probe with prototype (base `fae3f94f`)

- **Cause confirmed** in real Obsidian 1.15.1. The moved card is drawn on A's line 5, its record says B's line 15, and the pin takes 15.
- **Reach on base:** 70 of 1568 slow, waited-for clicks went into a wrong counter with no Notice. It happens for callouts and quotes in whole-note embeds, heading embeds, embeds in embeds and hover previews, in both modes, and for a negotiation. Controls outside an embed: 136 of 136 right.
- **The edit form too:** pencil and Save on the moved card wrote the wrong block in 15 of 36 form trials on base.
- **Fix, shape (a), at the pin** (`gh378-r1-proto`, `ba50721f`): one file, +21/-8. Wrong writes 0 of 1568. Whole-note layouts: every click right.
- **With (a) alone**, callouts and quotes in a heading embed or heading hover are now refused with the Notice, as plain blocks there already are (80 of 568 clicks).
- **#376 with (a): unchanged.** Nine more lines (`gh378-r1-ab2`, `c16fceae`) fix it and those refusals: 1568 of 1568 right, and 0 of 12 bad trials against 6 of 12.
- **Owner's call:** (a) alone meets D1 and D2; (a) plus the nine lines also saves every click in heading embeds. I recommend both.
- **Safety:** no trial ends in a wrong block, or with an outside edit undone, where base does not. `test/dom/framework` 6549 passed; 23 of 23 embed, preview and pin lifecycle scenarios passed on (a).
- **Left over, on base too:** a click refused on a card can be saved later into the twin that takes its place (section 5). The nine lines avoided it in the trials run.
- `origin/develop` moved to `ebc24649` (#200) during the round. Not rebased; #200 does not touch `src/framework`, the only place the prototype changes.

`$S` = `/tmp/claude-1000/s/281410877227/scratchpad/gh378-r1-probe7k`, `$E` = `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence`. Line numbers are of `ba50721f` unless marked base.

| Name here | Branch, sha | What |
|---|---|---|
| base | `fae3f94f` | develop at the start |
| (a) | `gh378-r1-proto`, `ba50721f` | the record counts only on the block it was written on |
| (a)+(b) | `gh378-r1-ab2`, `c16fceae` | (a), and a moved card is drawn again |
| (b) alone | `gh378-r1-b2`, `dab614db` | for comparison, rejected |

`gh378-r1-ab` (`4020d870`) is an earlier form of (b) that missed cards which had never written. Ignore it.

## 1. Event order (measured, `rv-whole-c2`, base)

A is the upper counter (fence line 5), B the lower (line 15), both at 5.

| ms | Event |
|---|---|
| 0 | `+` on B. Card v1, drawn on line 15, no record, pin 15 |
| 407 | Saved [5,6]. v1's record = {line 15, body 6}. v1 is adopted into the redrawn section |
| 766 | `+` on A. Card v2, pin 5 |
| 1168 | Saved [6,6] |
| 1181 | Obsidian matches sections by their HTML: A's new section takes B's old element, with v1 in it. No processor call for v1. B gets a new element and card v3; v2 is released |
| 1514 | `+` on A, which is v1 now. **Drawn on [5, body 6], record [15, body 6], pin 15** |
| 1917 | Saved [6,7]: B has the click |
| 1929 | v1 is released as `reused-by-twin`, so the next clicks are right again |

- `takePinFromSection` (base line 1230) takes `pinFromLastWrite()` whenever the section's first line is not a plain fence.
- The r3 trace (`embedsame.jsonl`) shows the same order: v1 adopted, v3 owned, click on v1, [6,7], `reused-by-twin`.
- In a heading hover the record holds the note's line (19) while the section counts from the part's first line (14 for B, 4 for A). The two cannot be compared as numbers.
- `drawn` goes stale the same way (it still says 15). `edited` does not: `noteEdited` sets it again at the first click of each round, before the pin is taken.

## 2. Reach

Real mouse, saves at normal speed, each click judged alone against the file, about 0.75 s apart. Cells are clicks **right / wrong counter / refused**, Reading view and Live Preview together; the two modes gave the same result.

| Where | Blocks | Base | (a) | (a)+(b) |
|---|---|---|---|---|
| Whole-note embed | 2 or 3 callouts, one counter each | 90 / **10** / 2 | 102 / 0 / 0 | 102 / 0 / 0 |
| | 2 quotes | 50 / **4** / 2 | 56 / 0 / 0 | 56 / 0 / 0 |
| | 2 callouts, two counters each | 22 / **2** / 0 | 24 / 0 / 0 | 24 / 0 / 0 |
| | 2 callouts, a negotiation each | 14 / **2** / 0 | 16 / 0 / 0 | 16 / 0 / 0 |
| | one callout, two counters | 56 / 0 / 0 | same | same |
| | plain, 2 or 3 | 102 / 0 / 0 | same | same |
| Embed inside an embed | 2 callouts | 50 / **4** / 2 | 56 / 0 / 0 | 56 / 0 / 0 |
| | plain | 56 / 0 / 0 | same | same |
| Hover of a whole note | 2 or 3 callouts | 90 / **10** / 2 | 102 / 0 / 0 | 102 / 0 / 0 |
| | 2 quotes | 50 / **4** / 2 | 56 / 0 / 0 | 56 / 0 / 0 |
| | 2 callouts x 2 | 22 / **2** / 0 | 24 / 0 / 0 | 24 / 0 / 0 |
| | plain | 102 / 0 / 0 | same | same |
| Embed of a heading | 2 or 3 callouts | 88 / **10** / 4 | 88 / 0 / 14 | 102 / 0 / 0 |
| | 2 quotes | 50 / **4** / 2 | 50 / 0 / 6 | 56 / 0 / 0 |
| | 2 callouts x 2 | 18 / **2** / 4 | 18 / 0 / 6 | 24 / 0 / 0 |
| | plain (#376) | 88 / 0 / 14 | 88 / 0 / 14 | 102 / 0 / 0 |
| Hover of a heading | all four rows | same as the embed of a heading | same | same |
| Block id, embed and hover | one callout, two counters | 112 / 0 / 0 | same | same |
| Outside an embed (control) | callouts, 2 x 2, plain | 136 / 0 / 0 | same | same |
| **All** | | **1440 / 70 / 58** | **1488 / 0 / 80** | **1568 / 0 / 0** |

**Click orders, two callouts, whole-note embed, base:**

| Order (0 = upper) | Result |
|---|---|
| 1,0,0,1 (the issue's) | third click wrong |
| 1,0,1,0 | last click refused |
| 1,1,0,0,0,1 | fifth click wrong |
| 0,1,1,0 / 0,1,0,1 / 0,0,1,1,1,0 | all right |

It needs the **lower** counter to reach the number first. Obsidian gives the first matching section the first unused old element, so the upper section takes the lower one's element, and not the other way round.

**Other reach checks:**
- **Same note embedded twice in one host note:** 2 wrong clicks on base, 0 on (a). Only within one copy.
- **Keyboard** (Enter on a focused `+`): 5 wrong writes on base, 0 on (a).
- **List items:** every click is refused on base (list blocks cannot be saved), so a wrong write is not possible. Whole-note embed, Reading view, one trial each of two shapes.
- **Block id with two callouts:** not possible, one id names one block.
- **Montage:** the same wrong click on base, one trial. My script missed other montage clicks, so the negotiation carries the "other element" row.

## 3. The fix

### (a) at the pin: chosen

All in `src/framework/host/ReadingModeBlockHost.ts`:

| Line | Change |
|---|---|
| 585, 1769 | `lastWrite` also keeps `place`: the block's number and the note's outline (#367's `Place`) in the section the edit was made in. Null for a form's Save |
| 782 | `isSamePlace` takes the place to compare with; default `this.edited`, as before |
| 1274 | new `ownWrite()`: `lastWrite`, or null when it is of another block |
| 1282, 1247 | `pinFromLastWrite` and the argument of `rebaseCardPin` read `ownWrite()` |
| 1029 | `noteEdited` runs for a host with no registry entry too |

```ts
private ownWrite(): typeof this.lastWrite {
	const now = this.lastWrite && this.drawnPosition();
	if (!now) return this.lastWrite;
	return (this.isSamePlace(now, this.lastWrite!.place) ?? !this.showsKnown(now)) ? this.lastWrite : null;
}
```

- **Same place:** the record counts, as on base. This keeps SC-584, SC-594 and SC-607: right after a click the section is behind, and the record is what finds the block.
- **Another place:** the record is dropped, also when the section is behind.
- **Cannot tell** (blocks or lines added or removed since): the record counts only while the section does not show what the card knows.
- `drawnPosition` finds the block by its order in the callout, not by its body. A stale window with a twin holding the known number therefore does not fool it.
- `place` is in the section's own coordinates, so it works for a part of a note without converting line numbers.
- Line 1029 matters for jest only: in the app a card has its entry before the first click. Without it 75 framework tests fail, because their hosts have no entry and so no place. If you would rather keep the guard, the tests need an entry.

### (b) at the move: rejected on its own

(b) draws the card again when `reconcile` finds it on another block than the one it was drawn on. Alone, it was right in all 119 clicks of the reach layouts I gave it, but still made **6 wrong writes** in 505 clicks with an outside edit between them. All 6 came after an identical callout was added above: the outline changed, so it cannot say the card moved, and the old record still wins. It also depends on a processor call, which an outside deletion does not cause.

### (a)+(b): the option

Nine lines on top of (a): `movedToTwin()`, and one line in `reusedBlockBody` that asks it. It compares where the card was drawn (`drawn.part`) with where it is now. `$E/gh378-r1-ab2-on-top.diff`.

- **Gain:** all refusals in the reach table go away.
- **Cost, measured:** in a heading embed or hover, after [6,6] with the lower counter clicked first, deleting the upper counter from outside makes later clicks refused. Base and (a) save them, by luck: the stale record names the block that is left. The other click order is refused on all three builds.
- `test/dom/framework` with it: 6549 passed. The lifecycle scenarios were **not** run with it.

## 4. Suspects

| Reader | After a move, with (a) |
|---|---|
| `pinFromLastWrite`, from `takePinFromSection` (callout or quote window; no own fence found) | **Was the bug.** Safe now |
| `rebaseCardPin`, whole note: the record replaces the section's pin when the section is behind the disk | Was open to the same wrong write (by reading, not measured). Safe now |
| `rebaseCardPin`, part: the record places the pin when the link cannot | Same. Safe now, refuses |
| `rebaseCardPin`, part: `drawn` is stale | Refuses. This is #376. Cannot write wrong: its line must equal the link's |
| Block edit form (`pinPosition` -> `takePin`) | **Wrong on base** (15 of 36 trials). (a): 26 right, 10 refused (all in parts). (a)+(b): 36 right |
| `winnerLine` in `claim` (`lastWriteLine`) | A candidate needs a live ticket, so its last write is recent and the line was just set. In a part it compares a note line with part lines: it can see a collision that is not there, and the card is then drawn fresh. Not a wrong write |
| `reusedBlockBody` (`lastWriteLine`) | Same mix of note and part lines. It can only skip a redraw when the body on the element differs, and a move needs equal text. Not reached |
| `writtenBlockKey` in `livePreviewFocusCarry.ts` (`lastWriteLine`), also used by the state carry | Runs for the card's own save, right after the line is set. Safe |
| `edited`: `isSamePlace`, `isTwin`, `isEditedBlock`, `isOnEditedBlock` | Set again at each round's first click. Between rounds it is stale, but these are asked only with an unsaved edit or a live ticket. Safe |
| `undrawn`, `lastLanded` in `takePin` | A card in an embed uses the section path unless it took edits over; then `landedPinHolds` compares places. Safe |
| `continueFrom` (`lastWriteLine`, `edited`) | Set from the block as drawn. Safe |

"Safe" in the last five rows is from reading, supported by the fuzz, not by a trial aimed at each.

## 5. Safety

**Outside edit between two waited-for clicks** (13 kinds of edit, 12 surfaces, 312 trials a build):

| | Right | Refused | Wrong |
|---|---|---|---|
| Base | 1264 | 177 | 76 |
| (a) | 1325 | 192 | 0 |
| (a)+(b) | 1433 | 84 | 0 |

- These are from `p1_fixcount.py`. The first table script (`p1_cmp.py`) prints 80 wrong for base and 6 for each prototype. My swap edit damaged a fence in the two-by-two note, so from the third card on, card and block numbers were one apart, and it compared the wrong pair. I read the saved note to confirm it.
- 3 clicks a build never reached a card (the card was gone) and are left out.

**Outside edit within a click's 400 ms, or right around its save** (6 surfaces, 3 moments, 234 trials a build), from [6,6] with the cards moved:

| | Every click saved | A click missing | Wrong block or edit undone |
|---|---|---|---|
| Base | 63 | 74 | **97** |
| (a) | 129 | 102 | **3** |
| (a)+(b) | 204 | 30 | **0** |

- The 3 on (a) are also wrong on base. A click on A is refused, its card keeps showing it, A is deleted from outside, Obsidian gives the element to B, and the next click there saves both. It is a result of refusing (as in #376), not of the stale record. Repeated on purpose: 9 of 12 on (a), 12 of 12 on base; not repeated with (b).
- In 25 of the 102 no Notice was seen. Two likely reasons, not checked one by one: the Notice is shown once per note per 5 s, and my outside edit overwrites a save that lands while it runs.

**Quick clicks from the moved state** (10 clicks, 40 to 460 ms apart, saves free or held 150 / 700 ms, 96 trials a build):

| | Bad trials | Clicks in a wrong block | Clicks missing |
|---|---|---|---|
| Base | 82 | 37 | 342 |
| (a) | 36, all in heading embeds | 0 | 184, all with a Notice |
| (a)+(b) | 0 | 0 | 0 |

One callout with 3 or 4 counters, saves held 0 / 250 / 700 ms, 72 trials: 0 in a wrong block on base and (a); 6 and 4 clicks missing.

**jsdom fuzz**, #367's model with every trial in a whole-note embed, 1000 seeds a cell:

| Seeds with a wrong write | Base | (a) | (a)+(b) |
|---|---|---|---|
| Waited-for clicks | 23 | 0 | 0 |
| Quick clicks, slow saves | 4 | 3 | 2 |
| Waited-for clicks, outside edits | 34 | 1 | 1 |
| Quick clicks, slow saves, outside edits | 57 | 53 | 53 |

- No seed has a wrong write or a lost click on (a) that base does not have.
- One seed (733) differs in its last clicks: base refuses a click, (a) saves it in its own block together with an earlier refused one. Not a wrong block.
- Of the seeds left over I traced six. Five behave the same outside an embed. The sixth is follow-up 3. I did not trace the 53.

**Suites:** `test/dom/framework`: 77 suites, 6549 passed on (a) and on (a)+(b). tsc and eslint on `src/framework/host` clean on both. Lifecycle on (a), 23 of 23: G-S6g, 6h, 45, 56, 61, 62, 63, 64, 73, 77, 83, 87, 91, 92, 96, 97, 99, 108, 112, 115, 340, 342, 367.

## 6. #376

Measured with its own steps and quick clicks, plain counters in a heading embed, 12 trials a build:

| | Bad trials | Clicks not saved |
|---|---|---|
| Base | 6 | 54 |
| (a) | 6 | 54 |
| (a)+(b) | 0 | 0 |

- It is wider than the ticket says: it also happens in Reading view, in heading hovers, and with slow clicks (1,0,0).
- To fix it: the nine lines of (b). They are not in the prototype branch.

## 7. Rules the tests must cover

1. Issue order, whole-note embed, two callouts: every click in its own block, no Notice. Also quotes, and two callouts with two counters each.
2. The same through the edit form: pencil on the moved card, Save.
3. The record still counts when the section is behind the card's own write, also when a twin in that window holds the known number (J19 has this for one callout).
4. After a move **and** a changed outline (text added at the top, an identical callout added above): still the block the card is on. Rejecting (b) rests on this.
5. After a move **while** the section is behind the write: refused or right, never the old block.
6. A form's Save leaves no place: a later pin on that host does not take the record once the section shows it.
7. Part of a note, link not placeable, card moved: refused, not the record's block.
8. With (a) alone: callouts in a heading embed are refused with a Notice. With (b): saved, and so are plain counters (#376), including a third card that was never written.

## 8. Steps for `G-S378`

Note: two `> [!note] Camp` callouts, one identical counter each at 5, a line of text after each. Host note: `![[note]]`. Model it on `gs340Cell` (real clicks, wait for the file to change, then 1500 ms).

| Cell | Surface | Steps (0 = upper) | Note and cards must be | Base gives |
|---|---|---|---|---|
| a | whole-note embed, Reading view | `+` on 1, 0, 0, 1 | [7,7] | [6,8] |
| b | the same, Live Preview | the same | [7,7] | [6,8] |
| c | hover of the whole note, Reading view | the same | [7,7] | [6,8] |
| d | whole-note embed, Reading view | `+` on 1, 0, then pencil on 0, set 46, Save | [46,6] | [6,46] |
| e (only with (b)) | heading embed, Reading view | `+` on 1, 0, 0, 1 | [7,7] | [6,8] |

- **Assert the shape was reached:** keep the element of card 1 before the first click. After the second save it must be the element card 0 is in. Without the move the cell proves nothing.
- Check the note after **each** click: a wrong click followed by a right one can hide in a sum.
- No Notice, and the cards show the note's numbers.
- No forced timing. All five base results were the same in every run.
- `t.reset` the note between cells. A refused form stays open and blocks the next clicks, so close it.

## 9. Not verified

- Full jest, `lint:review`, e2e, shots and freeze. No CSS was touched and `styles.css` has the expected sha256.
- Lifecycle with (a)+(b). Whole lifecycle parts on either build.
- Held saves in a hover preview of a heading; the fuzz models whole-note embeds only.
- Popouts, touch, mobile, other Obsidian versions.
- An embed and the note's own pane open side by side.
- The pencil and Save were pressed by script, not by the mouse. Focus for the keyboard trials was set by script.

## 10. Follow-ups (none fixed)

1. **#376:** its text should say Reading view, hover previews and slow clicks too, unless (b) lands.
2. **Keyboard focus is lost** when the upper counter reaches the lower one's number (focus goes to the page body, further Enters do nothing). Same on all builds and in a plain note.
3. **jsdom only (seed 285, slow saves):** a card moved with an unsaved edit writes while its new element is not in the page yet, so `inEmbed` is false and no record is kept. A click before the next redraw can then find the twin by its body. On base too. I tried 72 trials a build with held saves in real Obsidian and did not see it. Reading `inEmbed` inside the `vault.process` callback would probably close it.

Drive-by fixes: none.

## Artifacts

- `$E/gh378-r1-proto.diff`, `$E/gh378-r1-ab2-on-top.diff`
- `$E/scripts/`: `p1_scn.mjs` (trials; needs `r5_scn.mjs` beside it), `p1_mkharness.py`, `p1_drive.mjs`, `p1_plan_*.py`, tables `p1_agg.py`, `p1_fixcount.py`, `p1_cmp.py`, `p1_close.py`, `p1_quick.py`, `p1_fz.py`, and `p1-fuzz.test.ts`. The scripts have the scratch path written in them.
- `$E/plans/`, and `$E/logs/` (one JSON line per trial, gzipped; `life-1.log`, `life-2.log`, `jest-*.log`). `reach` holds base, `reach2` both prototypes.
- Bundles: `$S/bundle-base`, `bundle-a2` (= (a)), `bundle-ab2`, `bundle-b2`.
- Worktree: back on `gh378` at `fae3f94f`, `git status` empty, `node_modules` installed. Nothing pushed.
