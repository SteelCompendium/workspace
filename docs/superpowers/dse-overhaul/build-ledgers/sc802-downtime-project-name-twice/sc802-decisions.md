# SC-802 decisions ledger

Ticket: the 16 pages under Browse > Projects show the project's name twice: the page title, a rule, then the card with the same title. Expected: the name shows once, on the card. Low priority, found during SC-796.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc802-downtime-project-name-twice`, branch `sc802-downtime-project-name-twice` in every submodule. Bases: workspace f29263fd, steel-etl 58a0654, v2 pin 86f1b88990 (v2 origin/main is b890d08a2a, a home page banner).

## Scott

- 2026-12-25 (dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push the v2 submodule; v2 changes are saved as a patch in this folder.
- No comments on the ticket as of 2026-12-25.

## Facts (owner checked)

- Six other card styles hide the page title with the same two selectors, keyed on H1 + rule + card being adjacent: ability, trait, kit, statblock, featureblock (malice), class head. `.pj` has none.
- On all 16 pages the page title and the card's title are the same text.
- Five other pages contain project cards further down (Read's Downtime Projects chapter; the rule pages Crafting Project, Research Project, Imbue Armor, Imbue Implement). They have text between the rule and the card, so an adjacency selector leaves their titles alone. So does Browse > Projects itself (no card).
- SC-796's held patches (v2 28edea72, workspace 51e32c05; tracked in docs/superpowers/dse-overhaul/build-ledgers/sc796-downtime-project-export-buttons/) wait on Scott's yes. They add extra touch-screen space above `.pj` to clear the rule, and comments and docs saying that project pages keep their title.

## Owner rulings

- R1: same mechanism as the other card styles: two adjacency selectors in `steel-project.css`. No steel-etl change.
- R2: the patch goes ON TOP of SC-796's, and needs it. Without SC-796 the page's own link and pin buttons sit at the top right of the page, and with the title gone they would lie over the card. It also takes out the extra touch space SC-796 reserved for the rule, as the ticket suggests.
- R3: nothing goes to v2 main or workspace main. Deliver `sc802-v2.patch` and `sc802-workspace.patch` (CHANGELOG, DESIGN.md), each one commit in `git am` form on top of SC-796's. The branches go back to their bases.

## Progress

- 2026-12-25: ticket to Awaiting, worktree created.
- 2026-12-25: round 1 dispatched (implementer), brief sc802-r1-implementer-brief.md. Reviewer brief ready.
- 2026-12-25, dispatcher, mid-round: "SC-802: base moved. SC-342 landed — steel-etl origin/main is now c0c9fb6 (source paragraph breaks in eight Beastheart treasures and three Heroes entries), workspace origin/main moved too (CHANGELOG.md touched). Rebase both onto current origin/main and re-run gates before reporting land-ready."
- NEW BASES: workspace 2b295981, steel-etl c0c9fb6 (replace f29263fd and 58a0654 everywhere above and in the briefs). v2 pin and v2 main have not moved.
- Owner checked: SC-342 changes no project page's source. SC-796's workspace patch no longer applies with plain `git am`, because SC-342's bullet moved the lines it anchors on; `git am -3` applies it cleanly, bullet in the right place. Same command for ours.
- R4: the gates are re-run on a site built at c0c9fb6, not on the older site from SC-796. Sent to the implementer mid-task.
- 2026-12-25, dispatcher: "SC-802: base moved again. SC-314 landed — steel-etl origin/main is now 02fc1e6 (bulleted lists inside feature effect text keep one item per line; three parsers touched), workspace origin/main moved too (CHANGELOG.md touched). Rebase both onto current origin/main and re-run gates before reporting land-ready. No other steel-etl work is in flight, so you land next."
- NEW BASES: workspace c92cc433, steel-etl 02fc1e6 (replace 2b295981 and c0c9fb6). v2 pin and v2 main have not moved. Gates run again on a site built at 02fc1e6. SC-796's workspace patch still applies with `git am -3` (owner checked).
- Nothing of ours lands: no steel-etl change, and both patches are held (R3).
- 2026-12-25: round 1 done. v2 0438435e64, workspace ba4c5dfe. Gates on a build at 02fc1e6: unit 121/121, page-titles all pass, chrome-panel 418 PASS and 0 FAIL. The 16 project pages are the same in the c0c9fb6 and 02fc1e6 builds. Owner read the diff and looked at the images: good, except the next point.
- Fact: on Hone Career Skills above 480 px the card's title is one letter per line (older, SC-799, Backlog, nobody on it). Today the page title above it is the readable one, so SC-802 alone would leave that page with no readable name.
- R5: SC-799's fix goes INTO this effort, as its own commit before SC-802's, in the same patch file, so that SC-802 cannot go live without it. It does what SC-799 asks ("the title keeps a readable width and the goal text wraps"): the goal gets at most half the card's width. Owner looked at the candidate image: readable. (Scott may veto the half-width split.)
- Follow-up rulings: mid-word title breaks on two other cards at 500 and 320 px: DROPPED (one long word on a very small screen, and the break is what keeps it inside the card). chrome-panel's clearance check now passes by default on project pages: DROPPED (same on the other families; measured gap to the breadcrumb is 14 px or more). Ledger fact corrected: six other pages have project cards further down; the sixth is Imbue Weapon.
- For the push: sc345, sc346, sc782 and sc791 v2 patches are plain diffs (`git apply --index`, then commit), sc796 and sc802 are `git am`. All six apply in that order on v2 b890d08a2a.
- 2026-12-25: round 2 sent to the round 1 implementer, brief sc802-r2-fix-brief.md. Dispatcher asked not to start SC-799 separately.
- 2026-12-25: round 2 done. v2 a27716e2f4 (SC-799) + 794f070999 (SC-802) in `sc802-v2.patch`; workspace 3110d952. Unit 121/121; page-titles 19 PASS; chrome-panel 418 PASS on the second run (first run: one failure, "read-chapter keeps its own page-tier action strip", the one-off already seen and dropped on SC-796). Owner read the diff and looked at the Hone Career Skills images at 1280 and 600 px: good.
- SC-799's rule changes only Hone Career Skills and Discover Lore, everywhere they appear, of 81 cards.
- Follow-up rulings: "Discover" still breaks inside the word at 481 to 500 px: DROPPED, better than before and a narrow band. The page-tier strip e2e check that fails now and then: DROPPED as before. The DESIGN.md sentence on the half-width cap: KEPT.
- BASES moved again (SC-803, one career table): workspace 23ce40b1, steel-etl 7142049. Owner fast-forwarded the worktree. The reviewer builds there and runs the gates, which also answers the dispatcher's "re-run gates".
- Independent review dispatched, brief sc802-reviewer-brief.md.
- 2026-12-25: independent review: READY, no high or medium findings, gates pass on the reviewer's own build at 7142049 (unit 121/121, page-titles 19 PASS, chrome-panel 418 PASS, first run). The harness blocked the reviewer's report file; the main points are here. The new selectors match exactly the 16 pages of 6,705. Each selector and the SC-799 rule were taken out in turn, and page-titles fails each time.
- LOW-1: the half-width cap wraps Discover Lore's goal at some widths where it fitted before (1440 px for one). FIX ROUND with the reviewer's tried replacement, `grid-template-columns: max-content auto auto`: title and goal share the row, and the shorter one gives its spare room to the other. Owner looked at the comparison sheet: better at 1440 and 1920 px, the same at 1280. This replaces the "at most half" part of R5.
- LOW-2: long words in card titles still break at 481 to 558 px (Teleportation, the nine enhancement cards), older and unchanged. TICKET, because the fix also changes the enhancement cards.
- Dropped: titles collapse at the narrowest content-width setting (44em), older, on a setting few use.
- BASES moved again (SC-369, rule tiles): workspace db791e47, steel-etl df253f3. Owner fast-forwarded the worktree. Round 3 rebuilds there.
- Round 3 delta is one CSS line the reviewer wrote and tried, plus wording. The owner checks it; no second review.
- Round 3 sent to the implementer, brief sc802-r3-fix-brief.md. LOW-2 filed as SC-804 (Backlog, Low, related to SC-802 and SC-799).
- 2026-12-25: round 3 done, on a build at df253f3. FINAL: v2 c2429abde6 (SC-799) + cd3a0a3da5 (SC-802) in `sc802-v2.patch`; workspace 6e3500af in `sc802-workspace.patch`. Unit 121/121, page-titles 20 PASS, chrome-panel 418 PASS and 0 FAIL, first run. Owner read the delta and looked at the new Hone Career Skills image.
- Ruling: at 481 to 497 px the goal also wraps to two lines on Build or Repair Road, Find a Cure, Learn From a Master and Fishing: ACCEPTED (narrow band; only Fishing's head grows, by 21 px). Told Scott.
- Owner checked: the v2 patch applies on v2 main b890d08a2a after sc345, sc346, sc782, sc791 (`git apply --index`) and sc796 (`git am`); the workspace patch applies on workspace main c277e136 after SC-796's with `git am -3`.
- READY, held: nothing to land in steel-etl or workspace. Ticket is In Progress with Needs Review. Comment sc802-comment-1.md; a note on SC-799 (sc802-comment-sc799.md). When Scott says yes: v2 patches in the order above, push (this deploys), then the workspace patches of SC-796 and SC-802 with `git am -3`, then close SC-796, SC-802 and SC-799.
