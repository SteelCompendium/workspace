# SC-777 decisions ledger

Ticket: on `Read/summoner/other-summoners/`, `## Advancement Features` (once) and `## Summons` (five times) show as plain text. It asks whether the chapter should show these sections with real headings, or only the stat block, as the book does.

Worktree `/home/scott/code/steelCompendium/worktrees/sc777-other-summoners-heading-markup`, branch `sc777-other-summoners-heading-markup` in every repo. Bases: steel-etl 13c65d5, workspace 687bae91.

## Scott

- 2026-12-24 (via the dispatcher's launch message): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site, so a hand-authored v2 change is saved as a patch in this folder and held for him.
- No comments on the ticket as of 2026-12-24.

## Facts (owner, measured on the SC-346 build of 13c65d5: `/tmp/claude-1000/s/281410877227/scratchpad/sc346-r2-impl/tip`)

- `Build` runs `augmentRivalSummonerPages` and `augmentSummonerRetainerPages` before `embedItemCards`, so what they add to a Browse page is copied into every page that embeds its card. The markdown headings land inside the raw HTML `<address>` wrapper and are not rendered.
- `Read/summoner/other-summoners.md` is the only page that embeds these cards. It has 1 `## Advancement Features`, 5 `## Summons` (Devil Detective and four Rival Summoners) and 17 "Summoned by" lines on the minions.
- The added sections repeat the chapter: the full advancement features and the full stat block of every minion follow directly below each summoner.
- Three other passes already run after embedding so that their additions stay on the entry's own page: `augmentClassOwnedBackLinks`, `augmentActionAbilityPages` (SC-179) and the malice bands.

## Owner rulings

- R1: the chapter shows only the stat block, as the book does. Read is the book-faithful section, and the previews repeat what follows directly below.
- R2: do it by moving both passes after `embedItemCards`, as the other three passes do. The "Summoned by" lines therefore also leave the chapter. The companions' and fixtures' back-links are kept out of container pages the same way, and in the chapter each minion already sits under its summoner.
- R3: the Browse pages keep their sections and back-links, byte for byte.
- R4: `TestBuild_EmbeddedCardsSeeSummonerRetainerAugments` pins the old behavior and is replaced by its opposite. With no leaf-changing pass left before embedding, the second leaf-card walk has no purpose; drop it if the output is byte-identical without it.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc777-r1-implementer-brief.md.
- 2026-12-24: round 1 done: steel-etl 4795fde on 13c65d5, superproject 999882ae. The author reports: only the Other Summoners page changes (docs, html), search index and data identical, gates pass, bench 98.4%.
- R5: with the second walk gone, a pass moved back between the index and embedding cannot reach the chapter, so the new test rightly passes there. It fails when a pass runs before the index, and when the walk returns along with the old order. ACCEPTED; brief item 3 asked for more than the design needs.
- Follow-up, "Summoned by" above the card on Gorrre, Razor and Violent: DROPPED. `steel-statblock.css` handles that placement on purpose, and no duplicate title shows.
- Follow-up, 9 files not gofmt-clean at the base: DROPPED, untouched by this change.
- Review dispatched (Opus), brief sc777-r1-reviewer-brief.md.
- 2026-12-24: review returned inline: LAND. It rebuilt base and branch itself: only the Other Summoners page differs, all gates pass, bench 98.4%. Every pass order that brings the bug back fails the new test, so R5 holds.

## Rulings on the review findings (2026-12-24)

- LOW-1, `generateIndexPages` can rewrite a group landing after the index is taken: DROPPED. No landing page is a card, and the comment already says a copy shows its leaf as it reads at the index.
- LOW-2, one overlong comment line: DROPPED, cosmetic.
- INFO-1, two wrong attributions in `steel-statblock.css` comments: DROPPED, no reader or behavior is affected and it would need a v2 push.
- INFO-3, "Rival Summoner · Echelon N" where the book prints "Humanoid": DROPPED, the site's header for every rival, not this ticket.
- LAND-READY: steel-etl 4795fde on 13c65d5, superproject 999882ae on 687bae91. No v2 patch. Workspace main has moved on and bumps draw-steel-elements, so the landing must not revert that pin. Comment sc777-comment-1.md. State stays Awaiting until landing.
