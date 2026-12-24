# SC-345 decisions ledger

Ticket: Monsters echelon lore is on `Read/bestiary/monsters/`, excluded from search there as "covered", and is on no Browse page. Worktree `/home/scott/code/steelCompendium/worktrees/sc345-search-echelon-lore`, branch `sc345-search-echelon-lore` in every submodule. Bases: steel-etl f1db0fd, workspace 8445a3d7.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow. Never deploy. A push to v2 main deploys the site, so any hand-authored v2 change is held for him.
- No comments on the ticket as of 2026-12-24.

## Measured by the owner (2026-12-24, on the committed v2 docs, built from steel-etl cb2f05c)

`sc345-gap-measure.py <docs> --list` lists book blocks whose Read heading is excluded and whose text is on no Browse page. Output: `sc345-baseline.txt`. 112 blocks, 6,512 words in total, of which:

- 82 blocks / 3,855 words on `Read/bestiary/monsters.md`, ALL inside the `### <Group>-Nth Echelon` sections of demon, rival, undead and war-dog. This is the ticket.
- 30 blocks on perks, rewards, complications and tests pages. 25 are ability blocks that Browse shows as a rendered card (different text layout, not missing); 5 are the Skills tables, which the skill card grid replaces on purpose. Read from the listing, not checked one by one. Out of scope.

## Cause

`MonsterParser` (steel-etl `internal/content/monster.go`) sets the group page body with `Section.FullBodySource()`, which skips every child that has an `@type`. The echelon sections are `@type: monster-group` containers, which produce no page of their own, so their prose is dropped from the group page in every unified output format, and the site landing never receives it. Only those four groups have echelon containers.

## Owner rulings

- R1 (2026-12-24): fix the landing, not the search rule. The group page body gains the echelon containers' own prose, and the landing shows it under the matching `## Nth Echelon` heading, above that echelon's cards. This makes "a Browse page shows its code's whole section" true again, so the coverage rule stays as it is. Rejected: narrowing coverage for `monster.group/*`, which would leave Browse readers without the text and needs a special case to avoid duplicating Soul Reavers and the other sections the landing already has.
- R2: an echelon's part runs from its heading to the NEXT ECHELON heading (or the end), not to the next heading of equal level. Undead's `### Bonecage` and `### Lithgekh` sit at the same level as `### Undead-4th Echelon` but belong to it.
- R3: the echelon sub-pages (`monster/<group>/<echelon>/`) stay cards only. Showing the prose there too would put it in search twice.
- R4: no v2 commit on this branch, because landing v2 deploys. The stale SC-345 comment in `v2/site.yaml` and new search-bench cases go into a patch file in this ledger dir for the next v2 change.

## Progress

- 2026-12-24 12:52: round 1 implemented (steel-etl 50b132d, 5188942; superproject 7938921a). Report: `sc345-r1-implementer-report.md`. Owner viewed the undead 4th-echelon and search-panel screenshots: fine.
- 2026-12-24 ~13:02: reviewer cut off by a usage limit; resumed 13:42 on the same commits.
- steel-etl main moved to 8235c7b (SC-761, no file overlap); workspace main 31fe3717. NEXT after the review: implementer rebases both, reruns the gates, then land-ready.
- 2026-12-24: review of 5188942 finished. No text loss: all 16 sections match the source, 91 of 91 restored paragraphs are in search exactly once, bench gate PASS 98.2%. The reviewer returned its report inline; its evidence is in `/tmp/claude-1000/s/281410877227/scratchpad/sc345-r1-review/`.

## Rulings on the review findings (2026-12-24)

- F1, the restored "Mournlings" link opens the wrong page: FILED as its own ticket, not fixed here. The cause is the roamlinks plugin's handling of every bare-filename link on the site (13 wrong before this change, 14 after), and the fix rewrites about 2,000 links.
- F2, no test for typed direct children: FIX NOW.
- F3, two sections for the same echelon would render in reverse order: DROPPED. No book does this, and no text is lost.
- F4 and F5, the heading pattern's assumption and "direct children only": FIX NOW, comments only.
- F6, "books'" should be "groups'" in site-builder.md: FIX NOW.
- F7, no Rival Malice card on the Rivals page: FILED. Existed before this change.
- Link and pin buttons over the search snippet, from the implementer: DROPPED. Not checked, not touched here.
- 9 files already failing gofmt: DROPPED. Not touched here.
- F1 is SC-764, F7 is SC-765. Round 2 (fixes and rebase) dispatched to the round 1 implementer; brief: sc345-r2-fix-brief.md.
- 2026-12-24: round 2 done. steel-etl f26acb1, 3495968, ddbebbd on 8235c7b. Owner read the round 2 delta (comments, one doc word, one test) and range-diff (round 1 commits unchanged by the rebase).
- Owner squashed the unpushed superproject branch to one commit, 4fe706c6 on 2f5e46de (tree identical to b1baf00c), because an older commit pinned a steel-etl sha the rebase had orphaned.
- LAND-READY. After landing: `sc345-v2.patch` still has to be applied in v2, with or after the deploy that carries this change.
- 2026-12-24: NOT land-ready any more. SC-757 landed first (steel-etl d677241, card text on Browse listings). Round 3: rebase and rerun every gate, including mkdocs and the search bench, because both changes touch Browse page building. Brief: sc345-r3-rebase-brief.md.
- 2026-12-24: round 3 done, all gates rerun and passing (bench 98.2%). Tips: steel-etl 0c6b329 on d677241, superproject 7472fbaf on bcd7645b. LAND-READY. The shas in the ticket comment (ddbebbd, 4fe706c6) are superseded; `sc345-v2.patch` is still to be applied with or after the deploy.
