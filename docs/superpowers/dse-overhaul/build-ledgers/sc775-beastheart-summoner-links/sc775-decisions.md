# SC-775 decisions ledger

Ticket: project labels, Heroes chapters and an ability named without links in the Beastheart and Summoner books. Follow-up from SC-774. Worktree `/home/scott/code/steelCompendium/worktrees/sc775-beastheart-summoner-links`, branch `sc775-beastheart-summoner-links` in every submodule. Bases: steel-etl 3134af8, workspace 61fedcea.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site, so flag any v2 change.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the sources at 3134af8)

- 27 treasures carry the four project labels as plain text: 14 in Beastheart (2476 to 2734), 13 in Summoner (3187 to 3457).
- Heroes links them as `**[Item Prerequisite](…):**`, `**[Project Source](…):**`, `**[Project Roll](…) [Characteristic](…):**`, and leaves `**Project Goal:**` plain.
- The characteristics after "Project Roll Characteristic:" are links in Heroes and Summoner, and plain in all 14 Beastheart treasures.
- "See Perks in Draw Steel: Heroes" is in Summoner five times. The ticket lists four and misses line 3159.
- Summoner names two more sections of other books without a link: "Follower Types under Attract Followers in Draw Steel: Heroes" (2549) and "the Minions section of Draw Steel: Monsters" (4225).
- Beastheart names one Heroes chapter (Kits, 1247) and one Heroes class ability (1015). Neither book names any other Heroes class outside a link.
- Summoner has no Perks chapter and Beastheart has no Kits chapter, so after SC-774's site fix both links should open the Heroes chapter (first in `source_dirs`). To be checked on the built site.

## Owner rulings

- R1: link the three labels in all 27 treasures exactly as Heroes does (four links per treasure). "Project Goal" stays plain.
- R2: link the Beastheart roll characteristics (Might, Agility, Reason, Intuition, Presence) in the same 14 lines, as Heroes and Summoner do.
- R3: "Perks" in all five Summoner lines links to `chapter/perks`, "Kits" at Beastheart 1247 to `chapter/kits`. Only the name is linked; "chapter" stays plain.
- R4: Beastheart 1015: "talent's" links to `class/talent`, "Applied Chronometrics" to `feature.ability.talent.level-2/applied-chronometrics`; "ability" stays plain.
- R5: Summoner 2549: "Follower Types" to `rule.general/follower-types`, "Attract Followers" to `rule.general/follower`. Summoner 4225: ~~"Minions" to `mcdm.monsters.v1/rule.organization/minion`~~ superseded by R10.
- R6: out of scope, filed as SC-776 (Backlog): the rest of the Beastheart text, which never had a full linking pass (340 links in 2,837 lines).
- R7: out of scope, already SC-342 (Backlog): Beastheart 2476 has three fields run together on one line. Link the labels in it, but do not split the line.
- Expected total: 154 links, Beastheart 94 (56 labels, 35 characteristics, 3 others) and Summoner 60 (52 labels, 8 others).

## Progress

- 2026-12-24: ticket to Awaiting, worktree created. Round 1 dispatched (implementer), brief sc775-r1-implementer-brief.md.
- 2026-12-24: round 1 done, steel-etl 08f6e99 on 3134af8, superproject be4dd434 on 61fedcea. 154 links as expected, gates pass. The author stopped on a side effect: with the labels linked, the treasure index cards of both books lose their "Prerequisite" and "Source" lines (47 lines on 27 cards). `treasureCard` (`steel-etl/internal/site/cards.go`) finds those labels only when they are plain. All 97 Heroes treasure cards already lack both lines for the same reason.

## Ruling after round 1

- R8: fix it in this ticket. `treasureCard` reads `item_prerequisite` and `project_source` from the frontmatter first, then from the body with `bodyLabeledLineLoose`, with a test. This also gives the Heroes cards the two lines, which the code always meant to show, and stops Precious Collar's card from running three fields together. Owner checked the frontmatter: all 27 values of the two books are clean. The three artifacts have no project fields and get no lines.
- R9: the CHANGELOG gets its own bullet for the Heroes cards, since that is a visible change beyond the links.

## Round 2

- 2026-12-24: done. steel-etl 3ee9b3b on 3134af8 (08f6e99 links, 3ee9b3b card fix), superproject f288c4df on 61fedcea. The author reports all gates pass.
- Correction to the round 1 note and R8: Heroes has 100 treasure cards, not 97. The 97 with project fields gain both lines; the 3 artifacts have none. Seven Beastheart cards, not only Precious Collar, ran fields together, and Horned Champion showed neither line.
- Independent review dispatched on this tip, brief sc775-r1-reviewer-brief.md.

## Rulings on the review findings (2026-12-24)

Independent review of 3ee9b3b / f288c4df: verdict land, no blocker (returned inline). The reviewer built base and tip itself; all 127 treasure cards match the book, all 321 added site links open the right page, all gates pass.

- R10 (Low 1): Summoner 4225, "Minions" links to `mcdm.monsters.v1/chapter/monster-basics`. The sentence sends the reader to the "Using Minions" rules, which are on that page; the glossary entry only points on to them. FIX NOW.
- R11 (Low 2): Summoner 495, "elementalist" links to `mcdm.heroes.v1/class/elementalist`, as lines 18 and 49 do. FIX NOW. This corrects the ledger's fact that no Heroes class was left plain.
- Info 3, frontmatter values are not decoded as YAML, so four Heroes treasure cards lose a closing quote mark in their description: older fault, shared by every page type. FILED as SC-778 (Backlog, related).
- New expected total: 155 links, Beastheart 94, Summoner 61.
- Round 3 sent to the implementer. Main unchanged (steel-etl 3134af8, workspace 61fedcea).

## Round 3

- 2026-12-24: done. steel-etl f029984 on 3134af8, superproject 5e43f192 on 61fedcea. The author reports 155 links and all gates pass. Scoped re-review sent to the round 1 reviewer, who wrote none of it.
- 2026-12-24: re-review of round 3 passed, verdict land (returned inline). The reviewer ran every check itself on this tip. Its one nit, an overlong line in scc-log.md, is DROPPED: it renders the same.
- LAND-READY: steel-etl f029984 on 3134af8, superproject 5e43f192 on 61fedcea. No v2 change, no patch. Ticket comment: sc775-comment-1.md.
