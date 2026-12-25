# gh249 r1: probe, measurement only (no plugin code changes)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh249/gh249-brief-common.md` and `gh249-decisions.md` (same dir) first; they bind this round.

## Question
In real Obsidian on develop `b16117e2`, what does an item of a negotiation's options menu do when the card is replaced, or refreshed, while the menu is open?

Code: `src/elements/negotiation/view.ts` (`buildHead`, `resetNegotiation`, `update`, the unload hook), `src/framework/view.ts` (`persist`, `flushPersist`), `src/framework/host/` (the hosts' `replaceSource`: read what a released/unloaded host does with a write), `src/elements/negotiation/focusRules.ts`. This `new Menu()` is the only one in the plugin.

## Do
Write a TEMPORARY e2e spec (never committed; delete it afterwards and leave `git status` clean) with the existing driver (`e2e/driver/negotiation.ts`, `e2e/specs/negotiation/outside-edit.e2e.ts` shows outside edits in Reading view, Live Preview and the pinned sidebar). See `e2e/README.md` for running one spec. Single specs need no host lock.

Matrix, each cell at least 3 runs:
- Surface: Reading view, Live Preview, pinned sidebar (experimental).
- Change while the menu is open:
  1. outside edit of the block (`vault.process`, e.g. initial_interest 3 -> 2, with Patience moved to 1 first and that save settled);
  2. outside edit of prose above the block only;
  3. the card's OWN save: click a Patience seal, open the menu within 400 ms so the debounced write lands with the menu open, then wait for the redraw;
  4. (Reading view only) the item chosen as soon as possible after the outside edit, before the old card is unloaded.
- Then choose: (a) Reset negotiation, (b) Reset argument (with an appeal chip pressed beforehand so there is something to clear).

Per cell record: was the old root disconnected / the view replaced; is the menu still open after the redraw; every Notice text shown; the note's block 1.5 s after the choice (did the reset land? did the outside edit survive? is any other block touched?); what the visible card shows; where focus is. Case 3 in Live Preview is the most important one: say plainly whether Reset and Reset argument WORK today there.

Also measure:
- how `m.hide()` behaves when called from the view's unload callback in both views (temporary local patch, reverted): does the menu go, any console error, where does focus go when the menu was opened with Enter on the button (compare with the SC-656 hand-off, which gives the redrawn card's same control focus);
- in the pinned sidebar the view is refreshed in place (`refreshFromOutside` -> `update`): does Reset from the still-open menu reset the new model properly?
- a signal, available at the view's unload, that separates "my own save is redrawing me" from "an outside change is redrawing me" even when focus is NOT in the card (look at `viewRegistry` tickets, `ownSaveCarried`, `lastWriteLineStart`, `lastKnownBody`). Name candidates with file:line; do not implement.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh249/gh249-r1-probe.md` with the matrix as a table. Return contract as in the common brief.
