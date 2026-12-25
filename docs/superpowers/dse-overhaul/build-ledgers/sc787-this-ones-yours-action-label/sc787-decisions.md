# SC-787 decisions ledger

Ticket: the Beastheart ability This One's Yours is a free triggered action, but where its card sits inside a larger page the card says "Main Action". Three pages show it: the Beastheart class page, the page of the level 2 feature of the same name, and the class chapter under Books. Expected: "Free Triggered Action", as on the ability's own page. Follow-up from SC-782, whose reviewer suggested the fix.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc787-this-ones-yours-action-label`, branch `sc787-this-ones-yours-action-label` in every submodule. Bases: steel-etl 4731c3a, workspace e6334c43, v2 86f1b88990.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code at the bases)

- A nested ability card is drawn from the container page's Markdown. `RenderSubtree` (`steel-etl/internal/content/render_subtree.go`) writes that Markdown and puts facts the body lacks on the heading as attributes: `data-scc`, `data-cost`, `data-subclass`. `parseTraitTree` (`internal/site/trait_cards.go`) reads them back, and `synthAbilityFM` makes frontmatter from them. The action type is not among them, so `renderAbilityCard` can only take it from the ability's table.
- This One's Yours is the only one of the 73 Beastheart abilities without a table (SC-782's reviewer: the only one of 621 in all books). With no table and no annotation, `actionInfo` returns "Main Action".
- `singleGrantPhrase` reads the action from the table too, so the feature's card says "Grants the This One's Yours ability" where others say, for example, "Grants the X maneuver".
- `@action` stands on three abilities, all Beastheart: This One's Yours (line 1534), Death and Violence (1724), For the Pack! (2371). The other two also have a table, and it agrees with the annotation.
- On an ability's own page the annotation wins over the table (`internal/content/ability.go` line 47, `ability_cards.go` line 219).

## Owner rulings

- R1: follow the reviewer's suggestion. `RenderSubtree` writes `@action` as `data-action-type="…"` on the heading, as it does `data-subclass`; `synthAbilityFM` and `singleGrantPhrase` use it. The annotation wins over the table, as on the ability's own page.
- R2: the attribute is written for every `@action`, not only where the table is missing. So the headings of the three abilities gain an attribute in the `md-linked` data files. That is the only data change. (Scott may veto.)
- R3: the default in `actionInfo` ("Main Action" when nothing is known) stays.
- R4: no change to the source book, and no v2 change expected.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc787-r1-implementer-brief.md.
- SC-791 is in progress in steel-etl at the same time (search highlighting). Whichever lands second rebases; CHANGELOG.md is the likely conflict.
- 2026-12-24: round 1 done, steel-etl 6cc440b on 4731c3a, superproject 37607522 on e6334c43. The author reports: all gates pass; in the data 18 headings in 10 `md-linked` files gain the attribute and nothing else changes; on the site 7 files change, all as expected; nested card labels that differ from the ability's own page went from 3 to 0 (1,872 compared). Owner read the diff and looked at the feature page at 1440 and 390 px: the card says "Free Triggered Action".
- Independent review dispatched on this tip, brief sc787-r1-reviewer-brief.md. Superproject origin/main moved to 98da2973 (plugin work, no shared files); the dispatcher's landing merges it.

## Rulings on the round 1 follow-ups

- R5: "Copy as Markdown" puts heading attributes in the copied text, on 243 pages. Older fault. FILED as SC-792 (Backlog, related).
- R6: on a phone, the text beside "Spend 1 Ferocity" is squeezed. Already SC-784. DROPPED here.
- R7: the flavor text of This One's Yours is not in italics, so the card shows it as rules text. Already in SC-780 (check against the printed book). DROPPED here.

## Review of round 1 (2026-12-24)

Independent review of 6cc440b / 37607522: LAND, no findings in the change. The reviewer built base and tip itself: only the expected differences; all gates pass; each part of the fix, taken out, makes a new test fail. It returned its report as a message, so there is no report file.

- R8 (older fault, reviewer's O1): 139 nested cards lack a badge that the ability's own page has: 132 Beastheart cards (44 abilities) lack the Ferocity cost, and 7 cards of Shadowmeld and Feral Strike lack "Signature". Owner confirmed Rain of Fire in the reviewer's build. FILED as SC-793 (Backlog, Medium, related). Not folded in: it changes many more pages and data files than this ticket, and needs its own comparison.
- The owner rebased the superproject onto 98da2973 (no conflict, no shared files) and moved the worktree's draw-steel-elements to its pin 9117187e. steel-etl is unchanged, so the gates stand.
- LAND-READY: steel-etl 6cc440b on 4731c3a, superproject ba78a1e1 on 98da2973. No v2 change. Ticket comment: sc787-comment-1.md.
- 2026-12-24: comment posted on the ticket.
