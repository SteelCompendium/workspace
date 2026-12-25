# SC-314 decisions ledger

Ticket (filed from the SC-310 review): when a paragraph in a feature body is a markdown bullet list, the parsers that build `effects[]` join its lines with a space, so the `effect` string reads "- a - b - c" on one line. The ticket names `parseStatblockEffects` (statblock_parse.go) and `extractOrderedEffects` (ability.go), and says: "Fix: join the lines of a list paragraph with `"\n"` (or keep the list as its own entry) in both parsers, in one change, and regenerate the statblock golden."

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc314-effects-bullet-list-flattened`, branch `sc314-effects-bullet-list-flattened` in every submodule. Bases: steel-etl 58a0654, workspace f29263fd, v2 86f1b88990.

## Scott

- 2026-12-25 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes sensible calls, records them here and on the ticket, and flags what he may want to veto. A schema or design decision only he can make stops the work. Never deploy, tag, release, publish, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-25.
- SC-802 and SC-342 are in flight in steel-etl at the same time. Whichever lands later rebases.

## Facts (owner generated all books at the base and scanned `data/data-unified/en/unified/json` with sc314-scan.py)

- Flattened lists: 14 ability files plus the same text in 6 parent features (`extractOrderedEffects`), and war-dog-iron-priest (`parseStatblockEffects`).
- The Throne of Aan is also flattened, but by a THIRD parser the ticket does not name: `fbCollapse` in `parseRichFeature` (featureparse.go). It affects two features: `effects[]`, and also `body` ("Light of the Northern Sun") and `trailing` ("Sitting on the Throne").
- Not lists, must not change: "8 - the number of squares" and "12 - the number of squares" in bugbear-malice, and the class potency values ("[Might](…) - 1").
- The site draws its cards with its own code. Ability cards already show real lists (`renderSectionBlock`). Two pages show the flattened text to readers today: the Throne of Aan (two cards) and the War Dog Iron Priest. On the first the page is drawn from the third parser's data by `renderFbFeat` (featureblock_page.go); on the second by the site's own statblock parser (`collapseLines` in statblock_page.go, about line 573) and statblock_card.go, which puts the text in a `<p>`.
- `effect` is a plain string in the schema, and 278 published `effects[].effect` strings already contain newlines. No schema change.

## Owner rulings

- R1: join list items with "\n" inside the existing entry. The list already is its own entry whenever the book has a blank line before it, so entry count and order do not change. An item's wrapped continuation line still joins with a space.
- R2: all three data parsers follow the same rule through one shared helper. The third parser is the same fault, and leaving it out would leave the Throne of Aan wrong, which the ticket names.
- R3: the two site pages are fixed in the same change, using the list rendering the ability cards already have. Once the data has newlines, the Throne page would otherwise collapse them again.
- R4: a list marker is "- " or "* " at the start of a trimmed source line, the same rule as the site's `isListBlock`. No numbered lists.
- R5: prefer no v2 change. If the lists look wrong without CSS, save the v2 change as a patch here and do not commit it.

## Progress

- 2026-12-25: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc314-r1-implementer-brief.md.
- 2026-12-25: round 1 done, steel-etl d224a40 on 58a0654, superproject 12668865 on f29263fd. The author reports: 262 strings changed, each only by spaces becoming newlines; item counts match the book; 8/8 test packages; both site pages show real lists. Owner looked at both after images: proper bulleted lists.
- Independent review dispatched on this tip, brief sc314-r1-reviewer-brief.md.

## Rulings on the round 1 follow-ups

- R6 (list next to prose in `trailing` gets a blank line, not a space): ACCEPTED. No book text has the case.
- R7 (a card ending in a list has 38px under its last line instead of 19px): no v2 commit in this effort. The CSS patch stays here as sc314-r1-v2-list-bottom-margin.patch and is offered to Scott on the ticket. The cards read well without it.
- R8 (ability and trait cards flatten a list that directly follows prose with no blank line; a list directly under `**Effect:**` is its own entry in two parsers and not in the third): DROP unless the review finds a real case. No book has either.
- R9 ("- Area" keyword on two siege engines, Draw Steel Monsters.md lines 26593 and 26707): FOLD into the fix round. A stray marker in the source, two characters on two lines; the keyword should be "Area", as on the other siege engines.
- R10 (gofmt on untouched files): DROP, no effect.

## New base (2026-12-25, dispatcher)

- SC-342 landed: steel-etl origin/main c0c9fb6, workspace origin/main 2b295981 (CHANGELOG touched). These replace 58a0654 / f29263fd. "Rebase both onto current origin/main and re-run gates before reporting land-ready."
- R11: the review finishes on d224a40 / 12668865 first, because it builds in the worktree and a rebase would change the code under it. Round 2, by the implementer, does the rebase, R9 and any review findings together, then repeats the gates and the generated-output comparison on the new base.

## Round 1 review (2026-12-25): LAND, no blocking findings (returned inline, no report file)

Built base and tip independently: every changed string differs only by spaces becoming newlines, every list matches the book (items, order, text), 0 flattened lists left in data or site pages. The SDK's writer and reader keep the lists. 8/8 test packages. A trial rebase of steel-etl on c0c9fb6 is clean and gives the same result; the superproject will conflict in CHANGELOG.md and the pointer.
- R12 (Low 1: four fallback paths in featureblock_page.go, lines 527, 537, 542, 548, have no list test): FOLD the test into round 2.
- R13 (older, no book has the shape: a parser drops a bullet list or prose that touches a tier list with no blank line): DROP. Not reachable from any current source.
- Round 2 sent to the implementer: sc314-r2-implementer-brief.md.

## Round 2 (2026-12-25)

- Done: steel-etl b21964f + 02fc1e6 on c0c9fb6, superproject 409f570f on 2b295981. 8/8 test packages, build, vet, gofmt and validate pass. Same list changes as round 1; R9 changes only the keyword, in 29 files. Owner checked the range-diff: since the reviewed tip only the R12 test and the two R9 source lines differ, so no re-review.
- LAND-READY: steel-etl 02fc1e6 (2 commits), superproject 409f570f (pointer and CHANGELOG). No v2 commit; held optional patch: sc314-r1-v2-list-bottom-margin.patch. Ticket comment: sc314-comment-1.md. Ticket left on Awaiting for the landing.
