# SC-762 round 1: independent review

**Verdict: LAND.** 0 critical, 0 high, 0 medium, 3 low (none blocks).
Reviewed steel-etl `67fbac6` against `ec86f60`, superproject `4c505c0d` against `2bb00c85`. Both mains are still at those bases.
Own base and head builds: data (37,336 files) and registry identical, API differs only in `generated`, 12 v2 pages differ, all expected.
12 new boxes, all from the 4 ticket sidebars. Nothing else in the four books reaches the new rule.
Text of each sidebar equals the book source word for word in all 12 places; every link resolves.
Raw `>` outside the hidden copy templates: 60 before, 0 after.
Tests fail without the fix. One mutation survives (L1).
R4 (title span) reasoning is right. No attribution trailers in the three commits.

## Findings

### L1 (low) The "every line" half of R1 has no test
`steel-etl/internal/site/trait_cards_test.go:651` (`TestRenderTraitCard_GreaterThanInProseStaysParagraph`).
Its block starts with prose, so it fails on line 1. Changing `quoted = true` to `return true` (`trait_cards.go:344`), so that only the first line decides, leaves the whole site package green.
Scenario: a later edit drops the all-lines check, and a paragraph whose first wrapped line starts with `>` becomes a box unnoticed.
Fix: in the same test, add a block `"\n> 10 is high.\nProse goes on.\n"` and assert that it has no `sc-callout`.

### L2 (low) Title rule is narrower than the wording of R1
`steel-etl/internal/site/trait_cards.go:372-383`. R1 says a bold-only first line is the title. The code needs the bold line to be its own paragraph (a `>` blank line after it).
`> **Title**` followed directly by `> body` gives a box with no title and the bold text run into the body. No text is lost.
Book sources with that shape: 0 in four books. Fix: none needed; correct the wording of R1 in the ledger.

### L3 (low) CHANGELOG leaves out the Books pages
`CHANGELOG.md:11`. The bullet is true, but the same fix shows on two Books pages: Heroes "Classes" (3 boxes) and "The Summoner Class" (1).
Optional fix: "...and on those four class pages and the class chapters under Books, ...".

## Limits of the box, seen in probes (no case in the books, no action)
- A table, a heading or a nested quote inside a quote shows its raw markdown inside the box. The base showed it raw too.
- A quote with an unquoted continuation line, and a quote indented under a list item, still show raw `>`, as before.
- A callout comment with a blank line before its quote gives an empty box and then the real box. The base gave the empty box and raw text.

## Measurements
- Source blockquotes not under a callout comment: 3,197, mostly statblock and terrain features. Asides in site output: 6 before, 18 after; the 12 new ones are the 4 sidebars, each on its feature page, class page and Books page.
- Words per sidebar: Ferocity 77, Focus 84, Drama 202, Minions 71. Links: 4, 5, 5, 0. All resolve on all 3 pages each.
- Changed pages: Browse/class/{fury,summoner,tactician,troubadour}, Browse/feature/{fury/level-1/ferocity, tactician/level-1/focus, troubadour/level-1/drama, summoner/level-1/minions}, Read/heroes/classes, Read/summoner/the-summoner-class; Essence and Formation change only by the title span.
- Index pages and card previews: identical. Search index: 9,950 entries both sides, 4 changed (the four features); only the `>` marks went (3, 3, 9, 5 to 0).
- Tests at head: vet 0, 8 packages ok. Fix reverted: 3 of the 4 new tests fail (the fourth is the prose guard). Span alone reverted: 2 fail.
- gofmt lists the same 3 untouched files as the ledger says.
- mkdocs build exit 0 for base and head.
- Browser, 11 pages x light/dark x 1280/390 px: every box inside its card, no horizontal overflow, no raw markdown. On the phone width the long titles wrap to two lines.
- LEDGER/shots looked at, except the "before" shot: boxes inside the card, titles legible. Only Ferocity has a light shot there; my own light shots of Focus, Drama and Minions are fine (fallback fonts, since outside requests were blocked).

## State
- W unchanged: only the unbumped `steel-etl` pointer, as at the start. The pointer bump is still to be made at landing.
- v2 main is one commit ahead of the pin (`b890d08a2a`, home banner), unrelated.

## Evidence
`/tmp/claude-1000/s/281410877227/scratchpad/sc762-review/`: `base/`, `head/` (builds and `site/`), `v2.diff`, `t.log` (tests, probes, mutations), `probe_used.txt`, `src.py`, `left.py`, `idx.py`, `shot.log`, `shots/`.
