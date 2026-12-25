# gh334 — decisions ledger (GitHub SteelCompendium/draw-steel-elements #334)

Worktree `/home/scott/code/steelCompendium/worktrees/gh334`, plugin dir `<worktree>/draw-steel-elements`, branch `gh334`, base develop `9117187e`.
Tracker is GitHub: only the owner posts (`gh issue comment`). No AI attribution or co-author trailer anywhere (Scott's global rule). Workers never touch the tracker.

## Issue #334, verbatim core
> The menu panel above a block (pencil, Collapse, `</>`) vanishes from under the pointer about 0.4 s after a `+` or `-` press on the block, and a click on the spot where the pencil was goes through to whatever is behind it.
> Steps: 1. A note with a `ds-counter` block. [...] 2. Press `+` on the counter. 3. Move the pointer straight up onto the pencil in the panel above the card and rest there (within about 0.4 s of the press).
> What happens: About 400 ms after the press the panel disappears. The pencil is neither drawn nor clickable. [...] It stays that way for as long as the pointer does not move back onto the card (moving within the strip above the card does not bring it back). A click on the empty spot goes through: [...] in a Live Preview pane it lands on the editor line above the block
> Expected: The panel stays shown while the pointer rests on it.
> A `+` is written after the view's 400 ms persist debounce. Obsidian then redraws the section. [...] in a Live Preview pane the card is rebuilt.
> A moved or rebuilt card is no longer `:hover`. With the pointer on the panel (outside the card's box) the panel goes click-through, so the pointer now hovers what is behind the panel and the card can never become `:hover` again from there.
> A fix here should add a lifecycle cell that rests the pointer on the pencil across the redraw and then presses it, in a hover preview and in both kinds of pane.

Comment 2026-12-22 (Scott's account, written by gh332's owner), verbatim core:
> Fixed in a hover preview and in Reading view by #332 (`0cbf6d4a` on `develop`, after 7.0.4). `G-S83` now checks both by resting the pointer on the pencil across the redraw and then clicking.
> **Still open here:** a Live Preview pane. There the card is rebuilt rather than moved, so the new card has to be told that the pointer was on the old one. `adoptView.ts` has the version for a moved card (`data-dse-chrome-hold`).

## Scott
- Unavailable this session (via dispatcher): "make sensible calls yourself, record them in the ledger and issue, and flag anything he may want to veto." Never deploy, tag, release or publish. The dispatcher lands.

## Owner decisions (2026-12-24)
- D1 (scope): the Live Preview pane only; the other two places are fixed (#332).
- D2 (mechanism): carry "the pointer was on this card" from the old root to the rebuilt one and use the SAME hold as #332 (`data-dse-chrome-hold`, same end conditions). Capture where SC-602/SC-605 capture (`beforeRelease`, plus the identical-twin editor-update case), claim by the block's next mount.
- D3 (when): only for the card's OWN write (fresh ticket), as in SC-602/SC-605 and `adoptView`. An edit from elsewhere (typing, sync) that rebuilds the card under a resting pointer is not covered, as in Reading view today.
- D4 (never wrong): the hold must never reveal another block's panel, another pane's copy, or a panel the pointer has left. When in doubt: no hold. Not on touch.
- D5: no change to print or to the panel's look; the freeze baseline must not move.
- D6: G-S83 gets a `form pane lp` cell in the fixed worst order (as `form pane rv`): the scenario count stays 65.

## Round log
- r1 (implementer, Sonnet) dispatched 2026-12-24: measure, fix, jest, G-S83 `form pane lp`, changelog, docs.
- r1 DONE: `e83924b5` (fix, jest, changelog) + `f625d935` (G-S83 `form pane lp`, docs) on `9117187e`. Unfixed 3/3 red on the new cell only, fixed 10/10; part 5 7/7; jest 15981 / 2 skipped. Report `gh334-r1-implement.md`.
- Ruling, r1 follow-up (a popout's document is in quirks mode, where a bare `:hover` does not match, so #332's hold never works in a Reading view popout): FOLD into the fix round after review. One selector in the same helper, same symptom as this issue.
- r2 (independent reviewer, Opus) dispatched.
- Owner looked at `gh334-r1-before.png` / `gh334-r1-after.png`: before, card reads 6 and no panel above it; after, panel drawn with the pointer on the pencil and the "Edit Counter" tooltip.
- 2026-12-25 dispatcher: base moved, #353 landed, dse develop `e612bbf1`. Baselines there: jest 15971 / 2 skipped, e2e 1038/1045, lifecycle 65/65. r2 keeps reviewing `f625d935` on the old base (the diff is unrelated: migration code); r3 rebases and runs the whole battery on the rebased head. Nothing measured on `9117187e` counts for land-ready.
- 2026-12-25 r2 (review of `f625d935`) verdict FIX FIRST: 0 HIGH, 2 MEDIUM, 4 LOW, 4 INFO; returned inline, findings verbatim in `gh334-r3-brief-fix-and-gates.md`. Evidence `gh334-r2-*`.
- Rulings: M1, M2, L1, L2, L3, L4 and the `[data-dse-element]:hover` default: FIX in r3. L3 also covers #332's hold (same helper).
  - I1 (the carry's embed scope branch is never reached in Live Preview): DROP, harmless, same rule as its two sibling modules.
  - I2 (identical twins: `+` on the first while the pointer rests on the SECOND twin's pencil still loses the panel): DROP, outside D3; name it on the issue.
  - I3 (an outside edit 20-200 ms after the own write loses the panel): DROP, D3 as ruled; name it on the issue. I4: correct behaviour.
- Order: r3 fixes + rebase + short gates, then r4 scoped re-review by a FRESH reviewer (r2 wrote the prototype of the fix), then the full battery on the reviewed head.
- 2026-12-25 r3 DONE: `9431694e` (product, jest, changelog) + `af109ecb` (harness, docs) on `e612bbf1`; old tip `gh334-r1-tip`. M1 9/12 and 8/8 lost -> 0/12 and 0/8; M2 gone; popout Reading view and popout hover preview now keep the panel. jest 15996 / 2 skipped, G-S83 5/5, part 5 7/7. Report `gh334-r3-fix.md`.
- r4 (fresh reviewer) dispatched on the r1-tip..head delta.
- Drafted `gh334-r5-brief-battery.md` and `gh334-closing-comment.md` (shas to fill in after landing).
- 2026-12-25 r4 (fresh reviewer, head `af109ecb`) verdict LAND: 0 HIGH, 0 MEDIUM, 2 LOW, 2 INFO. Evidence `gh334-r4-*`.
- Rulings: LOW-1 (a jest case for a hold that ended) and LOW-2 (popout sentence in the changelog): FIX in r5, before the battery. INFO-1 (with the experimental switch off, the default, there is no Edit pencil): FIX the bullet's wording, it speaks of the panel's buttons. INFO-2 (pointer leaves the window before the new panel exists, then comes back): DROP, D4. jest "worker process has failed to exit gracefully": DROP, develop prints it too (1 of 2 runs) and it is in 26 of 53 older logs.
- The r5 delta is one test and changelog text, no product code: the owner reads it, no further re-review.
- 2026-12-25 r5 (r1 implementer resumed: two small fixes, full battery) dispatched. `gh334-landing-text.md` written.
- 2026-12-25 r5 DONE: head `bc8497dd` (`78310ef0` product + jest + changelog, `bc8497dd` harness + docs) on `e612bbf1`. src/ and CSS byte-identical to the reviewed `af109ecb`. Battery on that head: tsc clean, lint 0/1, lint:review 0/42, jest 15997 / 2 skipped, lifecycle 65/65, e2e 1038/1045 0 failed 564/564, shots 656, freeze 320/320, parity 0/0/24. Owner read the delta and checked the summary lines in the logs. LAND-READY, reported to the dispatcher.
- 2026-12-25 LANDED (dispatcher): dse develop `bc8497dd`, workspace main `bab3a201`. Closing comment posted, #334 closed. Plugin CI run 51752196194 was in progress at that moment (dispatcher watches).
- 2026-12-25 paste-ready dse-verify text for the dispatcher: `gh334-dse-verify-paste.md` (also corrects footgun (13), which said Live Preview is not covered).
