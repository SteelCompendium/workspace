# gh342 r3 — independent adversarial review

Read `gh342-brief-common.md`, the ledger, `gh342-r1-probe.md` (design) and `gh342-r2-implement.md`. You did not write any of this code. Review the branch head against `origin/develop`. Execute and probe in real Obsidian; do not only read. Do not fix anything; commit nothing on the branch.

## Try to break it
1. **Two clicks for one press.** Any surface, any timing, a double-click, a press whose browser click does arrive.
2. **A click on the wrong thing.** Identical counters in one callout; a block added, removed or swapped above during the press; the redraw shifting the layout so another control is under the pointer; press on +, release on -; a control that changed meaning in place; a disabled control; two panes on the same note; a card that became read-only.
3. **A click where the browser sends none.** Press, drag off, release; right and middle button; text selection; `pointercancel`; release outside the window; Escape or a window opened mid-press; navigating away mid-press.
4. **Side effects of the synthetic click.** Focus, focus ring, menus opened from it, links, checkboxes, the callout staying a card, scroll position, `MouseEvent.detail` readers.
5. **If a write is ever held:** a hold that never ends, lost edits on note switch, plugin off, or app close, and write order between cards of one note.
6. **Lifecycle:** listeners in popouts, after plugin off/on, leaks of removed cards.
7. **Tests:** break the source on purpose (at least 8 mutants, one per rule) and say which tests catch each. A new check that stays green without the fix is a finding.
8. **#365:** G-S61 must be exactly as strict as on develop. Repeat its stalled-write case (116 to 123 ms, 192 trials or more) on base and head.

**Head to review: `79e8ccff` on `e612bbf1`.** Gates: rebuild and compare the `main.js` / `styles.css` hashes with r2's, run tsc, lint and jest yourself, and check r2's logs and exit codes for the rest against the claims. Do not repeat the full lifecycle, e2e, shots or parity: they ran on this same head, and run again after any fix round. Run single lifecycle scenarios as you need them.

## Aim at these in particular
- Ledger D7: with no edit of its own pending, the pressed card is compared with its numbers masked. Try to make a press land on another row: "Goblin 1" / "Goblin 2" reordered or renamed by the other pane or an outside edit during the press; two counters whose names differ only by a number.
- The 500 ms wait: the user presses again, scrolls, or opens something before the late click is sent.
- The browser's own click on a container outside the cards (Reading view, embeds) comes IN ADDITION to ours. Does anything of Obsidian's act on it?
- A card that rebuilds only PART of itself during the press (its own view, a modal closing, another control's handler). r2 infers that the browser then clicks inside the card, on a common ancestor, and the tracker takes that as answered, so the press stays lost. Is it reachable by a user, and was it lost before this branch too?
- The new end-of-press rule: a `pointermove` with no primary button down ends the press. Can one arrive between a real press and its release?
- `isTrusted` / synthetic clicks: anything in the plugin or Obsidian that ignores or misreads ours.
- Large notes and an initiative tracker with 25+ creatures: cost of a press, and of the observer during it.
- Out of scope, already filed or dropped: #367 (identical neighbour's clicks overwritten during a slow save), #368 (Space), the pinned sidebar card.

## Report
`gh342-r3-review.md` in the ledger dir. Verdict LAND or FIX; findings by severity with file:line, failure scenario, prescribed fix; gate numbers; what you did not verify.
