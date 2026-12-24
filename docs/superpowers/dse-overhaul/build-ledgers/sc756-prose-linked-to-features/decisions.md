# SC-756 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc756-prose-linked-to-features (branch sc756-prose-linked-to-features)
Base: steel-etl main 941f3e9, superproject main f7d83074 (2026-12-24)

## Ticket text (2026-12-24, filed from SC-418; no comments)
"In `steel-etl/input/heroes/Draw Steel Heroes.md`, some everyday phrases link to a class feature or ability that happens to
have the same name. The link should be removed, or pointed at the right rule." Eight example phrases (10 links). "This list
only covers links that cross from one class to another, or from a general chapter to a class. Links inside a class's own
chapter have not been checked."

## Session note from Scott (2026-12-24, via dispatcher)
At work, can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy. Any push to v2 main auto-deploys the site: flag any v2 change in the land-ready report.

## Findings (owner, 2026-12-24)
- The owner read every link to a feature.* code in the Heroes book: 1,396, of which 471 class/ancestry/kit features in prose,
  606 in tables, 319 to common maneuvers and actions. Beastheart, Summoner and Monsters: feature links read, none at fault.
- 27 links are ordinary prose. 1 ("kit bonuses", 10853) opens the Boren kit's bonuses where the general Kits chapter is meant.
- 13 "Growing Ferocity" links open the Boren stormwight kit's table where the Fury's own feature, or another kit's table, is
  meant. The right codes all exist: feature.fury.level-1/growing-ferocity and feature.fury.<kit>/growing-ferocity.

## Owner rulings (2026-12-24)
- R1 Unlink the 27 + 1 links listed in sc756-brief-r1.md. The words stay, only the link goes.
- R2 Re-point the 13 Growing Ferocity links as listed there.
- R3 A link stays when the words name the feature, also in lower case: "your judgment", "null field", "guest star",
  "protective circle", "primordial storm", "shadow colleges", "tactical doctrine", epic resources in their own feature.
  "charge into battle, defend yourself, or make a free strike" (21943) stays: it lists the main actions that follow.
- R4 A feature's own flavor line does not link to itself when the words are plain English (avatar, wall of ice,
  choreography, jam session).
- R5 Hard invariant: the book with links stripped is byte-identical. No code is added, removed or renamed.
- R6 No lint test: whether words are prose is a judgment, not a pattern. The rule goes into linking-guide.md instead.
- R7 Scope is links to feature.* codes. The same fault for complications, titles, careers, kits and perks -> SC-760
  (out of scope, see Follow-ups).
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Follow-ups
- Same fault for complication/title/career/kit/perk links -> SC-760 (Backlog, 2026-12-24).

## Round 1 (2026-12-24)
- Ticket set to Awaiting. Implementer dispatched on sc756-brief-r1.md. Review brief ready: sc756-brief-review.md.
- Implementer done: steel-etl d35a2608 (book), a20f824e (guide); superproject 5c2502f8. 28 removed, 13 re-pointed, R5 holds, registry identical (3,109), 8/8 tests, 0 WARN.
- Reviewer (Opus) dispatched on sc756-brief-review.md.
- Implementer follow-up verified by owner (8 dashes on all four stormwight kit pages, book has the values) -> SC-761 (Backlog), out of scope.
- Owner read the docs diff: guide part, CHANGELOG bullet, scc-log entry are fine. Land-ready comment drafted: sc756-comment-landready.md.

## Review r1 (2026-12-24, inline return): LAND, 2 Low, 1 Nit
Reviewer swept 443 prose links, 266 common ones and the table rows before reading the diff; agrees with all 28 + 13.
- L1 (guide's key test contradicts links R3 keeps) -> FOLD.
- L2 (13764, first "tactical doctrine" is the general military term) -> FOLD, unlink the first only. R3 is AMENDED: "tactical
  doctrine" stays except here. New total: 29 removed, 13 re-pointed.
- Nit (scc-log "27 ordinary prose") -> FOLD: "ordinary prose or an unrelated name", 28.
- Links to rule.* codes have the same fault ("almost supernatural speed") -> added to SC-760.

## Fix round (2026-12-24)
- Done: steel-etl 059f8e1, 01c7be5; superproject 696ffc41. 29 removed, 13 re-pointed, 8/8 tests, 0 WARN, registry 3,109.
- Delta (one link, one guide sentence, log counts, all as the reviewer prescribed) checked by the owner with an own strip
  script; no second reviewer round.
- Ticket comment posted; state stays Awaiting until landing.

LAND-READY 2026-12-24 at steel-etl 01c7be5 (4 commits on main 941f3e9, fast-forward) and superproject 696ffc41 (2 commits on
main f7d83074, fast-forward). steel-etl pointer bump left for landing. No v2 commit; v2 origin/main has moved to b890d08a2a
since the branch was cut (86f1b88990), so the landing must not move the v2 pointer back.
