# gh342 r3 review (returned inline by the reviewer; saved by the owner, findings verbatim, evidence shortened)

Verdict FIX. Reviewed `79e8ccff` on `e612bbf1`. One HIGH, in the D7 number masking. Everything else attacked held.
Evidence: `/tmp/claude-1000/s/281410877227/scratchpad/gh342-r3-review-k4q/` (`scripts/k4q_mod.mjs` probes, `logs/`). Patch copy: `gh342-r3-prescribed-fix.patch` here.

## HIGH-1: the added click can act on a different creature
**Where:** `src/framework/host/pressCarry.ts:32-36` (`shownOn` masks every digit), used at `:202`. The signature check at `:204` does not catch it, because these controls carry no row name.
**Cause:** masking makes "Ogre #1" equal "Ogre #2", and "Hero 1" equal "Hero 2". The tracker's `Add Condition` and `Remove condition: X` buttons have the same label in every row.
**Failure, using only the plugin's own UI:**
1. The same tracker is open in two panes, and both Ogres are Grabbed.
2. Click the Ogre #2 cell in pane A. That selection is saved to the note.
3. About 0.4 s later, press "Remove condition: Grabbed" in pane B, which still shows Ogre #1.
4. The save redraws pane B mid-press, and the detail row becomes Ogre #2.
5. The tracker clicks there. Grabbed is removed from Ogre #2 and saved, with no message.

On base this press is only lost, so D2 is broken. Natural timing: 60 presses, 33 added clicks, all 33 on Ogre #2. Hero 1 / Hero 2 swapped by an outside edit: 4/4 wrong. Two creature entries both reading "Ogre #1": 2/2 wrong, and unmasked text cannot tell these apart.

**Prescribed fix** (tried, +18/-4, one file):
- **Mask less:** with no edit of its own pending, mask digits only in text nodes with no letter and no `#`. Everything else must match exactly.
- **Compare the row:** also compare the row keys on the pressed node's ancestors: `data-detail-key`, `data-instance-key`, `data-hero`, `data-round`.

With both: 0 wrong rows in every case; another pane's Malice + 6/6; counters 8/8; forced redraws 72/72; G-S342, G-S61, the 58 unit tests, tsc and eslint on the file pass.
**Tests to add:** jest: a name that differs only by its number, and a changed row key. A two-pane tracker trial in `G-S342`. Correct the comment at `:28-31` and "numbers are ignored" in `.repo-docs/architecture.md`.
**Remaining gap:** hero rows named only by a number ("1", "2") would still be masked.

## LOW
1. `pressCarry.ts:58`, `pathOf` throws if the pressed node is already detached. The click shield blurs a focused field on the same `pointerdown`, before this code runs. If that blur rebuilds the control: `TypeError: Cannot read properties of null (reading 'children')` (reproduced in jest; no current element does this, by reading). Fix: return early at `:109` when `!root.contains(target)`.
2. `pressCarry.ts:26,194`: counter and embed in one callout, Live Preview: saving the counter replaces the embed and a press inside the embed is still lost. Base too. Safe.
3. Test gaps, 17 of 51 mutants survive; these five deserve a row: modifier keys on the added click; `sourcePath` in the look-up; `under === target` for a press on plain text; the `written` body argument; the button check at release.

## Held
216/216 forced on 9 surfaces; stalled write base 5/192 lost, head 0/192; unforced 125/125 with 0 added; real X11 mouse 36/36; drag off, right and middle button; late click after modal, scroll or note change; partial rebuild (delivered); plugin off mid-press; block identity over 12,000 random edits; press cost 0.2 to 0.4 ms.
Gates on `79e8ccff`: same bundle hashes as r2; tsc, lint, lint:review, jest green; r2's other gate logs match its claims.
Not verified: nested cards, popouts with a real mouse, pen, macOS, Windows, mobile; encounter, party, project and hero cards.
