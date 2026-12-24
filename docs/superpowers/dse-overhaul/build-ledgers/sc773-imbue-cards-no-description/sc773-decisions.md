# SC-773 decisions ledger

Ticket: the Browse rule cards for Imbue Armor, Imbue Implement, Imbue Weapon (Rules, Treasures) and Crafting Projects (Rules, Downtime) show only a title. The Crafting Projects page also shows Build Airship and its neighbors as plain paragraphs, while the Research Projects page shows its projects as cards. "Crafting and Research Events Table" is only a table, so it has nothing to show.

Worktree `/home/scott/code/steelCompendium/worktrees/sc773-imbue-cards-no-description`, branch `sc773-imbue-cards-no-description` in every repo. Bases: steel-etl 87e1b87, workspace 54cd8fe9.

## Scott

- 2026-12-24 (via the dispatcher's launch message): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site, so flag any v2 change.
- No comments on the ticket as of 2026-12-24.

## Facts (owner, base build of 87e1b87, kept in `/tmp/claude-1000/s/281410877227/scratchpad/sc773-owner/`: docs-base, data-base, steel-etl-base)

- Cause confirmed. `buildProjectCardPage` (steel-etl `internal/site/project_cards.go`) turns these pages into HTML before the index cards are built, and the card code (`internal/site/cards.go`) reads markdown only.
- Same cause, wider effect: all 16 cards on Browse, Projects show only a title. `projectCard` is written to show the opening text, Project Goal, Roll, Prerequisite and Source, and has shown none of them since project pages became cards (SC-201).
- The pre-card markdown is still on each page, in the `<template class="sc-src">` that `appendSourceTemplate` (`export_src.go`) adds.
- Crafting Projects is converted because `hasEnhancementProjects` searches nested sections and finds the enhancement projects inside Imbue Treasure, which has its own page. The page therefore skips the step that puts project cards into a page (`embed_cards.go`), which Research Projects and the Books chapter use.
- Other cards with only a title: 5 malice, 4 fixture, 21 retainer advancement and 9 role advancement cards. The Boil and Ajax's Malice, the two I opened, have no opening sentence in the source, only features. Different cause; not part of this ticket.

## Owner rulings

- R1: the index cards for rules and projects read the page's pre-card markdown when the page has one. This fixes the three Imbue cards and all 16 project cards. The project cards are folded in: same cause, same fix, and it restores what the code already means to show.
- R2: a rule page is converted whole only when the enhancement projects are its own, not when they sit inside a nested section that has its own code. Crafting Projects then takes the same path as Research Projects: its projects show as cards and its opening text stays markdown, which also gives its index card a description.
- R3: no change to other card types, the data files or v2.

## Progress
- 2026-12-24: ticket to Awaiting, worktree created, base built. Round 1 dispatched (implementer), brief sc773-r1-implementer-brief.md.
- 2026-12-24: round 1 done. steel-etl 9eb5750 on 87e1b87, superproject e9af2aeb on 54cd8fe9. The author reports: all 20 cards have text; data identical; only the 4 expected docs files differ; 0 broken links; all gates pass; search 98.4%, same as the base. The owner read the diff and looked at the Projects list, the treasure rules list and the top of Crafting Projects: all look right.

## Rulings on the round 1 concerns

- The implementer's two additions are ACCEPTED: project cards read goal, roll, prerequisite and source only above the first sub-heading (otherwise Imbue Treasure shows the 1st-Level Armor Enhancement's values), and a goal of 3,000 no longer shows as `3*`.
- On Crafting Projects, Imbue Armor, Implement and Weapon are now the same heading size as the six projects: DROPPED. The Books chapter already shows them this way, the contents list names only the six projects, and a change would alter every page that embeds cards.
- Card text cut in the middle of a word: DROPPED here. All card types share it.
- Fishing's card ends "has the following changes:": DROPPED. It is the project's own first paragraph.
- Field labels on project plates are plain text where the book links them: DROPPED. It is the approved SC-201 design, and the project pages already look this way.
- Review dispatched on these shas (Opus, brief sc773-r1-reviewer-brief.md).

## Rulings on the review findings (2026-12-24)

Review of 9eb5750 / e9af2aeb, returned inline: site output correct, no defect a reader would hit; fix one gate failure first. It rebuilt the branch itself, matched all 20 cards to the book, found 0 broken links on 6,705 pages, and showed that each part of the fix has a test that fails without it.

- F1, `cards_test.go` is not gofmt-clean, and the author's "same as base" claim was wrong: FIX NOW.
- F2, 15 of the Crafting Projects page's search entries are now empty and titled "Crafting Projects", so that search result says "15 more on this page": ACCEPTED, no new ticket. SC-346 (Backlog) already covers it for the whole site; related to this ticket. The owner checked the index: the Books chapter has 32 and Research Projects 13 on the base. The pages that own the text are still found. Told to Scott in the ticket comment.
- F3, a project card's opening text could come from a sub-section: FIX NOW (one line; no card changes today).
- F4, an enhancement heading with its own code would be skipped: one sentence in the comment, FIX NOW.
- F5, F6: DROPPED. No book text does F5; F6 is the shared size rule for long values.
- Round 2 sent to the implementer. Output must be byte-identical to round 1, so the owner reads the delta and no further review round follows.
- 2026-12-24: round 2 done. steel-etl 4335c22 (9eb5750, 4335c22) on 87e1b87, superproject 76c43375 on 54cd8fe9. F1, F3 and F4 are in; the author reports data and docs byte-identical to round 1 and all gates passing. The owner read the delta. The mkdocs, link and search runs are from 9eb5750 and stand because the output is identical.
- LAND-READY: both are fast-forwards on main. No v2 change, no patch. Ticket comment: sc773-comment-1.md. State stays Awaiting until landing.
