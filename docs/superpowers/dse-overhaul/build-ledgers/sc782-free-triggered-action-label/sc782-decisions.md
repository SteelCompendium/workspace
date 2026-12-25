# SC-782 decisions ledger

Ticket: on the ability list pages, the card of a free triggered action says "Triggered Action", while the ability's own page says "Free Triggered Action". The difference matters in play: a free triggered action does not use up the character's one triggered action per round. Example: Browse > Features > Abilities > Beastheart > Level 9, For the Pack!. The ticket says the filter that groups both kinds under "Triggered" can stay, and that free maneuvers may have the same fault, not checked. Follow-up from SC-776.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc782-free-triggered-action-label`, branch `sc782-free-triggered-action-label` in every submodule. Bases: steel-etl 74bea46, workspace 83ad7b1f, v2 86f1b88990.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; v2 changes are saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code at the bases)

- The list card is drawn twice. `renderAbilityPrev` in `steel-etl/internal/site/feature_index.go` writes the cards on the list pages. `abilityCard` in `v2/docs/javascripts/steel-feature-browser.js` draws the same card in Search & Filter on the Features page, from JSON that steel-etl writes (`browseItem`). Both look the label up by filter group, so both have the fault.
- `actionInfo` in `ability_cards.go` labels the ability page. It has a case for free triggered actions and none for free maneuvers, so a free maneuver says "Maneuver" on its own page as well.
- `singleGrantPhrase` in `trait_cards.go` uses the same `actionInfo` label for "Grants the X maneuver" on trait cards.
- Stat block cards and pages print the book's usage text itself, so they do not have the fault.
- In the last generated site (main checkout, before SC-776): 18 abilities are free triggered actions and 4 are free maneuvers (Distraction Tactics, Blitz Tactics, Time Bomb, Make Peace With Your God!).
- "Free maneuver" is a defined rule term in Heroes: "A maneuver that doesn't count against the one maneuver per turn a creature can take."

## Owner rulings

- R1: the card's label comes from `actionInfo`, the same function that labels the ability page, so the two cannot disagree again. The filter group (`action`), the accent color and the glyph stay as they are.
- R2: free maneuvers are in scope, on the ability page too: "Free Maneuver". It is the same fault with the same effect in play. (Scott may veto.)
- R3: the JSON gets one new optional field, `action_label`, written only when the label differs from its filter group's label. The browser script shows `action_label` when present and the group label otherwise, so either side can go live first.
- R4: the filter chips on the Features page keep their labels ("Triggered Action", "Maneuver") and still select both kinds, as the ticket allows.
- R5: the v2 script change is not committed in v2. It is saved as `sc782-v2.patch` in this folder. Until it is applied, Search & Filter on the Features page keeps the old labels; the CHANGELOG bullet must not claim otherwise.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc782-r1-implementer-brief.md.
- 2026-12-24 (dispatcher): SC-781 landed. New bases: steel-etl ad20ef7, workspace 3bf8f973. It changes `cards.go` (keyword tags on treasure cards) and CHANGELOG.md, no file of this ticket's code.
- R6 (replaces the bases at the top): round 1 rebases onto ad20ef7 and 3bf8f973. The base build for the comparison is ad20ef7, and the gates run on the rebased tip. The review uses the same bases.
- 2026-12-24 (dispatcher): SC-779 landed. New bases: steel-etl 88c43e9, workspace 100b0db4. It changes the stat block files (`statblock_card.go`, `statblock_page.go`, a test) and `docs/site-builder.md`, and no file this ticket's commit changes.
- R7 (replaces the bases in R6): the tip rebases onto 88c43e9 and 100b0db4, and the gates run again there. The implementer was nearly done on ad20ef7 (tip 020f68e), so its output comparison and screenshots from that base stand; they are not repeated. The reviewer builds base and tip itself at 88c43e9, which covers the comparison on the final base.
- 2026-12-24: round 1 done, steel-etl 251848c on 88c43e9, superproject e6e7d8b3 on 100b0db4, v2 change in sc782-v2.patch (applies to the pin 86f1b88990 and to v2 main b890d08a2a). The author reports all gates pass, 0 label mismatches on 621 ability pages (36 before), and no output change beyond the labels and one grant phrase. Independent review dispatched on this tip, brief sc782-r1-reviewer-brief.md.

## Rulings after round 1

- R8: the longer label narrows the name on wide screens. 14 of the 22 cards gain a line at 1440 px, and Coordinated Execution breaks as "COORDINA / TED / EXECUTIO / N" (it already broke mid-word before). ACCEPTED here: the ticket asks for this label, nothing overlaps, and the cure is a layout choice in a v2 stylesheet that other cards share. FILED as SC-786 (Backlog, related to this ticket and SC-763). Tell Scott on the ticket. The old header layout of the Search & Filter cards goes in the same ticket.
- R9: `boldNums` breaks cards on the Summoner Level 1 and Level 3 lists. Older fault, confirmed by the owner in the base build's output and the author's base screenshot. FILED as SC-785 (Backlog, High, related): the Level 3 page is unusable today.

## Rulings on the review findings (2026-12-24)

Independent review of 251848c / e6e7d8b3 and the patch: verdict fix first, for a source annotation and the CHANGELOG. The Go code and the patch need no change. The reviewer built base and tip at 88c43e9: 0 data files differ, 32 site files differ, all as expected.

- R10 (F1): This One's Yours (Beastheart source line 1534) is annotated `@action: Triggered Action`, but the book calls it a "free triggered action" at 1532 and 1543 (owner checked). It is the 19th free triggered action, and wrong on its own page too. FIX in round 2: the annotation becomes `Free Triggered Action`. The data files for this ability change with it, which is correct.
- R11 (F2): the same ability says "Main Action" where its card is nested in another page. Another cause, in the content package. FILED as SC-787 (Backlog, related).
- R12 (F3): the CHANGELOG bullet gets one sentence saying that the cards in Search & Filter keep the old labels for now. Whoever applies sc782-v2.patch removes it. FIX in round 2.
- R13 (F4): the action type test also compares the glyph, since R1 says it must not move. FIX in round 2.
- Round 2 goes to the implementer. The owner checks the delta: one annotation, one test column, one CHANGELOG bullet; the reviewer already built and tested the annotation change.

## Round 2

- 2026-12-24: done, steel-etl 222024e on 88c43e9, superproject c6520d1c on 100b0db4. Against 251848c: 16 data files and 4 site pages change, all This One's Yours or its parent feature. Owner checked the delta, the commit messages and the trees. Gates pass on 222024e.
- LAND-READY: steel-etl 222024e, superproject c6520d1c. Held v2 patch: sc782-v2.patch (applies to 86f1b88990 and b890d08a2a). When it is applied, remove the last sentence of the CHANGELOG bullet (R12). Ticket comment posted: sc782-comment-1.md.
