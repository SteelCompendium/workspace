# SC-785 round 1: reviewer report

## Summary
- **Verdict: fix first, wording only.** The code and tests in steel-etl `1ab4c7e` are correct. The CHANGELOG bullet is not true for readers of the site.
- **The live site never had the broken layout.** Today the published Level 1 and Level 3 pages show 14 and 4 intact cards in the grid. Their only visible fault is the text `Summoner&#39;s Range`, in 10 places.
- The scrambled layout comes from building with an older Python: 3.12.8 (devbox) and 3.13.0 scramble the old output, 3.14.6 does not. CI's latest deploy used 3.15.3.
- After the fix both pages are right in a local build, and the card source survives Markdown on all three Python versions.
- `origin/main` moved during the review (SC-783): steel-etl `cb77815f`, workspace `efd981cf`. A rebase is needed. SC-783 did not touch `feature_index.go` or its test; `CHANGELOG.md` will probably conflict.
- All gates pass. The worktree is clean and restored.

## Findings

### 1. Medium, must fix: the CHANGELOG describes damage readers did not see
`CHANGELOG.md:11` (superproject `6a7bedf8`).

It says Level 3 had empty boxes, a card one letter wide and code shown as text, and that on Level 1 Call Forth was split in two with the other cards in the right column. Evidence against:
- Live pages, fetched 2026-12-24 and parsed in Brave with JavaScript off: Level 1 has 14 cards, Level 3 has 4. All 4 on Level 3 and the 4 I printed on Level 1 sit directly in `.sc-prevs`. All 18 card lines of the v2 source at `86f1b88990` appear unchanged in the live HTML.
- Same source, same Markdown 3.11.5, only Python changed (card lines that survive unchanged):

| Python | base L1 | base L3 | tip L1 | tip L3 |
|---|---|---|---|---|
| 3.12.8 (devbox) | 13/14 | 2/4 | 14/14 | 4/4 |
| 3.13.0 | 13/14 | 2/4 | 14/14 | 4/4 |
| 3.14.6 | 14/14 | 4/4 | 14/14 | 4/4 |

- "Split in two" is also wrong for the local build. At base Call Forth is one 444 px wide card with garbled distance and targets text (`sc785-r1-level1-before.png`, and the DOM).

Suggested bullet:

> - **Site: the Summoner's ability lists now read "Summoner's Range".** On Browse > Features > Abilities > Summoner, ten cards on the Level 1 and Level 3 pages, such as Call Forth and Cavalry Call, showed the distance as `Summoner&#39;s Range` (SC-785)

The ledger and the ticket carry the same description, so the closing comment should be corrected too.

### 2. Low, older than this change: search highlighting breaks entities
`v2/docs/javascripts/sc-search-core.js:94-97` (`highlight`), also used by `snippet` at line 106. v2 is unchanged by this ticket.

The search text is still escaped, and `highlight` marks terms inside it. Searching `lt` through the real engine and index returns 325 results; 300 contain `&<mark>lt</mark>;`, so the reader sees `&lt;` instead of `<`. Searching `am` breaks 7 of 502 through `&amp;`. `prone` and `lte` break none. The word `lt` is also indexed from every `&lt;`.

Fix: decode the entities before indexing and matching, then escape the pieces around each `<mark>`. Separate ticket.

### 3. Low, older than this change: local builds do not match production
`devbox.json:5` asks for `python3@latest` but the environment gives 3.12.8; `v2/.github/workflows/ci.yml:57` uses `3.x`, which gave 3.15.3 on 2026-12-18. A local build can therefore show faults the site does not have, as here, or hide ones it does. Fix: refresh the devbox lock, or pin both to one version. Separate ticket.

### 4. Note, no action: other code sensitive to entities
- `cards.go:841` (`dirURL`) and `embed_cards.go:215,248` cut a link at the first `#`, which would also match `&#39;` in an escaped link. Not reached today: the scan below found no broken entity.
- Four pages have `&amp;amp;` in an `aria-label` of a previous/next link ("Gods & Religion", "Bestiary — Search & Filter"). Same at base.

## Answers to the brief
1. **`boldNums`: correct.** 18 hand-picked inputs, including empty, no numbers, digits against `'`, `"`, `&`, `<`, and text already holding `&#39;`, plus 500,000 random strings: removing the `<b>` tags and unescaping always gives back the input, and output equals the old function's whenever nothing needs escaping. Across the generated JSON (5,576 distance values, 162 distinct) only `Summoner's Range` and `Melee 1 or Summoner's Range` change.
2. **Pages: correct.** All 18 cards match their ability page on name, distance and targets, and every link resolves. Differences from base: 10 distances in 2 Markdown pages, their 2 HTML pages, `search_index.json`, and the `generated` timestamp in 2 API files. The 37,348 data files are identical. I compared `search_index.json` only as differing, not entry by entry.
   - Author's base output confirmed: a build from a `222024e` archive gives identical data and docs.
3. **Same fault elsewhere: none.** `boldNums` was the only Go code matching digits in escaped text. Scan of the built site (6,706 files): 12 split entities in 2 files at base, 0 at the tip. I read `richInline` and `traitInline` as they were before SC-783, which changed those files; rerun the scan after the rebase.
4. **Tests: they fail without the fix.** With the old `feature_index.go`, `TestBoldNums` and `TestAbilityPrev_DistanceWithApostrophe` fail.
5. **CHANGELOG: not true.** See finding 1.
6. **Screenshots:** the "after" images show ordinary cards, two columns at 1440 px and one at 390 px. The "before" images are real for a local build but do not show what the live site looked like. The copy-link and pin buttons cover the end of the page title before and after, as the author reported.

## Gates
`go build` 0, `go vet` 0, `go test -count=1 ./...` 0 (8 of 8 packages ok), `validate --scc-stable` 0, `mkdocs build` 0 (147 s). `gofmt -l internal/site` lists `class_page_test.go` and `kit_page_test.go`, which this change does not touch. Neither commit message has a trailer or AI attribution.

## Artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/sc785-r1-review/`:
- `tip/` (`data-unified`, `api`, `docs`, `site`), `live/` (the two live pages), `pub/` (their published source)
- `copy/internal/site/zz_review_test.go` (probes), `dom.cjs`, `live.cjs`, `scan.py`, `mech2.py`, `search.cjs`
- `log/`
