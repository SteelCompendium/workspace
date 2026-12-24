# SC-764 decisions ledger

Ticket: on the site, 14 links open the wrong page. Worktree `/home/scott/code/steelCompendium/worktrees/sc764-site-links-wrong-page`, branch `sc764-site-links-wrong-page` in every submodule. Bases: steel-etl 0c6b329, workspace cc969cbc, v2 pin 86f1b889.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow. This should land before his next deploy. Never deploy. A push to v2 main deploys the site, so any hand-authored v2 change is held for him as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Cause (owner read the code)

steel-etl writes a link to a page in the same folder as a bare filename, such as `[demons](index.md)`. The mkdocs `roamlinks` plugin (0.3.2, unmaintained; `v2/.venv/lib/python3.12/site-packages/mkdocs_roamlinks_plugin/plugin.py`, `AUTOLINK_RE`) walks all of `docs/` for each bare `.md`, `.png` or `.jpg` target and points the link at the LAST file of that name in directory order. That order depends on the machine. A target containing a slash is skipped.

The committed v2 docs (built from an older steel-etl) have about 2,576 bare links, 2,396 under Browse and 180 under Read, and no `[[wikilinks]]` that a grep finds. All bare links are under Browse and Read.

## Owner rulings

- R1 (2026-12-24): fix it in steel-etl, by writing these links as `./name.md`. No v2 change is needed, so it can land without deploying.
- R2: the rule covers every bare-filename link in the page bodies the site builder writes, whichever generator wrote it, not only those from `rewriteSectionLinks`. Done means no page body has a link the plugin would rewrite.
- R3: the unified data and the "copy as markdown" source text (`data-src`) do not change. The plugin does not touch either.
- R4: removing the plugin from `v2/mkdocs.yml` is separate work (a v2 change that deploys). Filed on its own after this lands clean.

## Progress
- 2026-12-24: round 1 dispatched (implementer), brief sc764-r1-implementer-brief.md. Next: independent review, brief sc764-r1-reviewer-brief.md.
- 2026-12-24 14:19: SC-765 landed (steel-etl ec86f60, workspace past fa395749). Implementer told to finish its comparison on 0c6b329, then rebase and rerun the gates on the new tip. New bases for the review: steel-etl ec86f60.
- 2026-12-24: round 1 done and rebased. steel-etl 73eea8a on ec86f60, superproject b24374e7 on 2bb00c85. The author reports 10 wrong links on the built site, not 14: the ticket's other 4 (Devil Malice, Practical Magic) are in frontmatter, which mkdocs strips. Review dispatched. The author's follow-up, 1,703 raw HTML links to missing pages, is being checked by the owner before ruling.
- 2026-12-24: ruling on the author's follow-up. The owner re-measured it with an independent script on the rebased build: 1,703 missing-page links on 21 pages. FILED as SC-769 (1,688 on 20 pages; project pages use `rewriteHrefs` where `cardHref` is needed). The other 15 are SC-768. Out of scope here: a different cause, and already live.
- R4 filed as SC-770: remove the plugin from v2, after SC-764 is live.
- 2026-12-24: SC-766 landed (steel-etl 52926cb, workspace past a2d476d6). The review keeps running on 73eea8a over ec86f60; the rebase waits for it, because the reviewer is building in the same worktree. Brief: sc764-r2-rebase-brief.md.
- 2026-12-24: SC-768 landed too (steel-etl 478caf4, workspace past 869c9f3a). Round 2 brief updated to rebase onto 478caf4; missing-page links should now be 1,688. Still waiting for the review.
- 2026-12-24: SC-762 landed (steel-etl 3c507f1, workspace past 8726c4cc). Round 2 brief updated to that base. Owner accepted the dispatcher's offer to hold other steel-etl landings until SC-764 is in.

## Rulings on the review findings (2026-12-24)

Review of 73eea8a returned inline. The code is right: all 1,931 same-folder links open the intended page, 10 targets changed on this machine and nothing else. New fact: on the LIVE site (built from v2 86f1b889, a different directory order) 45 of 1,984 bare links open the wrong page. List: `sc764-live-wrong-links.txt`.

- F1, the CHANGELOG bullet describes this machine, not the live site: FIX NOW. Owner's wording is in the round 2 message.
- F2, the docs give one machine's wrong target as the only one: FIX NOW.
- F3, the reason given for running the pass last is overstated: FIX NOW, wording only. No new test.
- F4, the regex differs from the plugin's on odd forms (space, angle brackets, colon): DROPPED. None exist in the docs, the Build-level test uses the plugin's own pattern, and SC-770 removes the plugin.
- F5, the pass also covers hand-written pages in `v2/docs`: FIX NOW, one sentence in site-builder.md.
- F6, the restore commands leave 12 untracked API files: DONE in round 2 by adding a `git clean` of `steelCompendium.github.io/docs/api/v1`.
- Round 2 (these fixes and the rebase onto 3c507f1) goes to the round 1 implementer.
- 2026-12-24: round 2 done. steel-etl ad7f048, fa4403b on 3c507f1; superproject 8988debf on 9b9da243. Every gate rerun on fa4403b and passing (bench 98.2%). The owner read the round 2 delta (docs and one comment) and the range-diff: the reviewed code commit is unchanged by the rebase. Ticket comment: sc764-comment-1.md.
- LAND-READY. No v2 change.
