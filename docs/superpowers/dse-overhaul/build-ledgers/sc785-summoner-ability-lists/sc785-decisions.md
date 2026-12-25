# SC-785 decisions ledger

Ticket: two list pages, Browse > Features > Abilities > Summoner > Level 1 and Level 3, show broken cards. Level 3 has empty boxes, a card one letter wide, and HTML shown as text. Level 1 has the Call Forth card split in two and all the other cards pushed into the right column. The abilities' own pages are fine. Expected (ticket): "ordinary cards in two columns, with "Summoner's Range" as the distance." Found during SC-782.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc785-summoner-ability-lists`, branch `sc785-summoner-ability-lists` in every submodule. Bases: steel-etl 222024e, workspace 9b52f071, v2 86f1b88990.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code at the bases)

- `boldNums` in `steel-etl/internal/site/feature_index.go` (line 598) escapes the text, then puts every run of digits in `<b>`. `html.EscapeString` writes an apostrophe as `&#39;`, so the output is `Summoner&#<b>39</b>;s Range`. Its one caller is the distance on the list cards.
- In the published v2 content the broken string is in 10 places: 8 on Level 1 and 2 on Level 3 (one of them "Melee 1 or Summoner's Range"). Nowhere else.
- That the broken entity is also what scrambles the page layout is the ticket's explanation. It has to be shown in the built HTML, not assumed.
- Search & Filter draws its cards from JSON, where the numbers are marked before any escaping (`feature_index.go` line 723), and its script does not escape apostrophes. It does not have the fault.
- No other site code was seen that searches for digits in escaped text.

## Owner rulings

- R1: fix `boldNums` so it bolds the numbers of the original text and escapes everything. The text and the source book stay as they are. Output for distances without an escaped character must not change.
- R2: no v2 change is expected.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc785-r1-implementer-brief.md.
- SC-783 is in progress in steel-etl at the same time (`richInline` in ability_cards.go, and CHANGELOG.md). Whichever lands second rebases.
- 2026-12-24: round 1 done, steel-etl 1ab4c7e on 222024e, superproject 6a7bedf8 on 9b52f071. The author reports: data identical, only the 10 distances in 2 docs files changed, 14 of 14 and 4 of 4 cards match their source in the built HTML, no other page has a broken card (1,607 cards on 297 pages), all gates pass. Owner looked at the Level 1 and Level 3 screenshots: ordinary cards in two columns, "Summoner's Range" as the distance.
- Independent review dispatched on this tip, brief sc785-r1-reviewer-brief.md.

## Rulings on the round 1 follow-ups

- R3: the copy-link and pin buttons cover the end of the page title on both pages. Older fault, a v2 layout matter. FILED as SC-788 (Backlog, Low, related).
- R4: no check catches cards broken by the MkDocs build. FILED as SC-789 (Backlog, Low, related). The author's script is kept here as sc785-cards.cjs.
- R5: two test files (`class_page_test.go`, `kit_page_test.go`) are not gofmt-clean on main. DROPPED: no effect on anything.

## New base (2026-12-24, dispatcher)

- SC-783 landed: steel-etl origin/main cb77815, workspace origin/main moved too (CHANGELOG touched). These replace 222024e / 9b52f071. "Rebase both onto current origin/main and re-run gates before reporting land-ready."
- R6: the review finishes on 1ab4c7e / 6a7bedf8 first, because it builds in the worktree and a rebase would change the code under it. The rebase is round 2, by the implementer, together with any findings. SC-783 changes other functions, so round 2 repeats the gates and the generated-output comparison on the new base; the MkDocs build and the screenshots stand. The owner checks the delta with range-diff.

## Rulings on the round 1 review (2026-12-24)

Verdict: fix first, wording only. Code and tests are correct.

- CORRECTION to the ticket and the facts above: the scrambled layout was never on the live site. Owner checked the live pages: 14 and 4 cards, with `Summoner&#39;s Range` as text in place of the distance. The same source scrambles under Python 3.12.8 (devbox) and 3.13.0, not 3.14.6; CI used 3.15.3 in the last deploy.
- R7 (review finding 1): the CHANGELOG bullet says only what readers saw. The commit messages and the code comment follow. FIX in round 2. The closing comment on the ticket states the correction.
- R8 (finding 2): search highlighting splits escaped characters. Older fault. FILED as SC-791 (Backlog, Low, related).
- R9 (finding 3): devbox and CI use different Python versions. FILED as SC-790 (Backlog, Medium, related).
- R10 (replaces R4): SC-789 CANCELED. It rested on the broken cards having gone live.
- 2026-12-24: round 2 (rebase onto cb77815 / efd981cf, plus R7) sent to the implementer, brief sc785-r2-rebase-brief.md.

## Round 2

- 2026-12-24: done, steel-etl 4731c3a on cb77815, superproject 1b183ff3 on efd981cf. Data identical; 10 distances in 2 docs files change; no split entity in the generated output; all gates pass. Owner checked the diff against both bases, the commit messages and the trees. Only a comment line, the CHANGELOG bullet and the commit messages differ from the reviewed tip, so no re-review.
- LAND-READY: steel-etl 4731c3a, superproject 1b183ff3. No v2 change. Ticket comment: sc785-comment-1.md.
