# SC-346 decisions ledger

Ticket, two parts. (1) Headings inside embedded cards open empty search sections titled with the page title. (2) The Read landing pages (`Read/`, `Read/<book>/`) are searchable, and their chapter cards repeat each chapter's opening text.

Worktree `/home/scott/code/steelCompendium/worktrees/sc346-search-noise`, branch `sc346-search-noise` in every repo. Bases: steel-etl 4335c22, workspace cf0ed36b.

## Scott

- 2026-12-24 (via the dispatcher's launch message): he is at work and can answer few design questions; the owner makes the call wherever the ticket and conventions allow, and asks only when the decision is genuinely his. Never deploy. A push to v2 main deploys the site, so a hand-authored v2 change is saved as a patch in this folder and held for him.
- No comments on the ticket as of 2026-12-24.

## Facts (owner, measured on a base build of 87e1b87: `/tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-review/v2base/site`)

- Material opens an index section at every heading that has an id, even inside an element it is skipping. The embedded card's text and heading title are skipped, so the section comes out empty and takes the page's title.
- 45 sections come from headings inside embedded cards: 32 on `Read/heroes/downtime-projects/`, 13 on `Browse/rule/downtime/research-project/`. SC-773 (in 4335c22) adds 15 on the Crafting Projects page, so expect 60 at this base.
- The ticket's "about 4,400 empty sections site-wide" is a different thing. Of 4,504 empty sections, 3,659 are named features on a stat block's or ability's own page (`#sc-feat-…`), about 780 are a container page's own heading above an embedded card, and 19 are headings followed directly by another heading. They carry their real title and link to that spot. SC-306 added the feature ids for this.
- The five landing pages rank #1 today for the book titles: "the beastheart", "the summoner", "draw steel heroes", "draw steel monsters", and "books" for `Read/`. "flow of play" returns `Read/heroes/` third, below The Basics, whose text it repeats.

## Owner rulings

- R1: mark headings inside embedded cards `data-search-exclude`; keep their ids. The ticket allows either. Ids stay because section links to them may exist.
- R2: exclude the card grid on the Read landing pages, not the whole page. This departs from the ticket's `search: exclude: true`, which would also remove the pages from searches for a book's title, where they are the right first result. The ticket's complaint, the repeated chapter text, is fixed either way.
- R3: the other empty sections stay. They have real titles and lead to the named feature.
- R4: no v2 commit. New search-bench cases go into `sc346-v2.patch` for the next v2 change. The fix itself must work without any v2 change.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created. Round 1 dispatched (implementer), brief sc346-r1-implementer-brief.md.
- 2026-12-24 (dispatcher): SC-774 landed, steel-etl main is now 3134af8 and workspace main is past 3cc48515. It adds links to two book sources and changes chapter-link resolution, so both builds must be redone on 3134af8. Sent to the running implementer. The base shas at the top of this file are superseded: steel-etl 3134af8.
- 2026-12-24: round 1 done on steel-etl 3134af8 / workspace 61fedcea: steel-etl 9ae9f3f, 28a4099, superproject d141ebdc. The author reports: 60 empty entries to 0, nothing added, only the five landing entries changed, data identical, heading ids identical, all gates pass, bench 98.4% on both. The owner read the diff and looked at the "downtime projects" search panel before and after: 34 rows, mostly blank, down to 2 with text.
- R5: the author's landing boost (28a4099, `search: boost: 2` on the five landings) is ACCEPTED, subject to the review. R2 says a book's title should still find its landing first, and without the boost "the summoner" would return the chapter of the same name first, unlike today.
- Follow-up, literal `## Advancement Features` on `Read/summoner/other-summoners/`: existed before this change, a reader sees it. File a ticket.
- Review dispatched (Opus, brief sc346-r1-reviewer-brief.md).
- The literal-heading follow-up is filed as SC-777 (Backlog). The owner confirmed it on the built page: one `## Advancement Features` and five `## Summons`, on no other page.
- 2026-12-24 (dispatcher): SC-775 landed, steel-etl main is now f029984 and workspace main is past 46a97cd1. The review continues on 28a4099 / 3134af8, so the worktree is not moved under it. Round 2 (review fixes, if any) rebases onto f029984 and reruns every gate and both builds there.

## Rulings on the review findings (2026-12-24)

Review of 28a4099 / d141ebdc, returned inline: fix first, one Medium finding. The heading fix, the four book landings and the boost are sound. It rebuilt base and branch itself (identical to the author's), and showed that each part has a test that fails without it.

- F1, `Read/` holds the books' descriptions, which are on no other page, so "rulebook" and "hero book" stopped finding it: FIX NOW. New ruling R6.
- R6: `Read/index.md` goes back to exactly what the base writes, with no wrapper and no boost. The grid exclusion and the boost apply to the four `Read/<book>/` landings only. ~~R2 as applied to `Read/`~~ superseded by R6; R2 stands for the four book landings. The ticket's complaint is about chapter text, which `Read/` does not carry.
- F2, the boost docs do not mention the landings: FIX NOW. The v2 decision record goes into `sc346-v2.patch`.
- F3, headings in capitals are missed: FIX NOW, `(?i)` only. The other forms it lists: DROPPED, the site's content has none of them.
- The reviewer left open where the Monsters chapter's opening is found. The owner checked: on the Ajax the Invincible page, on base and new. Nothing lost.
- R5 is confirmed for the four book landings.
- Round 2 (fixes and the rebase onto f029984) sent to the round 1 implementer, brief sc346-r2-fix-brief.md.
- 2026-12-24: round 2 done. steel-etl 7ae2c9d, 13c65d5 on f029984; superproject 0f636630 on 97c69c75. Owner read the delta. Scoped re-review: LAND, no new findings; it rebuilt base and tip itself, byte-identical to the author's.
- LAND-READY. `sc346-v2.patch` (bench cases, one decision-record sentence) is held for Scott with `sc345-v2.patch`; they apply in either order. The fix does not need it. Ticket comment: sc346-comment-1.md. State stays Awaiting until landing.
