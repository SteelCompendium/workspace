# gh378 r3: independent review of `68b0a51a` (base `ebc24649`)

- **Verdict: FIX.** One code fix (M1, five lines, tried) and the CHANGELOG wording. M2 needs your ruling.
- **No waited-for `+` click on the head landed in a wrong block:** 0 of 6463, base 259. Whole-note embeds and hovers: 2513 of 2513 saved. D8 holds.
- **M1:** in an embed or hover of one heading, one line added under that heading brings #376 back: later clicks are refused. 120 of 560 clicks after the edit on the head, 0 of 560 with the tried fix.
- **M2, a regression for callouts:** press Undo on the "Caught breath" toast, or Apply in an open Stamina window, after the card was handed on. In a whole-note embed the head writes the other block with no Notice, base the right one. Plain blocks and notes outside embeds do this on base too.
- **D9 holds.** A kept form saved in its own block or was refused, in every trial.
- **An open Stamina window** in a heading embed closes with no Notice and loses the staged change (6 of 6). Base saved it for callouts, refused it for plain blocks.
- **Tests:** three rules can be broken with `test/dom/framework` still green.
- `G-S378`: head 3 of 3 green, base red in all six cells.

`$E` = `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/r3`. All Obsidian trials ran in 1.15.1 with bundles I built (`main.js` of the head is `775a0416...`, as r2 reported). "Part" = an embed or hover of one heading, also nested. "Refused" counts clicks not saved; the Notice is shown once per note per 5 s.

## Findings

### M1 (Medium): after a line or block is added, a handed card is not drawn again
`src/framework/host/ReadingModeBlockHost.ts:1309`. Base has the same refusals for plain blocks, and wrong writes for callouts.

- **Cause:** `movedToTwin` compares outlines. When a line or block was added since the card was drawn, `isSamePlace` answers "cannot tell" (null), and the card stays.
- **Scenario:** `![[note#Camp]]`, two identical counters. Click 0, 1, 1 (6, 7). Type a line under the heading in the note. Click 0 (7, 7), then 0 again: refused, and again on each further click.
- **Measured** (`stale3`, 120 trials a build, clicks after the edit): 

| | Right | Refused | Wrong block |
|---|---|---|---|
| Base | 412 | 108 | 40 |
| Head | 440 | 120 | 0 |
| Tried fix | 560 | 0 | 0 |

- It happened with a line above the blocks, a line between them, and an identical block added at the end. A line above the heading does no harm.
- **Later harm (jsdom, seed 6070):** the refused clicks stay on the card. When the block was then deleted from outside, the next click wrote them all into the twin. On base the clicks were never saved.

**Tried fix** (`$E/r3-tried-fix-moved.diff`): when the outline cannot tell, ask `mapLineStrict` where the card's block went; when that cannot tell either, draw again.

```ts
const same = this.isSamePlace({ text, lineStart: fence.lineStart }, placeIn(from.text, from.line));
if (same !== null) return !same;
const at = mapLineStrict(from.text, text, from.line);
return typeof at === 'string' || at.line !== fence.lineStart;
```

- r2's 20 tests pass, `test/dom/framework` 6564 passed, tsc clean, `G-S378` green.
- My outside-edit plan, 72 part trials: 36 clicks saved that the head refuses, none the other way, no wrong write.
- Fuzz, heading embed, 1500 seeds a kind: clicks lost 1046 to 758 (waited-for) and 2018 to 1874 (quick). No click in a block nobody clicked. Two quick-click seeds (5255, 5333) have an extra count the head does not have, against 0 the other way; not traced.
- Cost: as the head (see below).
- Tests for it are in `r3-extra.test.ts`: two red on the head, green with the fix.

### M2 (Medium, needs a ruling): Undo and an open window follow the card, not the block
`ReadingModeBlockHost.ts:1289` (`ownWrite`), reached from `src/elements/stamina-bar/view.ts:167, 239, 265`. `src/elements/hero/view.ts:419, 500, 534` use the same calls (by reading, not tried).

Base sent these to the block of the card's last write, which here is the one the user means. With (a) they go to the block the card is drawn on now. One trial per surface:

| Case | Where | Base | Head |
|---|---|---|---|
| **Undo:** Catch Breath on the lower bar, the upper bar's window makes both read the same, then Undo within 8 s | callouts, whole-note embed or hover (3) | lower undone, right | **upper changed, no Notice** (3 of 3) |
| | callouts, part (3) | right | refused with a Notice (3 of 3) |
| | plain blocks, whole-note embed or hover (3) | upper changed | same |
| | plain blocks, part (3) | refused | same |
| | no embed, Reading view (2) / Live Preview (2) | upper changed / right | same |
| **Window:** damage staged on the lower bar, the upper block gets the same text from outside, then Apply | callouts, whole-note embed or hover (3) | right | **upper changed, no Notice** (3 of 3) |
| | plain blocks, whole-note embed or hover (3) | upper changed | same |
| | no embed, both modes (4) | upper changed | same |

- Undo needs no outside edit, only normal clicks within the toast's 8 s. Both cases are rare.
- (a) alone does the same. The prototype's wider (b) closes the window instead, and its Undo is wrong too.
- **Prescribed:** a separate issue for every surface: take the pin when the window opens or the toast is shown (`pinPosition()`), and write through it, as the block form does. I did not try it. The head makes callouts in embeds behave as plain blocks and ordinary notes do already, so I would not hold #378 for it.

### L1 (Low): an open Stamina window vanishes in a part embed
`src/framework/host/remountReused.ts:145`. Same steps as the window case above, six part trials.

- **Head:** the window closes when the upper block changes, with no Notice. The staged change is lost (6 of 6).
- **Base:** stays open. Apply is saved right for callouts (3 of 3) and refused with a Notice for plain blocks (3 of 3).
- **Fix:** M2's pin would allow keeping it open. Short of that, a Notice as the pinned sidebar shows (`finishOutsideRefresh`).
- Initiative and montage windows: not tried.

### L2 (Low): rules without a test
18 breaks, each against all of `test/dom/framework`; 14 went red. Still green:

| Break | Real gap? |
|---|---|
| line 1292, "cannot tell" always drops the record (`?? false`) | Yes. Test written, red on this break |
| line 1304, no embed check: cards in plain notes would be drawn again | Yes. Test written, red on this break |
| line 1304, no `hasPendingEdit` check | Yes, no test written |
| line 1305, no body check | Mostly equivalent: `reconcile` redraws a card with another body anyway |

### L3 (Low): CHANGELOG promises too much
- `CHANGELOG.md:7` "a click is never written into another card's block": not true for M2. Suggested: "Now: a click changes the card it was made on."
- `CHANGELOG.md:11` "both cards save every click": not true for M1, nor for the accepted cost of (b). Suggested: "Now: both cards keep saving."

### L4 (Low, information)
- **The accepted cost of (b) lasts.** After one of two equal blocks is deleted from outside, every later click on the one left was refused, up to 6 in a row; a later edit of the note did not heal it. It comes from either deletion, not only the upper one. In the outside-edit plan 17 clicks that base saved, in the edit-while-saving plan 15. The tried fix does not cover it.
- **Two new refusals seen only in jsdom.** Seed 5968: two callouts swapped from outside while a save runs, then a click before the redraw. Seed 5121: heading embed, a block added earlier, then a click in the milliseconds between another card's save and its redraw. Always refused, never wrong.
- **Live Preview, part embed, form open on a handed card, note then left:** the form stays open and Save writes its own block (2 of 2). Base closes it. Reading view and hovers keep it open on both builds.
- `reusedBlockBody` is still called "Read-only" at line 1068 but sets `handedOn`.

## Checks you asked for

**D8, whole-note embeds and hovers:** 2513 of 2513 clicks right on the head (base 2367 right, 93 wrong, 53 refused). That includes outside edits after the hand-over, an edit under a click that is not saved yet, deletions after that, and an outer link with `#`.

**D9:**
- Only `reconcile` calls `reusedBlockBody`, and it releases the card right after the flag is set (by reading).
- Form on a handed card, then value changed, upper block deleted, own block deleted, note left, plugin off: Save wrote the form's own block, or was refused when that block was gone. Plugin off closes the form. The same as base apart from L4.

**The dropped entry guard:** no effect in the app (by reading). A card gets its entry in `ViewRegistry.own` before the first click, the pinned sidebar has a host class of its own, and the throwaway host in `redraw` never saves. Putting the guard back turns 75 tests red.

**Real Obsidian, waited-for clicks, both modes** (six plans of my own, 999 trials a build):

| | Base right / wrong / refused | Head right / wrong / refused |
|---|---|---|
| Whole note (embed, hover, outer link with `#`) | 2367 / 93 / 53 | 2513 / 0 / 0 |
| Part (embed, hover, nested) | 3195 / 166 / 525 | 3619 / 0 / 267 |
| Block id (embed, hover) | 64 / 0 / 0 | 64 / 0 / 0 |

- All 267 refusals on the head follow an outside edit. With no outside edit: 1216 of 1216 right, in the plan made for that.
- 166 clicks a build are left out: they never reached a card in my harness. I did not look up why.
- 5 of the head's right clicks also saved earlier refused clicks of the same block.
- Clicks refused on the head that base saved: 37 in the outside-edit plan (117 the other way), 29 in the edit-while-saving plan (52 the other way), all in part embeds.
- Layouts: two and three callouts, two callouts of two counters, quotes, plain, callouts mixed with plain blocks, two different callouts.

**Quick clicks**, saves free or held 250 / 900 ms, 72 trials a build without an outside edit: head 0 extra counts, 6 clicks missing in 3 trials, with Notices; base 22 and 119 in 34 trials. The 36 quick trials with an outside edit were only compared by eye.

**jsdom fuzz**, seeds 5001 to 6500, nine kinds (r1's model, and mine with a heading embed). Seeds with a write into a block nobody clicked, during the trial or after it: never on the head where base has none.

| Kind | Base | Head |
|---|---|---|
| Whole-note embed, waited-for clicks | 15 | 0 |
| the same with outside edits | 12 | 2 |
| Heading embed, waited-for clicks | 18 | 0 |

**Cost, one row of r2's table** (50 plain counters, heading embed, Reading view, first and second save, median of 6, load about 10): base 31 and 32 ms, head 102 and 142, tried fix 90 and 159. r2 had 38 / 96 and 50 / 156. The same picture.

**`G-S378`:** follows the authoring rules (failures through `t.cellProblems()` and `t.expect`, judged before the cleanup). With (a) alone it is red. The base and (a) runs left their temp folders with screenshots under `/tmp/dse-obsidian-lifecycle-*`.

**Gates on a clean clone of the head:** tsc and tsc -p e2e clean; lint 0 errors 1 warning; `lint:review` 0 errors 42 warnings; jest 16689 passed, 4 skipped, 16693 in all. r2 had 16691 and 2; the total agrees. I did not look up the two extra skips; my clone stands outside the workspace.

## Not verified
- Full lifecycle, e2e, shots, freeze, parity.
- Hover previews in Live Preview for the window, undo and form trials.
- Hero, initiative, montage and conditions windows.
- Popouts, touch, mobile, other Obsidian versions.
- Whether reopening the note heals the refusals of L4 (I expect so).

Drive-by fixes: none.

## Follow-ups
1. M2 on all surfaces, as a new issue.
2. Draw a card again after a refused click in a part embed. It would end L4's lasting refusals. Not tried.

## Artifacts
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/r3/r3-tried-fix-moved.diff`
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/r3/scripts/r3-extra.test.ts` (r2's file plus four tests: two for M1, two for L2)
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/r3/scripts/`: `r3_mk.py` (builds the trial script and harness), `r3_plans.py`, `r3_plans2.py`, `r3_scn.mjs`, `r3-fuzz.test.ts`, `r3_mut.py`, tables `r3_agg.py`, `r3_new.py`, `r3_show.py`, `r3_wb.py`, `r3_fz.py`. The scratch path is written in them.
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/r3/plans/` and `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/evidence/r3/logs/` (one JSON line per trial, gzipped; `mut.log`, `s378-*.log`, `gates.out`). `form.jsonl` and `form2.jsonl` hold trials spoiled by a form my harness left open; `form3.jsonl` replaces them. `stale2` never started; `stale3` is that plan.
- Bundles and checkouts: `/tmp/claude-1000/s/281410877227/scratchpad/gh378-r3-rev5m/`
- The branch and worktree are as I found them: `68b0a51a`, `git status --porcelain` empty before and after. Nothing pushed.
