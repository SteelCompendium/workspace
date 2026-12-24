# SC-768 decisions ledger

Ticket: 15 links inside the preview cards on Browse > Monsters > Companion > Beastheart open pages that do not exist. Worktree `/home/scott/code/steelCompendium/worktrees/sc768-companion-card-links`, branch `sc768-companion-card-links` in every submodule. Bases: steel-etl ec86f60, workspace 2bb00c85.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow. Never deploy. A push to v2 main deploys the site, so any hand-authored v2 change is held for him as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Cause (owner read the code)

- The stat values on a card go through `richSb` (`statblock_card.go`), which turns a markdown link into an anchor with `cardHref`. `cardHref` adds one `../` because a leaf page is served one folder deeper than its file. The preview card (`renderStatblockPreviewCard`, `statblock_preview.go`) uses the same renderers on an index page, where that extra `../` is wrong. The ticket names `statblockPreviewCard`; companions actually come through `companionPreviewCard` (`advancement_pairs.go`), and both end in `renderStatblockPreviewCard`.
- Only companions are affected because only their stat values carry links (14 Skills, plus the drake's Immunity). SC-390 made the frontmatter link-free, and `relinkFromPreamble` puts the links back for the companion's own page.
- Preview cards are not meant to hold links. The comments in `statblock_preview.go` and in v2's `steel-statblock.css` say links are stripped, and the whole-card link (`.sb-prev__link`, z-index 2) covers the card. So a mouse click on "Sneak" should already open the companion's page, and the wrong address is reached by keyboard, link checkers and crawlers. Read from the CSS, not yet tried in a browser.

## Owner rulings

- R1 (2026-12-24): preview cards drop these links and show the plain text, as they already do for feature lines. Correcting the addresses was the alternative; it would leave links a mouse cannot reach, unless v2's CSS also changed, which means a deploy. The working links stay on each companion's own page.
- R2: do it in `renderStatblockPreviewCard`, for every zone it reuses, so that no preview card can carry an inner link whichever creature it shows.
- R3: companion pages, class pages and the data do not change. No v2 source change.
- R4: no overlap with SC-764, which fixes links written as a bare filename (`index.md`). These links are raw HTML with `../`.

## Progress
- 2026-12-24: ticket moved to Awaiting. Round 1 dispatched (implementer), brief sc768-r1-implementer-brief.md. Next: independent review, brief sc768-r1-reviewer-brief.md.
- 2026-12-24: round 1 done. steel-etl 0582c97 on ec86f60, superproject 036f62e3 on 2bb00c85 (CHANGELOG only). Docs diff is the one page, 14 lines, 15 anchors, no text lost; data identical. A browser test confirmed the CSS reading: a mouse click on an old link hit the whole-card link. Independent review dispatched (sc768-r1-reviewer-brief.md).
- Ruling on the follow-up (gofmt lists 9 files unformatted before this change): DROPPED. Known baseline, no effect on output.
- 2026-12-24 (dispatcher): SC-766 LANDED. steel-etl main is 52926cb, workspace main past a2d476d6. This branch must be rebased onto both before land-ready. The reviewer is working in the worktree, so the rebase waits until it returns; it was told to review 0582c97 against ec86f60. After the rebase: the implementer reruns the gates and the before/after site diff against 52926cb.
- 2026-12-24: independent review of 0582c97 / 036f62e3: LAND. No finding above a nit. Returned inline (its harness blocks report files); evidence in `/tmp/claude-1000/s/281410877227/scratchpad/sc768-r1-review/`. It rebuilt both sides: one page differs, 14 lines, 15 anchors, same visible text; all 704 preview cards hold only the whole-card link, and every target exists.
- Ruling on the nit (site-builder.md says linked values lose their link in all shared zones; only the meta zone ever renders one): FOLD into the rebase round.
- Ruling on the reviewer's other fault (1,688 broken links in downtime project prose): already FILED as SC-769 by the SC-764 owner. Out of scope here.
- 2026-12-24: round 2 dispatched to the implementer: rebase onto steel-etl 52926cb and workspace cae85d5b, the doc nit, gates, and a new before/after site diff.
- 2026-12-24: round 2 done. steel-etl 478caf4 on 52926cb, superproject 997f585b on cae85d5b. The owner compared the steel-etl commit before and after the rebase: only the doc sentence differs, so no second review. The site diff on the new base is the same one page; all gates pass.
- LAND-READY: steel-etl 478caf4, superproject 997f585b. No v2 change. The steel-etl pointer is unbumped, for the landing. Comment posted (sc768-comment-landready.md).
