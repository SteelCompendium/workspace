# SC-760 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc760-prose-linked-other-types (branch sc760-prose-linked-other-types)
Base: steel-etl main 01c7be5, superproject main 76e1d315 (2026-12-24)

## Ticket text (2026-12-24, filed from SC-756; no comments)
"In `steel-etl/input/heroes/Draw Steel Heroes.md`, everyday words also link to a complication, title, career, kit or perk of
the same name. The link should be removed, or pointed at the right rule." 13 example groups, plus: "Links to rules have it too:
'parry with almost supernatural speed' links 'speed' to the Speed rule (14527). This is not a full list. Links to rules,
classes, ancestries, skills, conditions and movement types have not been checked for this fault."

## Session note from Scott (2026-12-24, via dispatcher)
At work, can answer few design questions: the owner makes the call wherever the ticket and project conventions allow.
Never deploy. Any push to v2 main auto-deploys the site: flag any v2 change in the land-ready report.

## Findings (owner, 2026-12-24)
- Read in full: every prose and table link to complications, titles, careers, kits, perks, cultures, negotiation traits and
  gods; every lower-case class link. Skills, conditions, movement and rules (about 14,000 links): read after filtering out fixed
  game phrasings ("push 3", "a -1 bonus to", "at the start of your turn"); flavor lines and fiction read without that filter.
- Result: sc760-changes.tsv (252 links: 239 removed, 13 re-pointed), one row per link with context.
- "Animal form" outside its complication: Elementalist means Disciple of the Green, Fury means the stormwight feature "Aspect
  Benefits and Animal Form". Both codes exist.
- Table cells "Saint's Vigilance" (5240) and "Saint's Tempest" (6897) link only "Saint", to the saint rule. Both features exist.
- Beastheart, Summoner and Monsters: probed for the same patterns, nothing at fault.

## Owner rulings (2026-12-24)
- R1 Scope is every link type in the Heroes book except feature.* (done in SC-756). One pass, not a ticket per type.
- R2 Remove a link when the words are ordinary English and the page it opens is about something else: "turn invisible",
  "vines burst forth", "lightning speed", "no interest in", "followers of Cavall", "victory over evil".
- R3 Keep a link when the words name the thing, also in lower case and on the thing's own page: "your familiar", "host body",
  "your rival", "antihero token", "noble rank", a career's own questions ("how did you become an aristocrat?"). For this reason
  "royal ward" (20362, a ticket example) stays: it is the Ward complication's own ward.
- R4 Keep a link when the word has its rule meaning in a flavor line: "you teleport the target", "you project an aura".
- R5 Travel speeds and city sizes are not the Speed and Size rules: removed. In doubt, the link stays ("the party's speed",
  "an interest in negotiating", "strengthening your followers' morale").
- R6 Hard invariant: the book with links stripped is byte-identical. No code is added, removed or renamed.
- R7 No lint test: whether words are prose is a judgment, not a pattern (as SC-756 R6). The rule goes into linking-guide.md.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Round 1 (2026-12-24)
- Ticket set to Awaiting. Implementer dispatched on sc760-brief-r1.md.
- Implementer done: steel-etl 25def94 (book), 9ac312b (guide); superproject 2b504313. 239 removed, 13 re-pointed, R6 holds, registry identical (3,109), 8/8 tests, 0 WARN, no non-link field changed.
- Implementer doubts: 26928 "peace bringer" -> stays removed (ticket example, plain-English flavor line). 2668 "Prone heroes" and 8044 "manipulate speed" -> decide after the reviewer's own sweep.
- Reviewer (Opus) dispatched on sc760-brief-review.md.
- Dispatcher (2026-12-24, during review): steel-etl main moved 01c7be5 -> 9d8e18d (SC-759: unified output writer), workspace main past 94c63616. Rebase onto 9d8e18d before land-ready. Done after the review returns, so the tree does not move under the reviewer; gates and output comparison are re-run on the rebased branch.

## Review r1 (2026-12-24, inline return): FIX FIRST, 1 Major, 3 Minor, 4 Nit
Mechanics sound (R6, registry, output, gates re-proven independently). The sweep missed 27 plain-English links.
- M1 (27 links: "dying to see", "the Iron Saint", "a test"/"Test passed", "tests the mettle", "opposed at every turn", ...) -> FOLD.
- m1 (glossary "Artisan" 135 and "Sage" 473 are followers, not careers) -> FOLD, re-point to rule.general/follower-types.
- m2/m3 (CHANGELOG claim, log counts) -> FOLD. n1 (1257, 22277 objective; 5658 implement) -> FOLD, remove. n4 (guide: add "classes") -> FOLD.
- n2 -> 2668 "Prone heroes" restored: the word has its rule meaning (R4). 8044 "speed" and 26928 "peace bringer" stay removed.
- Left as is under R3 to R5: 14527/11926 supernatural, 22255 and 22786 interest, 17858 shining armor, 3936 farmer, 26400, 26702.
- Follow-up "links that also cover a neighbouring word (knocked prone, 22)" -> DROP: they open the right page, no reader harm.
- New total: 268 removed, 15 re-pointed (283 rows). sc760-changes.tsv is regenerated against the base book; the round-1 list is
  kept as sc760-changes-r1.tsv.
- Fix and rebase go together in round 2 (sc760-brief-r2-rebase.md).

## Round 2 (2026-12-24)
- Done: steel-etl 1101c28 on 9d8e18d (4 commits), superproject 909ae2f2 on eff629f7 (2 commits). 268 removed, 15 re-pointed,
  8/8 tests, 0 WARN, registry 3,109, file sets identical (48,219).
- Scoped re-review of the delta sent to the reviewer.
- Scoped re-review: LAND, no findings. Ticket comment posted; state stays Awaiting until landing.

LAND-READY 2026-12-24 at steel-etl 1101c28 (4 commits on main 9d8e18d, fast-forward) and superproject 909ae2f2 (2 commits on main
eff629f7, fast-forward). steel-etl pointer bump left for landing. No v2 commit; v2 origin/main is b890d08a2a while the
workspace pin is 86f1b88990, so the landing must not push or move v2 back.
