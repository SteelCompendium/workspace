# SC-773 round 1: implementer report

## Summary

- DONE_WITH_CONCERNS. Now steel-etl `4335c22`, superproject `76c43375` (Round 2, at the end). Not pushed. All trees clean. No v2 change.
- R1 and R2 are in: all 20 cards now have text; Crafting Projects embeds one card per project.
- Round 1 gates: build, vet, tests (8 packages ok), 3,110 codes and search 98.4% pass; gofmt failed on `cards_test.go`, fixed in round 2.
- Data identical to base (37,348 files). Docs: exactly the 4 expected files differ. 0 broken links (6,705 pages).
- Concern: on Crafting Projects, Imbue Armor, Implement and Weapon are now h2 (were h3), so they look like sibling projects.
- Two additions beyond the brief, please confirm: project fields are read only above the first sub-heading; `3,000` no longer shows as `3*`.

## Changes

- `export_src.go`: `sourceMarkdown`, the inverse of `appendSourceTemplate`.
- `cards.go`: `rule` and `project` index cards read the template markdown when there is one.
- `cards.go`, `projectCard`: Goal, Roll, Prerequisite and Source come only from above the first sub-heading. Without this, R1 gives Imbue Treasure (no fields of its own, 38 field lines in sub-sections) the Goal 150, roll, prerequisite and source of the 1st-Level Armor Enhancement.
- `project_cards.go`: `hasEnhancementProjects` skips a section with its own SCC code.
- Comments in `build.go`, `export_src.go`, `cards.go`, `project_cards.go`; `docs/site-builder.md` ("Downtime project cards" and the `export_src.go` section); one `CHANGELOG.md` bullet.

## Tests

Each was run against an export of 87e1b87.

| Test | On base |
|---|---|
| `TestRuleIndexCardFromCardedPage` (real `Build` path) | fails: no blurb |
| `TestProjectIndexCardFromCardedPage` (real `Build` path) | fails: no text, goal, roll, prerequisite, source |
| `TestProjectIndexCardOwnFieldsOnly` | fails on base (no flavor); also fails on the new code with the guard removed |
| `TestSourceMarkdownRoundTrip` | does not compile (`sourceMarkdown` undefined) |
| `TestProjectCardRuleNestedEnhancements` | fails: nested case is carded |
| `TestGoalStat` (two cases added), `TestProjectCard` | fail: `3*`, `1*` |

`TestProjectCard` asserted `title="3,000"`, which the `3*` output satisfied. It now asserts the visible `3,000`.

## Crafting Projects against base (built HTML)

- Words: 7,036 base, 7,048 new. Same order. Differences: each project card adds "Downtime Project <name>" (and "Goal N" where it has a goal); the "Project Goal: N" body line moved into that head; the 12 colons after the field labels are gone.
- Links: 446 to 430 in the article. Lost: the 16 field-label links (Item Prerequisite, Project Source, Project Roll, Characteristic, four projects each). Nothing gained. Research Projects cards have no label links either.
- Cards: 6 project headings, each with exactly one card head of that name; none doubled. 9 `.pj` plates on base, 15 now (the 9 enhancement plates plus 6 project plates).
- Heading ids: all 22 base ids still exist; no duplicate id.
- Heading levels: the base h2 to h4 jump (Road tables) is gone and no step skips a level. But inside the Imbue Treasure card, Imbue Armor, Implement and Weapon are h2 and their tables h3 (base: h3, h4). See concern below.
- Contents list: was the title only; now the title and the 6 projects, as on Research Projects.
- Search: same 22 entry anchors; indexed text 39,967 to 396 characters (opening text only; the embedded cards are excluded, as on Research Projects, which has 352). Total index docs unchanged at 9,955.
- Copy as Markdown: no control on Crafting Projects or Research Projects, on base or new (checked at 1440 px). The page no longer carries an `sc-src` template, the same as Research Projects.

## Concern: heading levels inside the embedded Imbue Treasure card

The embed keeps the leaf page's heading levels (`spliceCards`, `embed_cards.go`). Books, Heroes, Downtime Projects already does this on base (h4 "Imbue Treasure", then h2 "Imbue Armor"). Crafting Projects now does it too. Visually "IMBUE ARMOR" has the same weight as a project heading and follows the Imbue Treasure plate (`new-crafting-imbue.png`). I left it: shifting embedded headings to the host level also changes the Books page, outside the expected files. Owner's call.

## Cards that read badly

- Card text is cut mid-word by the existing `truncate` ("You can make a p…", "which might be difficult…"). Same on other card types.
- Fishing ends "has the following changes:" and the list is not on the card.
- Hone Career Skills shows goal `240*`, full text in the tooltip (existing `goalStat` design).
- Craft Treasure and Imbue Treasure show text only: they have no goal, roll, prerequisite or source of their own.
- Find a Cure shows Prerequisite "Varies (see description)", as the source says.
- Discover Lore goal is "Varies (see the table)", and the card has no table.
- No stray markup seen. Crafting and Research Events Table stays title only (table only).

## Gates

| Gate | Result |
|---|---|
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | FAIL in round 1: 10 files against 9 on base (`cards_test.go`); see Round 2 |
| `go test -count=1 ./...` | 8 packages ok |
| `validate --scc-stable` | passed; registry 3,110 codes |
| `gen --all`, `site` | exit 0; 3,110 SCC stubs |
| `bench.cjs --gate` | PASS, #1 98.4% (base build 98.4%), all named and absent cases ok |
| `mkdocs build` | exit 0 for both; warning output identical |
| Links | 416,710 new, 416,681 base; 0 broken on each; project card links 23 of 23 return 200 |

Phone width (390 px): no horizontal overflow. In plain full-page captures the settings sheet and one blockquote render wrongly; in a normal viewport both are fine (sheet off screen, blockquote has its text).

## Docs diff

- `Browse/project/index.md`: the 16 cards gain text and fields.
- `Browse/rule/treasure/index.md`: the 3 Imbue cards gain text.
- `Browse/rule/downtime/index.md`: the Crafting Projects card gains text.
- `Browse/rule/downtime/crafting-project.md`: markdown with embedded project cards instead of one converted page.

## Card text before and after

"(title only)" means the card had no text. Card names and order are unchanged in all three indexes. The other rule cards on these two rule indexes are unchanged.

| Card | Before | After |
|---|---|---|
| Build Airship | (title only) | Text: When you start this project, you hire a crew of carpenters, mages, and shipwrights who work in the area where the project is undertaken, with these artisans building the ship for you. You can make a p…<br>Goal: 3,000<br>Roll Might, Reason, or Presence<br>Prerequisite Wind Crystal of Quintessence<br>Source Texts or lore in Low Rhyvian |
| Build or Repair Road | (title only) | Text: When you start this project, you hire a crew of masons, engineers, and guards who start work at the location where the project begins and build or repair the road for you. You can make a project roll…<br>Goal: Varies<br>Roll Might, Reason, or Presence<br>Prerequisite Three writs of approval, from an engineers' guild, a masons' guild, and a guards' guild<br>Source Texts or lore in Caelian |
| Community Service | (title only) | Text: When you start this project, you must be in a settlement or other location where people gather, and you must be in that same place each time you make a project roll for the project. You can undertake…<br>Goal: 75<br>Roll Varies<br>Prerequisite None<br>Source None |
| Craft Teleportation Platform | (title only) | Text: When you complete this project, you end up with a 3-square-by-3 square teleportation platform activated by a supernatural password. The platform is permanently affixed to the ground in the location wh…<br>Goal: 1,500<br>Roll Reason<br>Prerequisite One spatial navigator<br>Source Texts or lore in Voll |
| Craft Treasure | (title only) | Text: You can craft the items found in Treasures in Chapter 13: Rewards. Each treasure notes its item prerequisite, project source, project roll characteristic, and project goal. |
| Discover Lore | (title only) | Text: If you want to track the location of a lost treasure, decipher a ritual, or trace the lineage of a royal family to find the next heir to the throne, you can start a downtime project to delve into what…<br>Goal: Varies (see the table)<br>Roll Reason<br>Prerequisite None<br>Source Texts or knowledge related to the subject you wish to research |
| Find a Cure | (title only) | Text: You research a cure for a disease, curse, or supernatural affliction whose text states that it can be ended by the Find a Cure downtime project. If the affliction was caused by the innate feature of a…<br>Goal: Varies<br>Roll Reason or Intuition<br>Prerequisite Varies (see description)<br>Source None |
| Fishing | (title only) | Text: Whether for sustenance, relaxation, or bragging rights, you've gone fishing, provided you are near a body of water. The project roll for this project has the following changes:<br>Goal: Varies<br>Roll Agility, Reason, or Intuition<br>Prerequisite None<br>Source None |
| Go Undercover | (title only) | Text: Going undercover to spy on a group of people is a cheap and easy way to find information you're looking for. Choose an organization when you undertake this activity. Completing this project grants you…<br>Goal: 15<br>Roll Intuition or Presence<br>Prerequisite Special<br>Source None |
| Hone Career Skills | (title only) | Text: You revisit your previous life to freshen up on the experience it provided you. When this project is complete, you gain an edge on tests made using the skills provided by your career.<br>Goal: 240* [tooltip: 240 if your career granted you two skills, or 360 if your career granted you three skills]<br>Roll Intuition<br>Prerequisite None<br>Source None |
| Imbue Treasure | (title only) | Text: You can create leveled treasures by imbuing items with magic or psionic power. You must have a mundane version of the item you plan to imbue, such as a sword or shield, when you start this project. |
| Learn From a Master | (title only) | Text: When you seek to learn from a master, you choose the goal you wish to work on as well as the benefit you would gain from it. The Director tells you whether the master or the materials they've left beh…<br>Goal: Varies<br>Roll Your highest characteristic<br>Prerequisite None<br>Source An NPC of a higher level, or records of such an NPC's teachings in a language you know |
| Learn New Language | (title only) | Text: When you start this project, choose a language taught by the project source. When the project is complete, you understand the language.<br>Goal: 120<br>Roll Reason or Intuition<br>Prerequisite None<br>Source Texts or instruction that teaches the language you want to learn |
| Learn New Skill | (title only) | Text: When you start this project, choose a skill taught by the project source. When the project is complete, you have that skill.<br>Goal: 120<br>Roll Reason or Intuition<br>Prerequisite None<br>Source Texts or instruction that teaches the skill you want to learn |
| Perfect New Recipe | (title only) | Text: When you start this project, you choose a recipe for a specific type of dish. The item prerequisite for the project is the ingredients required, which depend on the recipe and which might be difficult…<br>Goal: 100<br>Roll Reason or Intuition<br>Prerequisite Varies<br>Source A recipe in a language you know, or someone who can tutor you in that recipe |
| Spend Time With Loved Ones | (title only) | Text: You revitalize your spirit by spending time with people you love who you haven't seen in a long while. You must be able to communicate with those people to undertake this project or make project rolls…<br>Goal: 60<br>Roll Presence<br>Prerequisite None<br>Source None |
| Imbue Armor | (title only) | Text: Armor imbued with an enhancement grants you special benefits while it is worn. Additionally, when your armor receives its 1st-level enhancement, it also grants a +6 bonus to Stamina. A 5th-level enhan… |
| Imbue Weapon | (title only) | Text: A weapon imbued with an enhancement grants you special benefits while it is wielded. Additionally, when a weapon receives its 1st-level enhancement, it grants your weapon abilities that deal rolled da… |
| Imbue Implement | (title only) | Text: Implements are jewelry, spectacles, orbs, staffs, tomes, wands, weapons, and other objects used by those who channel magic and psionic power to focus that power. You decide what object to imbue when y… |
| Crafting Projects | (title only) | Text: Crafting projects enable heroes to create vehicles, supernatural treasures, and more. When you start a crafting project, other creatures can also work on the project, using their respite activity to c… |

## Artifacts

- Screenshots (`base-*` and `new-*`: treasure-rules, projects, downtime-rules, crafting-top, crafting-imbue; plus new-projects-390): /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/shots/
- Docs diff list: /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/docs-diff.txt
- New docs copy: /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/docs-new/docs
- Built sites: /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/v2base/site and /home/scott/code/steelCompendium/worktrees/sc773-imbue-cards-no-description/v2/site (ignored by git)
- Link check: /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/linkcheck.txt
- Logs: /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/gate-test.log, /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/validate.log, /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/bench-new.log, /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/bench-base.log, /tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl/mkdocs-new.log

## Drive-by fixes

- `goalStat` read a goal with a thousands separator as its first digits (`3*`, `1*` on Build Airship and Craft Teleportation Platform). Needed for R1 to show the right goal. No treasure goal has a comma, so no other output moves.
- `projectCard` comment said the fields are not in frontmatter; they are. Reworded.

## Follow-ups

- Embedded cards keep leaf heading levels (concern above).
- Card text truncation cuts mid-word.
- Field labels in project plates are not links, although the source links them.
- Port 8741 on this machine was already serving something else; I left it alone and used 18773 and 18774.

## Round 2

steel-etl `4335c22` (on top of `9eb5750`), superproject `76c43375` (amended; replaces `e9af2aeb`). `origin/main` had not moved in either repo. Not pushed. All trees clean.

- F1: `gofmt -w` on `internal/site/cards_test.go` (two comment alignments). Round 1's base list was wrong: I had copied my new test files into the base export before running gofmt.
- F3: `projectCard` takes the opening text from the project's own section; the `bodyBlurb` fallback is still on the whole body. Comment updated. New test `TestProjectCardOwnTextOnly` fails on `9eb5750` ("card took a sub-section's text") and passes now.
- F4: sentence added to the `hasEnhancementProjects` comment.

| Gate | Result |
|---|---|
| `go build ./...`, `go vet ./...` | exit 0 |
| `go test -count=1 ./...` | 8 packages ok |
| `gofmt -l internal cmd` | 9 files, identical to a fresh `git archive` of 87e1b87 |
| `gen --all`, `site` | exit 0; 3,110 SCC stubs |
| docs against round 1 and the reviewer's `docs-new` | identical (7,336 files) |
| data against the reviewer's `data-new` and the base | identical (37,348 files) |

No mkdocs, search or screenshot run, since the output is identical.
