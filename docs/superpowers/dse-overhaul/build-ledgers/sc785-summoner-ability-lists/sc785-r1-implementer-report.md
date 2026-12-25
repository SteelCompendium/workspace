# SC-785 round 1: implementer report

## Summary
- DONE. steel-etl `1ab4c7e`, superproject `6a7bedf8`, both on `sc785-summoner-ability-lists`; not pushed. All trees clean. No v2 change.
- `boldNums` now finds the numbers before escaping. The broken entity was the only cause: both pages are correct after the fix.
- Generated diff: the 10 expected distances on the 2 list pages, plus API `generated` timestamps. Data files identical (37,348).
- Level 1: 14 cards, card 1 split at base. Level 3: 4 source cards parsed as 10 at base, 4 after.
- All pages with cards, after: 297 pages, 1,607 cards, 0 problems, 0 broken or mistitled links. At base only the 2 Summoner pages fail.
- Gates pass: build, vet, 8/8 test packages, `validate --scc-stable`. `gofmt -l` lists 2 untouched files that are unformatted at base.

## Bases
`git fetch` at start and end: `origin/main` unchanged (steel-etl 222024e, superproject 9b52f071), so no rebase was needed. v2 86f1b88990.

## Change
- `steel-etl/internal/site/feature_index.go`: `boldNums` walks the digit runs of the original text and escapes the pieces around them; comment corrected.
- `steel-etl/internal/site/feature_index_test.go`: `TestBoldNums` (plain, apostrophe, apostrophe plus number, `&` and `<`) and `TestAbilityPrev_DistanceWithApostrophe` (rendered card).
- Without the fix: both apostrophe cases of `TestBoldNums` fail (`Summoner&#<b>39</b>;s Range`) and so does the card test. The plain and `&`/`<` cases pass, as expected. With the fix: all pass.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`.

## Gates
| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `gofmt -l internal/site` | `class_page_test.go`, `kit_page_test.go`; both unformatted at base, not touched |
| `go test -count=1 ./...` | 8/8 packages ok (`cmd/steel-etl` has no test files) |
| `validate --scc-stable` | passed; validates the Heroes source (2,980 sections, 0 unknown types) |

## Generated output, base vs after
Both builds started from the same committed v2 and API files and an empty `data/`.

| Tree | Files | Differences |
|---|---|---|
| `data-unified` | 37,348 | none |
| `api` | 3,114 | `v1/index.json`, `v1/scc.json`: the `generated` timestamp only |
| `v2/docs` | 7,336 | Summoner `level-1/index.md` and `level-3/index.md`: 10 distance values, rest of each line identical |
| built `site` | | those 2 `index.html`, and `search/search_index.json` (the entries of those 2 pages only, of 9,895) |

The 10 distances: Level 1 Call Forth, Explosive Parade, Focus Fire!, Halt!, Not Yet!, Shield!, Shields of Essence, Strike for Me; Level 3 Cavalry Call and Lead By Example (`Melee 1 or Summoner's Range`). The base Level 3 search entry held leaked card markup (`sc-prev`); after does not.

## The two pages, built HTML parsed in Brave with JavaScript off
| Page | Source cards | `<a class="sc-prev ` in HTML | `.sc-prev` elements parsed | State |
|---|---|---|---|---|
| Level 1 base | 14 | 14 | 14 | Card 1 has a stray `<b>` child, and a `<b>` wrapper in `.sc-prevs` holds the following cards |
| Level 1 after | 14 | 14 | 14 | every card matches its source |
| Level 3 base | 4 | 4 | 10 | cards 2 to 10 broken, 6 without a title, 3 card parts outside any card, 2 text nodes showing HTML |
| Level 3 after | 4 | 4 | 4 | every card matches its source |

After the fix every card is one `<a class="sc-prev …">` whose direct children are only its header, flavor, chips and foot, its parsed HTML equals the source card line, no HTML shows as text, and each href opens a page whose title equals the card's title.

Mechanism, measured: Python-Markdown 3.11.5 alone corrupts the base lines (card lines surviving verbatim: Level 1 13/14, Level 3 2/4; after: 14/14 and 4/4). The fault is in the Markdown step, not the browser.

## Every other page with cards (after)
297 built pages, 1,607 source cards, 1,607 parsed cards, 0 pages with split, emptied or escaped cards, 0 card links without a target, 0 title mismatches. The same script at base reports only the 2 Summoner pages.

## Screenshots (all viewed)
In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc785-summoner-ability-lists/`:
- `sc785-r1-level1-before.png`, `sc785-r1-level1-after.png` (7 + 7 cards in two columns)
- `sc785-r1-level3-before.png`, `sc785-r1-level3-after.png` (2 + 2)
- `sc785-r1-level3-after-390.png` (one column, no horizontal scroll)

The 390 px image was taken with the viewport set to the page height. A plain full-page capture shows the closed Settings bottom sheet in the middle of the page, a capture artifact.

## Kept for the reviewer
`/tmp/claude-1000/s/281410877227/scratchpad/sc785-r1-impl/`
- `base/` and `after/`: `data-unified/`, `api/`, `docs/`, `site/`
- `cards.cjs` (the all-pages check), `diff.py`, `search.py`, `mech.py`, `shots.cjs`
- `log/` (`gates.log`, `unit-nofix.log`, `cards-base.log`, `cards-after.log`, `diffq-*.txt`, mkdocs logs)

The worktree also holds gitignored build leftovers (`.venv`, `.devbox`, `steel-etl/classification.json`, `steel-etl/output/`).

## Drive-by fixes
None.

## Follow-ups
1. `internal/site/class_page_test.go` and `kit_page_test.go` are not `gofmt`-clean on `origin/main`.
2. The copy-link and pin buttons overlap the end of the page title: at 1440 px before and after the change, and at 390 px on Level 3 (only shot after; the change does not touch the title).
3. Nothing in the build checks that card markup survives MkDocs; this fault reached the live content silently. `cards.cjs` could be the basis of a guard.
