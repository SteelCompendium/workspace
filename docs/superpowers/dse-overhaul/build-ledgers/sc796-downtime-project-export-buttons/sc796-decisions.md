# SC-796 decisions ledger

Ticket: the 16 downtime project pages under Browse > Projects, such as Imbue Treasure, show a card but have no "MD" (Copy as Markdown) and "PNG" (Download card as PNG) buttons, unlike ability, trait and stat block pages. The Markdown is already stored in all 16 pages. Cause given on the ticket: `FAMILIES` in `v2/docs/javascripts/sc-chrome.js` does not list the project card (`.pj`).

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc796-downtime-project-export-buttons`, branch `sc796-downtime-project-export-buttons` in every submodule. Bases: steel-etl 58a0654, workspace 8dea3488, v2 pin 86f1b88990 (v2 origin/main is b890d08a2a, one commit ahead: a home page banner, `extra.css`).

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push the v2 submodule; v2 changes are saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code and a build made at steel-etl 58a0654)

- The buttons sit on the "chrome plate", a small toolbar above the top right corner of a page's main card. It shows on hover or keyboard focus, always on touch and narrow screens, never in print. Every script that adds a button asks `SCChrome.panel()` for it.
- A page that `SCChrome` does not know as a card page gets the always-visible page strip instead (`sc-pageact.js`): a permalink button and a pin, top right of the page. Project pages have that today. Once `.pj` is a family the strip goes, and the pin moves to the plate.
- TRAP: the plate's permalink button comes from `scc-card-copy.js`, which adds none unless `cardKind` in `scc-card-copy-core.js` knows the card. Adding `.pj` to `FAMILIES` alone would lose the permalink. Kits and traits had this fault once (SC-297, HIGH-1).
- `.pj` has a 1px border and `overflow: hidden`, which would clip the plate. `.pj__head` has a background and square corners, so without the clip it would paint over the card's round corners.
- The five existing families hide the page's own H1 and rule above the card. Project pages show both, so the name stands twice.
- 15 pages have one project card. Imbue Treasure has ten: the introduction, then nine enhancement cards under three H2 headings, with 39 ability cards inside them.
- Kit pages have a plate without MD and PNG, because steel-etl stores no Markdown for them: SC-298, out of scope.

## Owner rulings

- R1: add `.pj` as the sixth card family, in full: `FAMILIES`, frame offsets, clip, `cardKind`, tests, docs. Project pages then behave like the other card pages, so the permalink and pin move from the page strip to the plate. (Scott may veto.)
- R2: the page's H1 stays visible. Hiding it is a separate visual change that nobody asked for. Decide about a follow-up after seeing the screenshots.
- R3: on Imbue Treasure, MD copies the whole page and PNG shows the introduction card only, because the page's main card is the introduction. The enhancement cards get no plate. (Scott may veto.)
- R4: no steel-etl change is expected.
- R5: nothing goes to v2 main or to workspace main. The v2 change is `sc796-v2.patch`; the CHANGELOG bullet and the DESIGN.md edit are `sc796-workspace.patch`, because both would be untrue on the site until the v2 change is live. Each is one commit in `git am` form. The worktree branches go back to their bases, so that a landing cannot push v2.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created. Round 1 dispatched (implementer), brief sc796-r1-implementer-brief.md.
- 2026-12-25: round 1 done. Held commits: v2 8faa1369be (`sc796-v2.patch`), workspace 8238df37 (`sc796-workspace.patch`); branches back on their bases, trees clean (owner checked). The author reports: 16 of 16 pages right, unit tests 121/121, chrome-panel e2e 394 PASS and 0 FAIL (309 and 19 without the fix), card at rest the same to within 6/255 at 1280 px. On phones the card sits 9.5 px lower, to make room for the plate.
- Owner looked at the hover, mobile and Fishing PNG images: good. On a phone the plate covers the lower tip of the diamond on the page's rule. Reviewer to judge it with the rest of question 4.
- R6: the PNG fix in `sc-export.js` is ACCEPTED although it reaches every card family. Without it a PNG has a blank strip at the top and loses the foot of the card; that is an older fault on the other families, and one line fixes all. Same for the table scrollbar rule in `steel-export.css`. (Tell Scott.)
- Follow-up rulings: Hone Career Skills title squeezed to one letter per line at 1280 px (older): ticket, after the reviewer confirms it. Stale second copy of `scc-card-copy-core.test.js` in `docs/javascripts/`: DROPPED here, no effect on readers. Pale body text when printing in dark: reviewer to confirm it is older; then ticket or drop.
- Independent review dispatched, brief sc796-r1-reviewer-brief.md.

## Review of round 1 (2026-12-25)

Independent review of both patches: READY, three Low findings, none blocking. Report: sc796-r1-reviewer-report.md. It confirms the author's numbers and that the PNG fix is better or equal on every family.

- F1: on touch screens the plate covers part of the page's rule (4 px on tablets; the diamond's tip on phones). FIX ROUND, with the reviewer's CSS.
- F2: a table wider than its box still gets a scrollbar in the PNG. FIX ROUND, with the reviewer's CSS. The column that is cut off there is older and stays: ticket.
- F3: no test covers the head's `clip-path`. FIX ROUND.
- Older, confirmed at the base, both to be ticketed: Hone Career Skills title squeezed to one letter per line (also on the Research Project rule page and in the Downtime Projects chapter); near-white text when a page is printed from the dark scheme (site-wide).
- The fix round goes to the implementer. The reviewer prescribed each edit and tried both CSS changes in a browser, so the owner checks the delta and the new images; no second review.
- Filed (Backlog, related to SC-796): SC-799 Hone Career Skills title (Medium), SC-800 near-white text when printing from dark (Medium), SC-801 wide table cut off in the PNG (Low), SC-802 project name shown twice (Low; SC-301 fixed the same fault on the retainer minion pages, so R2 is a deferral, not a design choice).
- 2026-12-25: round 2 (F1 to F3) sent to the round 1 implementer, brief sc796-r2-fix-brief.md.
- 2026-12-25: round 2 done. Held commits: v2 28edea72 (`sc796-v2.patch`), workspace 51e32c05 (`sc796-workspace.patch`). Unit 121/121, chrome-panel e2e 418 PASS and 0 FAIL. Owner read the delta (exactly F1 to F3) and looked at the tablet, wide-table and before/after images. No second review, as ruled.
- Follow-up rulings, round 2: the "scroll for more" shading in wide-table PNGs goes into SC-801. The plate overlaps the "Summoned by" line by 4 px on tablets on three retainer minion pages: DROPPED (older, no text covered at the right end). The one-off e2e failure "read-chapter keeps its own page-tier action strip": DROPPED (passed in the other three full runs).
- The v2 patch applies to v2 main b890d08a2a alone and together with sc782-v2, sc345-v2 and sc346-v2 (owner checked). It also works on the pages now committed in v2, without a new build.
- READY, held: nothing to land in steel-etl or workspace. Ticket is In Progress with Needs Review, because the whole fix waits on Scott's yes to a v2 push. Comment: sc796-comment-1.md. When he says yes: `git am` the v2 patch on v2 main and push (this deploys), then `git am` the workspace patch.
