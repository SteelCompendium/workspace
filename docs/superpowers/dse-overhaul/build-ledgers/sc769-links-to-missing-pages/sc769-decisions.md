# SC-769 decisions ledger

Ticket: about 1,700 links on and copied from the downtime project pages open a missing page. Worktree `/home/scott/code/steelCompendium/worktrees/sc769-links-to-missing-pages`, branch `sc769-links-to-missing-pages` in every submodule. Bases: steel-etl fa4403b, workspace 3d564283, v2 pin 86f1b889.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow. This should land before his next deploy. Never deploy. A push to v2 main deploys the site, so any hand-authored v2 change is held for him as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Cause (owner read the code)

`projectProse` (`steel-etl/internal/site/project_cards.go`) turns project prose into raw HTML and converts its `.md` links with `rewriteHrefs` (`cards.go`), which does not add the extra `../` a page needs because mkdocs serves `x.md` at `x/`. `cardHref` (`ability_cards.go`) adds it. `traitInline`, used for the names and ledger fields on the same cards, already goes through `cardHref`, so those links are right.

- The Enhancement and Implement treasure rule pages (type `rule`) go through `buildProjectCardPage` too, so they have the same fault directly.
- The Heroes "Downtime Projects" chapter, and the Crafting Project and Research Project rule pages, hold copies of the project cards. `rebaseLinks` (`embed_cards.go`) moves each link from the project page to the page it is copied to, so a wrong link stays wrong. This is inferred from the code and the link shapes; the build after the fix has to confirm it.

## Measurements (owner)

`sc769-rawhref.py <docs dir>` checks the raw HTML links in the generated markdown, without mkdocs. On the fa4403b docs it finds 1,688 of 53,741 on 20 pages, the same total and pages as the check of the built HTML in SC-764. On the committed v2 docs (86f1b889, what is live) it finds 1,721 on 23 pages: 1,704 on these same 20 pages, 15 on the Beastheart companion page (SC-768, fixed), and 1 each on the Pugilist and Martial Artist kit pages (already gone at fa4403b).

## Owner rulings

- R1 (2026-12-24): fix it in steel-etl where project prose becomes HTML, using the `cardHref` rule. `rewriteHrefs` keeps its behavior for its other callers (`inlineMD`, `blockMD`), whose pages have no missing links. No v2 change is expected.
- R2: add the test the ticket suggests: on the real books, every relative link in the raw HTML the site builder writes must lead to a page that exists. It shares the build that `TestSCCAPIURLs_RealCorpus` already makes, so the suite does not get a second full build. No exceptions list: the count must be 0.
- R3: a link with one `../` too few can also land on a page that exists but is the wrong one. Those count as part of this fault, and the before-and-after comparison has to look for them.

## Progress
- 2026-12-24: ticket to Awaiting. Round 1 dispatched (implementer), brief sc769-r1-implementer-brief.md.
- 2026-12-24: SC-771 landed (steel-etl c5b4cd0, card label text in `statblock_page.go`; workspace 8eafe283). No file overlap with this fix except CHANGELOG.md. The implementer was told to finish its comparison on fa4403b, then rebase onto c5b4cd0 / 8eafe283, repeat the docs comparison and the built-site link check there, and run all gates on the rebased tip. The review will run on that tip.
- 2026-12-24: round 1 done and rebased. steel-etl f395be0 on c5b4cd0, superproject c301e3ec on 8eafe283. The author reports 1,688 missing links before and 0 after, 1,688 links changed and nothing else, all matching the page the markdown source names; R3 found no link that had opened a wrong page. This confirms the cause for all 20 pages. All gates pass. Review dispatched on this tip.
- Ruling on the author's follow-ups: (1) the new test does not check that an `#anchor` exists or that the page is the right one: DROPPED, a stated limit of the test; no changed link has an anchor. (2) `cardHref` would add `../` to a root-absolute link or an unusual scheme: DROPPED, the books have none and it is shared older code.

## Rulings on the review findings (2026-12-24)

Review of f395be0 passed and was returned inline (its harness blocked the report file). It rebuilt base and branch itself: 1,688 missing links to 0, all 1,688 changed links match the book source, 94 new targets return 200 over HTTP, nothing else changed. All gates pass.

- F1, the CHANGELOG names "Enhancement and Implement" pages, which are file names; the titles are Imbue Armor and Imbue Implement: FIX NOW. The mistake came from the owner's brief.
- F2, the new test skips the 2,161 links in the JSON behind the feature and bestiary browsers: FIX NOW, extend the test to them. Root-absolute and single-quoted links: DROPPED, a comment is enough (the builder writes no single-quoted ones).
- F3, both checks skip in a steel-etl clone without the workspace: DROPPED, older behavior and needed there.
- F4, the advice for new card renderers is wrong for index pages: FIX NOW.
- F5, the `cardHref` comment is out of date: FIX NOW.
- F6, the `handWrittenDocs` comment overstates: FIX NOW.
- F7, "enhancement" links open the Imbue Armor page because the code `rule.treasure/enhancement` sits on that heading: FILE as its own ticket. It is a question about the book's codes, not about link depth.
- F7 filed as SC-772 (Backlog, related to SC-769). No existing ticket covered it.
- 2026-12-24: round 2 dispatched to the round 1 implementer: F1, F2, F4, F5, F6. The non-test changes are comments and docs only, so the owner checks that part against the diff. The F2 test change needs the mutation result.
- 2026-12-24: round 2 done. steel-etl f5297a4 (on f395be0, on c5b4cd0), superproject 539e4911 on 8eafe283. 2,161 browser links are now checked, 0 broken, and a wrong depth there fails the test. The owner read the delta: outside the test, only comments and docs changed. Scoped re-review sent to the round 1 reviewer, who wrote none of it.
- 2026-12-24: re-review of the round 2 delta passed (returned inline). Both browser checks were confirmed by mutation, one browser at a time.
  - D1, one floor of 2,000 covers both browsers, so it stops catching a vanished browser if the feature browser ever passes 2,000 links (1,605 today), and it does not notice up to 161 lost rows: DROPPED. The test is for broken links; it works for both browsers today, and a browser with missing rows is a different fault.
  - D2, two comment lines not re-wrapped: DROPPED, cosmetic.
- LAND-READY: steel-etl f5297a4 on c5b4cd0, superproject 539e4911 on 8eafe283. No v2 change, no patch. Ticket comment: sc769-comment-1.md.
