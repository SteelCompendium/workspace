# SC-793 decisions ledger

Ticket: where a Beastheart ability's card sits inside a larger page, it lacks the Ferocity cost that the ability's own page shows. Rain of Fire says "5 Ferocity" on its own page and nothing on the class page. It affects 44 abilities on three pages each (the class page, the page of the feature that grants them, the class chapter under Books): 132 cards. Two signature abilities lack the "Signature" badge in the same way: Shadowmeld (Polder), 4 cards (the Polder page, the Polder Traits page, the Shadowmeld trait's page, the Ancestries chapter), and Feral Strike (Beastheart), 3 cards (the class page, the Heart of the Beast page, the class chapter). Expected: the same badge as on the ability's own page. Found by the reviewer of SC-787; older than that change.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc793-nested-card-cost-signature`, branch `sc793-nested-card-cost-signature` in every submodule. Bases: steel-etl 6cc440b, workspace 55808dbf, v2 86f1b88990.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code at the bases)

- A nested card is drawn from the container page's Markdown. `RenderSubtree` (`steel-etl/internal/content/render_subtree.go`) puts facts on the child's heading as attributes; `parseTraitTree` and `synthAbilityFM` (`internal/site/trait_cards.go`) read them back.
- `RenderSubtree` writes `data-cost` only from the heading text ("(5 Wrath)"). An ability's own page (`internal/content/ability.go`) and a feature's own page (`internal/content/feature.go`) use `@cost` first and the heading text second.
- `@cost` stands on 361 lines of the Heroes book and 44 of the Beastheart book. Only the Beastheart book has it without the cost in the heading.
- `@subtype` values: signature (100), triggered (45), free-strike (2). None reaches the heading. `renderTraitBody` guesses: if the text above the cards contains the word "signature", every card in that group with no cost says "Signature" (`signatureHint`).
- SC-787's reviewer compared 1,872 nested cards with the abilities' own pages; 8 more have no own page. The 139 cards above were the only ones whose badge differed.
- The books' text calls neither Shadowmeld nor Feral Strike a signature ability: Shadowmeld is the ability of the "Signature Trait: Shadowmeld", and Feral Strike follows Heart of the Beast with no such wording. The badge on their own pages comes from `@subtype: signature` in our source.

## Owner rulings

- R1: `data-cost` is written from `@cost` first, the heading text second, on every child heading. Ability, feature and heading use one shared function, so they cannot drift apart again.
- R2: `RenderSubtree` writes every `@subtype` as `data-subtype="…"`, as SC-787 does for the action type. The nested card reads it. Abilities with other values (triggered, free-strike) gain the attribute too, though no card reads it: the heading states what the annotation states. The new attributes appear in the `md-linked` data files. That is the only data change. (Scott may veto.)
- R3: the guess from the text above the cards goes away if the attribute makes it redundant, that is, if no card on the site loses a badge without it. If a card does lose one, keep the guess and report the card.
- R4: no change to the source books, so Shadowmeld and Feral Strike get "Signature", as on their own pages. No v2 change expected.
- R5: out of scope, already filed: SC-792 ("Copy as Markdown" copies the heading attributes), SC-784 (on a phone, the text beside a "Spend" cost is squeezed).

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc793-r1-implementer-brief.md.
- SC-791 is in progress in steel-etl at the same time (search highlighting). Whichever lands second rebases; CHANGELOG.md is the likely conflict.
- 2026-12-24: round 1 done, steel-etl 4a529a4 on 6cc440b, superproject 4b7375f0 on 55808dbf. The author reports: all gates pass; 139 badge mismatches at the base, 0 after (1,872 nested cards compared); the guess is removed and no card changed because of it; data: 1,120 heading lines in 230 md-linked files gain an attribute, nothing else. Independent review dispatched on this tip, brief sc793-r1-reviewer-brief.md.

## Rulings on the round 1 follow-ups

- R6: whether Shadowmeld and Feral Strike are signature abilities at all needs the printed books. FILED as SC-794 (Backlog, related).
- R7: at 390 px, "All of You Versus All of Me" breaks in the middle of "Versus" on the class page. Older fault, not caused by the badge. Added to SC-763 (the same fault on the kit index tiles).
- R8: two untouched test files are not gofmt-clean. DROPPED: no effect on anything.
- R9: SC-792's extra attributes in the copied text: already covered by SC-792, whose fix removes them all. DROPPED here.

## Review of round 1 (2026-12-24)

Independent review of 4a529a4 / 4b7375f0: LAND. Its own comparison: 1,888 nested cards, 139 mismatches at the base, 0 at the tip. Every output difference is an added attribute or badge. It returned its report as a message, so there is no report file.

- R10: no test covers `@cost` on a feature that is not an ability (older gap; no source book has one). DROPPED: the shared function is tested through abilities and headings.
- R11: one comment line in embed_cards.go is longer than its neighbors. DROPPED.
- Owner looked at the four screenshots: the badges are right and nothing overlaps.
- Superproject rebased onto 55e6b33b (docs only, no shared files). steel-etl is unchanged, so the gates stand.
- LAND-READY: steel-etl 4a529a4 on 6cc440b, superproject da433786 on 55e6b33b. No v2 change. Ticket comment: sc793-comment-1.md.
