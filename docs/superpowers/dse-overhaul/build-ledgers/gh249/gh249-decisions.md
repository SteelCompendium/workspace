# gh249 decisions ledger (GitHub issue #249, DSE)

Base: develop `b16117e2`. Worktree `gh249`. Owner run is unattended; Scott away. No push, no tag, no release.

## Issue text (verbatim)
Title: Negotiation: choosing Reset from a menu left open across an outside edit says "reset" but changes nothing
> **What happens:** open a negotiation's options menu (the ⋮ button). While the menu is open, the note changes from outside the card (another pane, sync, or a script). The card redraws but the menu stays open. Choosing Reset then shows the notice "Negotiation reset to initial state", but the note is not changed: Patience stays where it was.
> **Expected:** either the menu closes when the card redraws, or Reset resets the redrawn card. It should never show the notice without resetting.
> Agent notes: [...] The Reset item's onClick closure is bound to the old, unloaded view (`src/elements/negotiation/view.ts`, ⋮ onClick / `resetNegotiation`). Candidate fix: hide the menu on view unload, or make the item a no-op once its view has unloaded.

No comments on the issue, no Scott ruling. Both outcomes under "Expected" are allowed by the issue.

## Owner decisions (veto points)
- ~~D1 provisional: close the menu whenever the card is replaced.~~ superseded by D1 final.
- **D1 (final, 2026-12-25, after r1):** the options menu closes when its card is unloaded, EXCEPT when the redraw is the card's own save (Live Preview): there the menu stays open and both items work today (r1, 3/3), so closing would be a regression. Not "retarget to the redrawn card": the Director opened the menu on numbers that are no longer there.
- **D2 (final):** the Notice "Negotiation reset to initial state" is shown only when the write reports success (`await this.persist()` is true). Text unchanged. Cost: it appears about 0.4 s later than today (the save debounce). When the write is dropped, the existing "was not saved" Notice is the only one. This also covers any path where the menu could not be closed (native OS menus, the short gap before the redraw, the sidebar with a lost anchor).
- **D3:** pinned sidebar refreshed in place: the menu stays open and works on the new model (r1). Leave it.
- ~~D4 first wording~~ widened after r3 L2: **D4:** once a Live Preview own save has redrawn the card under an open menu, that menu belongs to no loaded view. It stays through whatever comes next: an outside edit (Reset then says "not saved"), or closing the note / switching file / disabling the plugin (Reset then writes the note and truthfully says "reset"). Pre-existing on `b16117e2`, rare, no code.
- ~~D4: accepted remainder: an own save redraws the card in Live Preview with the menu open, and THEN an outside edit changes the block: the menu stays, a Reset says "not saved". Honest, very rare, no code.~~
- Sidebar lost-anchor false Notice (r1 follow-up): folded into this ticket (D2).

## Round log
- r1: probe (orchestration:implementer), measurement only.
- r1 result: bug reproduced in Reading view and Live Preview, 3/3. Own-save case works today. Report `gh249-r1-probe.md`.
- r2: implementation (orchestration:implementer, fresh identity from r1).
- r2 result: `1c4eb710` (028d40da, b85134be, fd6a7da3, 1c4eb710). jest 16346 / 2, negotiation e2e 103/103.
- **D5:** r2 follow-up (pinned sidebar: an outside edit inside the 400 ms after Reset replaces the model, the write then succeeds with the new model and "reset" is announced falsely) is folded in, because the issue says it should never show the notice without resetting. r3 measures it first.
- r3: independent review (orchestration:reviewer).
- r3 result: LAND; 0 BLOCKER/HIGH/MEDIUM, 3 LOW, 6 INFO. D5 as r2 inferred it does not happen (16/16 honest); a narrower variant does (L1, slowed save, 2/2).
- **Rulings on r3:** L1 folded into r4 (the reviewer's guard + one test). L2: no code, D4 widened above; no ticket (rare, truthful). L3: comment corrected in r4. I1 (identical twins: a change to the upper block closes a menu opened on the lower one, because Obsidian replaces that card too): accepted, listed as a veto point. Surviving mutant (host asked after super.unload()): accepted, no behaviour difference found.
- r4: fix round, r2's implementer resumed.
- r4 result: `5c15674e`. jest 16347 / 2, negotiation e2e 103/103, main.js `0d732a7f…`, styles unchanged.
- r5: scoped re-review of 1c4eb710..5c15674e (r3's reviewer; did not author it). Then r6: full battery (orchestration:chore), after r5 because both use the one worktree.
- r5 result: LAND on `5c15674e`, 0 findings above INFO. I1 (a saved reset can be called "not saved" when an earlier save is slower than 400 ms and an outside edit lands meanwhile; 0/12 at normal speed): dropped, needs a slow disk plus an outside edit. I2: dropped, both Notices are true.
- r5 follow-up (pinned sidebar overwrites an outside edit after a slow save; pre-existing, data loss): file a GitHub issue.
- r6: full battery (orchestration:chore) on `5c15674e`.
- Filed #374 (sidebar overwrites an outside change after a slow save). Closing comment drafted: `gh249-closing-comment.md`.
- r6 result: full battery green on `5c15674e`, no reruns: lifecycle 66/66, e2e 1045/1052 (0 failed, 564/564), shots strict OK, freeze 320/320, parity 0/0/24, jest 16348/1. LAND-READY reported to the dispatcher.
- LANDED: develop `5c15674e`. Closing comment posted, #249 closed.
