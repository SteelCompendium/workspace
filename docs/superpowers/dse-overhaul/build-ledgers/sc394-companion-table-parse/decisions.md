# SC-394 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc394-companion-table-parse (branch sc394-companion-table-parse in every submodule)
Base: steel-etl origin/main cf6b486 (includes SC-412), superproject 048569c9.
Precondition (SC-390 landed: companions are type: statblock with frontmatter stats): MET, landed 2026-10-18, deployed.

## Ticket ask (verbatim, SC-394 description; no comments on the ticket)
> Ask: drop the table parser in favour of the frontmatter-driven island, with a before/after site diff proving `Browse/monster/companion/beastheart/**` is unchanged.

## Session note relayed by the dispatcher (2026-12-24; not a direct quote from Scott)
Scott is at work and can answer few design questions: owner makes the call wherever the ticket and conventions allow. Never deploy. Flag any v2 change in the land-ready report.

## Owner findings (2026-12-24)
- The frontmatter is link-free on purpose (SC-390), but the card shows a link in Skills on all 14 species and in the drake's Immunity ("see Elementally Attuned"). A plain frontmatter-only island would lose those 15 links, so the site would NOT be unchanged.
- Existing bug on all 14 pages: the scroll-in mini header (renderStatblockSticky) escapes the value without handling links, so readers see raw markdown, e.g. "Skills [Sneak](../../../skill/intrigue/sneak.md)".

## Owner rulings (2026-12-24)
- O1: build the companion island by calling the shared buildStatblockIsland(fm, body), then override only what is companion-specific: KindNoun stays empty (as today), the 4th meta cell is Skills, features come from the ## sections. Delete parseCompanionGrid, splitCompanionCell, companionGrid, companionLevelRe.
- O2: the 15 links are put back by matching link TEXT against the links in the page's own body (before the first "## "). No knowledge of table rows, cells or labels.
- O3: commit 1 (parser retired) must give a byte-identical site. Commit 2 fixes the raw markdown in the mini header (linkText there). Separate commits so the "unchanged" proof stands alone and the fix can be dropped on its own.
- O4: no v2 source change; generated v2/docs is not committed.

## Round 1 result (2026-12-24): steel-etl 6c2c320 (parser retired) + ca89003 (mini header), superproject f1f01694
Implementer: base vs commit 1 = 0 differing lines over 7,310 v2/docs files; commit 1 vs 2 = 16 files / 42 lines, mini header only (14 species pages, Browse class/beastheart, Read beastheart class chapter). go test 1197 -> 1200, 0 failures. Follow-ups: none.
Review dispatched (brief sc394-r1-review-brief.md).

## Review r1 (2026-12-24): LAND. 0 critical / 0 important / 2 minor / 2 nit (reviewer returned the report inline; no file)
Independently rebuilt: base vs commit 1 = 0 of 7,310 files differ; commit 1 vs 2 = 16 files / 42 lines, mini header only. Body-table edits no longer change a card, frontmatter edits do. 18 of 22 mutants killed.
Owner rulings:
- M1 (companion_statblock_test.go:257 never exercises the left word boundary or the digit check): FOLD. Both strings become "Hidebound, RawHide, Hideé, Hide2".
- M2 (overlapping link texts; one link pool shared by Skills and Immunity; Movement links): DROP. None occurs in the 14 species or the 62 skill names; accepted limits of O2.
- N1 (two untested guards, unreachable with current data): DROP.
- N2 (DESIGN.md:277 "which also embeds" reads as if it means the ## sections): FOLD.
- Test-and-wording only, so no second review; owner reads the delta.

## LAND-READY (2026-12-24): steel-etl bf10776 (6c2c320, ca89003, bf10776 on cf6b486), superproject 80508b8a (on 048569c9)
Fix round 1: M1 test line proven red on both mutants; DESIGN.md reworded. go test 1200/0/0. Owner read the delta. All four repos clean, 0 behind main. No v2 change. Ticket comment: sc394-c1-land-ready.md.
