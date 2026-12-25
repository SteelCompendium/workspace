# SC-781 decisions ledger

Ticket: the first keyword tag on the leveled implement cards shows `[Implement](../../../rule/treasure/implement.md)` instead of "Implement". Follow-up from the SC-776 review (R21 there). Worktree `/home/scott/code/steelCompendium/worktrees/sc781-implement-keyword-raw-link`, branch `sc781-implement-keyword-raw-link` in every submodule. Bases: steel-etl 74bea46, workspace 83ad7b1f.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): "Scott is unavailable this session (unattended): make sensible calls yourself, record them in the ledger and ticket, and flag anything he may want to veto. Never deploy, tag, release, or push the v2 submodule (save v2 changes as a patch in the ledger dir)."
- No comments on the ticket as of 2026-12-24.

## Facts (owner, read at 74bea46)

- `treasureCard` (`steel-etl/internal/site/cards.go`) passes the `keywords` list to `tagsBlock`, which only HTML-escapes each tag. A keyword that is a link in the book source therefore prints as Markdown.
- `tagsBlock` has three callers, all in `cards.go`: class (characteristics), treasure (keywords), culture (environment, organization, upbringing).
- In the Heroes source, five treasures have the keyword as a link: lines 25406, 25448, 25469, 25490, 25511 of `input/heroes/Draw Steel Heroes.md`. A scan of the main checkout's `v2/docs/Browse` (an older build) finds the same five tags, on `Browse/treasure/leveled/implement/`, and no other tag with the fault.
- The same scan finds two kit cards with a raw link in the equipment line. The source at 74bea46 already strips that (`stripMD` in the kit card), so this is only the older build. To confirm on a fresh build.
- The other fields on the treasure card go through `stripMD` or `inlineMD`.

## Owner rulings

- R1: fix it in `tagsBlock`, with the existing `stripMD`, so every tag on every card shows plain text. The tag is not made a link: the ticket expects 'the tag reads "Implement"', and the other tags and the ability preview cards show plain keyword text.
- R2: the book source and the data stay as they are. The link in the keyword is right on the treasure's own page and in the data.
- R3: the ticket's "other treasure lists should be checked" is answered by a scan of the whole built site for Markdown link text shown to the reader, not only of the treasure lists. Other finds are reported to the owner, not fixed, unless they come from `tagsBlock`.
- R4: no v2 change is expected.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created. Round 1 dispatched (implementer), brief sc781-r1-implementer-brief.md.
- 2026-12-24: round 1 done, steel-etl ad20ef7 on 74bea46, superproject 721256be on 83ad7b1f. The author reports: data identical, five tag lines changed on the implement list page and nothing else, no raw link left in what a reader sees on any page, 19 treasure list pages covered, all gates pass, bench 98.4%.
- Follow-up `template.sc-src[data-src]` holds Markdown links on 2,186 pages: DROPPED. It is the page's Markdown export source and is meant to be Markdown.
- Independent review dispatched on this tip, brief sc781-r1-reviewer-brief.md.
- 2026-12-24: independent review of ad20ef7 / 721256be: verdict LAND, no findings (returned inline). The reviewer built base and tip itself: data identical, the same five lines, 0 visible raw links on the tip, 0 tags harmed among all 237, all gates pass, bench 98.4%.
- Follow-up: Blade of a Thousand Years (source line 25948) splits into "Magic; Light Weapon", "Medium Weapon", "or Heavy Weapon". NOT FILED, SC-295 (Backlog) already names these strings. Confirmed by the owner in source and in the built page.
- For Scott to veto: R1, the tag is plain text, not a link to the rule. Said in the ticket comment.
- LAND-READY: steel-etl ad20ef7 on 74bea46, superproject 721256be on 83ad7b1f (both still origin/main when checked). No v2 change, no patch. Ticket comment: sc781-comment-1.md. State stays Awaiting until landing.
