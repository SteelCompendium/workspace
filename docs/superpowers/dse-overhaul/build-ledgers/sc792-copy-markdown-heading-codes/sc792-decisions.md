# SC-792 decisions ledger

Ticket: on a card page that contains other cards, the "MD" button (Copy as Markdown) copies headings with the site's own attributes in them, for example `## This One's Yours {data-scc="mcdm.beastheart.v1/…" data-subclass="punisher"}`. Expected: `## This One's Yours`. 243 pages have it. The nested cards need the attributes, so they are removed from the stored copy only. The ticket says: "The cost and the action type can appear only in the attributes; the fix should keep a cost in the heading, as in "(5 Focus)"."

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc792-copy-markdown-heading-codes`, branch `sc792-copy-markdown-heading-codes` in every submodule. Bases: steel-etl 4a529a4, workspace 83f1bfd8, v2 86f1b88990.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code and scanned a full build made at steel-etl 4a529a4)

- `build.go` (about line 398) captures a page's Markdown as `origBody` before the card builders replace it. `appendSourceTemplate` (`steel-etl/internal/site/export_src.go`) stores it in the page. Two readers: the MD button (`v2/docs/javascripts/sc-export.js`), and, at build time, the rule and project index cards (`sourceMarkdown`, called in `cards.go`).
- 2,277 pages store a copy. 243 have attributes on headings: 227 under Browse/feature, 14 under Browse/monster, `Browse/rule/treasure/enhancement.md` and `Browse/project/imbue-treasure.md`. 1,057 such headings. The attributes are always one `{data-scc="…" …}` block at the end of an ATX heading line, and no other `{data-` text is in any copy.
- 512 of the headings have `data-cost`, such as "5 Wrath", "1 Point", "2 Points" and one "N+ Essence". None of the 1,057 headings has a parenthetical in its visible text.
- 3 headings have `data-action-type`. Death and Violence and For the Pack! also show the action type in the ability's table. This One's Yours has no table, but the sentence above it says "you or your companion can use the following free triggered action".

## Owner rulings

- R1: in the stored copy, a heading loses its attribute block, and a `data-cost` becomes "(5 Focus)" after the name. This is how the Heroes book prints it. The Beastheart book has no cost in its headings; those copies get it too, since the cost would otherwise be lost.
- R2: the action type, subclass and subtype are dropped without replacement. The action type is stated in the text of all three pages, and the ability's own page does not add it to its copy either. "Signature" is not printed in the books' ability headings. (Scott may veto.)
- R3: only the stored copy changes. The page itself, its cards, the data files and `RenderSubtree` stay as they are. No v2 change expected.
- R4: out of scope: 14 `<!-- @type: … -->` comments in the copies of the summoner fixture pages. They come from the data files, which have them too, so the fix belongs there. FILED as SC-795 (Backlog, Low, related).

## Progress

- 2026-12-24: ticket to Awaiting, worktree created.
- 2026-12-24: round 1 dispatched (implementer), brief sc792-r1-implementer-brief.md. Reviewer brief written: sc792-r1-reviewer-brief.md.
- SC-791 is in progress in steel-etl at the same time. Whichever lands second rebases; CHANGELOG.md is the likely conflict.
- 2026-12-24: round 1 done, steel-etl 3d2b49c on 4a529a4, superproject cd0174d3 on 83f1bfd8. The author reports: all gates pass; stored copies with `{data-` 243 -> 0; 1,057 headings changed, 512 with a cost; nothing else in the output changed; the MD button read back in a browser on three pages. Independent review dispatched on this tip, brief sc792-r1-reviewer-brief.md.
- Two Revenant headings read "Previous Life: 1 Point (1 Point)" and "Previous Life: 2 Points (2 Points)" in the copy. The Heroes book source has them exactly so. DROPPED.

## Review of round 1 (2026-12-24)

Independent review of 3d2b49c / cd0174d3: LAND after one CHANGELOG correction. Its own scan and rebuild confirm the author's numbers: no site code left in any of the 2,277 copies, 512 costs right, nothing else in the output changed. It clicked the button on all the pages. It returned its report as a message, so there is no report file.

- R5: 241 of the 243 changed pages have the button; Imbue Treasure (project) and Enhancement (rule) store a copy but have none. FIX ROUND: the CHANGELOG says 241. (Read "243 pages" above as stored copies.)
- R6: site-builder.md says the finished pages keep the attributes; mostly they do not. FIX ROUND.
- R7: the pattern misses attribute names with a digit or underscore, and one test comment claims too much. FIX ROUND.
- R8: project pages have no MD or PNG button at all (`sc-chrome.js` does not list their card). Older. FILED as SC-796 (Backlog, Low, related to SC-298).
- The fix round goes to the implementer. The reviewer prescribed each edit and asked for no second review; the owner checks the delta, and the site output must stay byte-identical.
- 2026-12-24: fix round done, steel-etl 58a0654 on 4a529a4, superproject 261e4e9c on 83f1bfd8 (both bases still origin/main). Gates pass again; the site and data output is identical to the reviewed build. Owner read the delta: exactly R5 to R7.
- LAND-READY: steel-etl 58a0654, superproject 261e4e9c. No v2 change. Ticket comment: sc792-comment-1.md. If SC-791 lands first, rebase; CHANGELOG.md is the likely conflict.
