# SC-774 decisions ledger

Ticket: the Monsters book's sample-treasure boxes name Heroes treasures and enhancements without links. Worktree `/home/scott/code/steelCompendium/worktrees/sc774-monsters-sample-treasure-links`, branch `sc774-monsters-sample-treasure-links` in every submodule. Bases: steel-etl 87e1b87, workspace 54cd8fe9.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site, so flag any v2 change.
- No comments on the ticket as of 2026-12-24.

## Facts (owner ran the build and scripts/link_audit.py at 87e1b87)

- Monsters names 22 Heroes treasures without a link, once each, all in the five boxes (lines 5587 to 15884). No treasure is named anywhere else in the book. The audit's "Divine Vine" (line 1670) is an ability name, not the trinket.
- Summoner names no Heroes treasure without a link. Beastheart names three: Healing Potion, Lachomp Tooth (line 1259), Necklace of the Bayou (1263).
- Monsters names the Find a Cure project without a link three times (15261, 20040, 24953); its other four mentions are linked.
- The boxes also name three Heroes titles: Diabolist, Maestro (5589), Dragon Blooded (6664).
- "Warding II armor enhancement" (15245): in Heroes, Warding is an implement enhancement; no armor enhancement has that name. It is a slip in the printed book.
- "Color Cloak (any color)" (12531): Heroes has three Color Cloak pages (blue, red, yellow) and none for all three.

## Owner rulings

- R1: every treasure and title named in the five boxes links to its own Heroes page.
- R2: an enhancement's name links to the page that shows it: armor `rule.treasure/enhancement` (the Imbue Armor page), implement `rule.treasure/implement`, weapon `rule.treasure/imbue-weapon`. The word "enhancement" after it links to `project/imbue-treasure` (SC-772 R1). The words "armor", "implement" and "weapon" between them stay plain; for "implement" the name beside it already opens the same page.
- R3: Warding II links to the implement page, where its rules are. The book's text is not changed.
- R4: "Color Cloak" stays plain. The linking guide leaves a term with several equal pages and no single target unlinked instead of picking one.
- R5: in the five boxes, and in the shambling mound's "Alchemical Ingredients" box (18713 to 18716), the project labels link as they do in Heroes: Project Source(s), Item Prerequisite, Project Roll, Project Goal. "Wealth" links to `rule.resource/wealth`, the label and the word. The labels Treasures, Titles and Components stay plain.
- R6: also in scope, because they are the same gap and small: the three Find a Cure mentions; in Beastheart the three treasure names and the rule terms trinket, consumable and leveled treasure in the same passages (1259, 1263, 2458, 2580).
- R7: the three plain "trinkets" in Monsters prose (6651, 7357, 12525) are ordinary English and stay plain.
- ~~R8: out of scope: class names and "Chapter N" references to Heroes in Monsters prose.~~ superseded by R9, same day: sized at about 29 links with a settled Heroes convention, so doing them now costs less than a ticket.
- R9: also in scope: the 17 "Chapter N: Name" references to Heroes chapters in Monsters (lines 63 to 68 and 11 others) link the name only, as Heroes does: `Chapter 10: [Combat](scc.v1:mcdm.heroes.v1/chapter/combat)`. The classes named as hero classes at 425 (fury), 429 (talent), 17282 (all seven) and 17327 (fury, shadow, tactician) link to `class/<id>`. Other class words in the book (statblock names such as Rival Fury, "innate talent", "master tactician") stay plain.
- SC-219 (Backlog) is the older ticket for links from other books into Monsters pages. Not this ticket's work.

## Progress
- 2026-12-24: ticket to Awaiting, worktree created. Round 1 dispatched (implementer), brief sc774-r1-implementer-brief.md.
- 2026-12-24: round 1 done. steel-etl c958bb6 + 970267c on 87e1b87, superproject c675242 on 54cd8fe9. The author reports 103 links (Monsters 89, Beastheart 14), source text unchanged, all gates pass. Both screenshots checked by the owner: the Hag and Devil boxes look right.
- Go change accepted, though the brief did not ask for one: the site builder sent every chapter link to the linking page's own book, so R9's 17 chapter links would have opened missing pages. It now falls back to the book that has the chapter, with a test.

## Rulings on the round 1 follow-ups

- Beastheart singular "trinket" (1265, 2462, 2467, 2519, 2541, 2561), with "echelon" in the same sentences: FIX NOW, before the review. Heroes links both words in the matching sentences.
- Monsters line 67, "Discovering Lore, Finding a Cure, Crafting Treasures": FIX NOW, to the projects `discover-lore`, `find-a-cure`, `craft-treasure`.
- Monsters 18705 and 18715, the characteristics and "test" in the shambling mound box: FIX NOW, as Heroes links them.
- A Beastheart or Summoner link to the Heroes Rewards or Perks chapter would open that book's own chapter: DROPPED. No source has one, and site-builder.md now says so.
- Sentence-case browser titles on Books pages: DROPPED. Older, cosmetic, not from this change.

## Round 2

- 2026-12-24: done. steel-etl ee3b003 on 87e1b87, superproject 71847f3 on 54cd8fe9. The author reports 123 links (Monsters 96, Beastheart 27) and all gates pass.
- Accepted: Beastheart 2585 and 2666, "leveled armor treasures" and "leveled weapon treasures", link as whole phrases to `rule.treasure/leveled-treasure`. Heroes sends the same phrases to its Rewards chapter, which from a Beastheart page would open Beastheart's own.
- Independent review dispatched on this tip, brief sc774-r1-reviewer-brief.md.

## Rulings on the review findings (2026-12-24)

Review of ee3b003 / 71847f3: fix first, small. Returned inline (its harness blocked the report file). It rebuilt base and tip itself: all 123 links open the right page, text unchanged, the site builder change is safe and costs no measurable time, all gates pass.

- M1, "troubadour" and "censor" plain in the Customizing Rivals box (17600 to 17610, six mentions): FIX NOW. "The elementalist" and "the fury" there mean the rival stat blocks and stay plain.
- "shadows" at 4039 and 14584 means members of the hero class: FIX NOW, to `class/shadow`.
- Hero ability names beside those class links, in the same box (Cutting Sarcasm, Quick Rewrite, Turnabout Is Fair Play, Your Allies Cannot Save You, Behold a Shield of Faith, Lead By Example) and at 425 (Brutal Slam) and 429 (Incinerate): FIX NOW. The guide links ability names, and all eight have codes. Lead By Example is the Censor's, `feature.censor.level-2/lead-by-example`, not the Summoner's.
- L1, "Project Goal" is plain in Heroes: FIX NOW, unlink it at 18716. This corrects R5.
- L2, `source_dirs` order decides when several other books share a chapter name: FIX NOW, doc and test.
- L3, make the `books` argument required: DROPPED. Both callers pass it.
- L4, run-on CHANGELOG sentence: FIX NOW.
- Project labels, Perks and Kits chapter mentions and one ability name in Beastheart and Summoner: FILED as SC-775 (Backlog, related).
- 2026-12-24 (dispatcher): SC-773 landed, steel-etl main is 4335c22 (site builder, plus workspace CHANGELOG.md). Rebase onto it before land-ready. Folded into round 3.

## Round 3

- 2026-12-24: done and rebased. steel-etl 3134af8 on 4335c22, superproject 4e61e92 on cf0ed36b. No conflicts; the four steel-etl commits are unchanged by the rebase. The author reports 138 links (Monsters 111, Beastheart 27) and all gates pass. Scoped re-review sent to the round 1 reviewer, who wrote none of it.
- 2026-12-24: re-review of round 3 and the rebase passed, verdict land, no findings (returned inline). The reviewer ran every check itself on this tip.
- LAND-READY: steel-etl 3134af8 on 4335c22, superproject 4e61e92 on cf0ed36b. No v2 change, no patch. Ticket comment: sc774-comment-1.md.
