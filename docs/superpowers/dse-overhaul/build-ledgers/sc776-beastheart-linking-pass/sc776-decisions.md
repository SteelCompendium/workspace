# SC-776 decisions ledger

Ticket: the Beastheart book never had a full linking pass. Most rules terms in its ability, feature and treasure text are plain, while the same words are links in Heroes and Summoner. The ticket asks for a pass over the whole book, as was done for Summoner. Follow-up from SC-775.

Worktree `/home/scott/code/steelCompendium/worktrees/sc776-beastheart-linking-pass`, branch `sc776-beastheart-linking-pass` in every submodule. Bases: steel-etl 13c65d5, workspace 687bae91.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site, so flag any v2 change.
- No comments on the ticket as of 2026-12-24.

## Facts (owner measured at 13c65d5)

- `sc776-term-rates.tsv` (this folder) lists 234 terms that are plain somewhere in Beastheart, with linked/plain counts in all four books and the targets in use. Counts ignore headings and annotation comments, and count overlapping terms separately.
- Heroes links "main action" and "maneuver" in the ability tables, the Melee, Ranged and Strike keywords, and the power roll header with its characteristic. Beastheart links none of these (42 plain headers). Summoner and Monsters mostly leave keywords and headers plain.
- Heroes leaves these plain: "damage" alone (9 linked, 1,810 plain), "save ends" (1 / 322), creature, target, ally, enemy, space, square, level, ability, object, area.

## Owner rulings

- R1: scope is every rules sentence and table from line 268 (`# The Beastheart Class`) to the end of the file. The story in Part One stays plain.
- R2: **Heroes decides.** A term is linked in Beastheart when Heroes links it in the same use, to the same target. When Heroes mostly leaves a term plain, it stays plain here. This settles "damage" and "save ends" (plain), where Summoner differs. `EoT` links, as in Heroes.
- R3: ability blocks follow the Heroes class abilities: Melee, Ranged and Strike in the keyword cell, Melee and Ranged in the distance cell, the action type cell, the "Power Roll + characteristic" header, and the terms in the tiers and effects. The companions' own abilities follow the same rule only if the data proves unharmed; otherwise their header lines and tables stay plain and the reason is reported.
- R4: never linked: headings, annotation comments, the companion stat grids (beyond the skill links already there), the labels a parser reads (`**Effect:**`, `**Trigger:**`, `**Spend N Ferocity:**`, `**Keywords:**`, `**Project Goal:**`), tier letters (M, I, WEAK, AVERAGE, STRONG), flavor lines, and the Quick Build label.
- R5: the book's own terms:
  - "beastheart", naming the class in rules text: `class/beastheart`, every time. The table keyword stays plain.
  - "companion" is used about 370 times. By the guide's relational-noun rule it links only where a reader may need it explained: the first mention in each treasure, each perk and the Rewards and Perks chapter text, plus the class introduction. "partner" stays plain.
  - "ferocity", like the Heroes resources: only at real cross-references outside its own section, such as the first mention under Rampage or in a treasure. Not in "costs 5 ferocity" or in ability effects.
  - "rampage" and "rampaging", in the game sense, outside the Rampage section: `feature.beastheart.level-1/rampage`, every time.
  - "stoned" outside its own section: the Stoned feature. "wild nature" outside its own section: the Wild Nature feature.
  - A named feature, ability, companion or perk of this book links to its own page wherever it is named outside that page. A companion's name inside its own section stays plain.
- R6: the links already in the book are checked too, and a wrong target is fixed. Known: "the Hide maneuver" at Shadow in the Mist opens the Hide skill; it should open `feature.common.maneuvers/hide`.
- R7: each of the four books gets the same help for the next editor, so Beastheart gets a short term table, `steel-etl/docs/beastheart-linking-reference.md`, holding R5 and the own terms with their codes. `linking-guide.md` points to it.
- R8: the text must not change. Typos found on the way ("You companion", "triggered free action") are reported, not fixed.
- R9: out of scope: SC-342 (Precious Collar's three fields on one line), SC-778 (closing quotes, in progress in another worktree), SC-777 (Summoner headings, in progress in another worktree).

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc776-r1-implementer-brief.md.
- 2026-12-24: round 1 done, steel-etl 03415ae on 13c65d5 (8 commits), superproject 23355631 on 687bae91. 1,091 links added, 2 retargeted, 1 removed; the author reports all gates pass and no difference in data or pages beyond the links. Independent review dispatched on this tip, brief sc776-r1-reviewer-brief.md.

## Rulings after round 1

- R10: "free triggered action" links as Heroes does, `free [triggered action](…)` (106 to 0 there). The owner's brief said to link it whole, which contradicted R2. FIX in round 2.
- R11: companion ability tables stay plain, as the Monsters stat blocks' keywords do. The chips on the stat block page do not read Markdown. No ticket: nothing is broken.
- R12: `keywords`, `distance`, `usage` and `action_type` in the data carry links, as they do for the Heroes abilities. The owner's brief was wrong to say Heroes keeps keywords free of links. ACCEPTED.
- R13: `linking-guide.md` still says "Link ALL instances of the term", which contradicts R2. FIX in round 2: say that the Heroes usage decides, and that every instance of a term it links is linked.
- R14: the flavor line of a companion's ability shows literal asterisks on the stat block page (14 pages, before this change too; seen by the owner on the Basilisk page). FILED as SC-779 (Backlog, related).
- R15: the source typos and the two flavor lines without italics (1046, 1537) can only be settled against the printed book. FILED as SC-780 (Backlog, related), with their lines.
- R16: SC-777 landed (dispatcher, 2026-12-24): steel-etl main is 4795fde, workspace main is past 9656ed9b. Round 2 starts with a rebase onto both, and its gates and comparisons use 4795fde as the new base. The round 1 review continues on 03415ae.
- R17 (replaces the shas in R16): SC-778 landed too (dispatcher, 2026-12-24). Round 2 rebases onto steel-etl 46e96c2 and workspace main past ef0d1512, and compares against 46e96c2. SC-778 changed how the site builder reads quoted frontmatter values, and this branch adds quoted values (a value with a link gets quotes), so round 2 rebuilds and compares the cards and pages again instead of relying on round 1. No other steel-etl effort is in flight.

## Rulings on the review findings (2026-12-24)

Independent review of 03415ae / 23355631: verdict fix first, one Medium (returned inline). The reviewer built base and tip itself; nothing was lost in data, pages, cards or search, no link is broken, all gates pass. It confirmed R11 with its own probe.

- R18 (M1): the size of an area stays plain, as in Heroes. Unlink "size" at 1103 (the last one in the row, "the size of their Feral Strike ability's burst"), 1144 ("The size of the cube") and 2232 ("the size of the burst"); burst and cube stay linked. Add the rule to `beastheart-linking-reference.md`. FIX in round 2.
- R19 (L1): Pounce (830) tells the reader to jump in the same words as Mighty Spring and Single Bound on the same page, which link it. Link the first "jump" at 830 to `movement/jump`. FIX in round 2.
- R20 (note): "leveled armor treasures" and "leveled weapon treasures" (2585, 2666) keep `rule.treasure/leveled-treasure`. Heroes opens its Rewards chapter there, but the rule page explains the words, and Summoner uses it too. ACCEPTED.
- Expected after round 2: 1,089 links added (954 into Heroes, 135 within the book), if nothing else changes.
- R21: the Heroes implement cards show `[Implement](…)` as text in their keyword tag. Older fault, confirmed by the owner in the base build. FILED as SC-781 (Backlog, related).

## Round 2

- 2026-12-24: sent to the implementer: rebase onto steel-etl 46e96c2 and workspace main, R10, R13, R18, R19, then the full comparison and gates again. A scoped re-review of the delta follows, by the round 1 reviewer, who wrote none of it.
- 2026-12-24: round 2 done, steel-etl 2c4df78 on 46e96c2, superproject 97e3f11b on 2ba3d858. 1,089 links added as expected; the author reports no difference beyond the links on the new base, and all gates pass. Line 1002 ("triggered free action", a typo in SC-780) stays linked whole. Scoped re-review sent to the round 1 reviewer.
- R22: the ticket names "hide", "sneak" and "disguise" on Precious Collar among the words that should be links, and says the same words are links in the Heroes and Summoner treasures. Owner checked: Heroes writes "tests made to hide and sneak" at 2118, 10937, 11005, 24301 (a treasure) and 26119, always with the two words plain; Summoner has no such phrase. By R2 they stay plain. The other four words the ticket names are links. Say so in the ticket comment.
- 2026-12-24: re-review of round 2 passed, verdict land (returned inline). The reviewer ran every check itself on 2c4df78 / 97e3f11b, on the new base; SC-778 has no effect on this change.
- R23 (Low, L2): the new guide rule reads as if a book's own terms ("rampage", "stoned") must stay plain. Add "This is about Heroes terms; a book's own terms follow that book's term table." FIX in round 3, docs only. The owner checks that one-line delta; no further review.
- R24: list cards label free triggered actions "Triggered Action" (For the Pack!), while the ability page says "Free Triggered Action". Older fault, confirmed by the owner in the base build. FILED as SC-782 (Backlog, related).

## Round 3

- 2026-12-24: done, docs only: steel-etl 74bea46 on 46e96c2, superproject 4a0017bc on 2ba3d858. The sentence covers both "Link when" rules, since "link every instance" also conflicted with the first-mention rule for "companion". Owner checked the delta, the trees and the commit messages. Tests and validate pass on 74bea46.
- LAND-READY: steel-etl 74bea46 on 46e96c2, superproject 4a0017bc on 2ba3d858. No v2 change. Ticket comment posted: sc776-comment-1.md.
- 2026-12-24: LANDED (dispatcher): steel-etl main 74bea46, workspace main 6bc84589. Not deployed. Ticket set to Done.
