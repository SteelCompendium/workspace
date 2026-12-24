# SC-452 implementer report, round 1

**Status: DONE.** steel-etl `f87a0ea`, superproject `1da224dc` (CHANGELOG only). Not pushed, no pointer bump.
The 4 champions now have `stamina: Your maximum Stamina` and no `flavor` in every format, books and unified.
Gates: build, vet, gofmt clean; `go test ./...` 8 packages ok, same as baseline. No new gen/site warnings.
Output diff: 61 files = 48 data, 11 site pages, 2 API files (timestamp only). No SCC code change.
Screenshots: no overflow or collision at 1280 or 390; the Stamina cell is wider and wraps to two lines.

## Change
- `steel-etl/internal/content/statblock_parse.go`: `resolveStatFootnotes`, run before the label loops. After the
  stat grid, a plain `<Label>: <text>` line naming a `SPECIAL` cell of the grid sets that cell (link-free) and is
  left out of the flavor input. `firstFlavorParagraph` is unchanged.
- `steel-etl/internal/site/statblock_page.go`: `sbDefense` drops a trailing copy of the cell's own label. It feeds
  the card, the sticky header and the preview card.
- `steel-etl/docs/statblocks.md`: one short paragraph. `CHANGELOG.md`: bullet at the top of Unreleased.

## Tests
Base: steel-etl HEAD == origin/main == fe61e56 at start (origin/main still fe61e56 at end).
7 tests added. Without the fix 5 fail (champion shape, flavor plus footnote, other label, real Summoner book,
site label trim). The other 2 pass both ways by design (SPECIAL without footnote; `Label:` prose left alone).
The label trim uses one assertion for both the trimmed value and the unchanged ones.

## BEFORE/AFTER diff
- Data, 48 files: 4 champions x 6 formats x {books/summoner, unified}. The only changed lines are `flavor` removed
  and `stamina` replaced (twice in md-dse and md-dse-linked: frontmatter and `ds-sb` block).
- md and md-linked bodies: 16 compared, 0 changed; all 16 still hold `SPECIAL` and the footnote line.
- Site, 11 pages: 4 champion pages, 4 portfolio index pages (preview cards), `Browse/class/summoner.md`,
  `Browse/feature/summoner/level-8/portfolio-champion.md`, `Read/summoner/the-summoner-class.md`. Only the
  flavor div, the Stamina value (card and sticky) and, on leaf pages, the two frontmatter keys changed.
  No file added or removed. No page holds `Stamina: Your maximum Stamina` or a `SPECIAL` cell any more.
- API `index.json`, `scc.json`: `generated` stamp only. `classification.json`, `scc-to-path.json`, `mkdocs.yml`: same.
- Schema: 8 champion JSON records (4 books, 4 unified) against data-sdk-npm `statblock.schema.json`: 0 errors.
- Logs: 0 lines matching "warn" in gen and site, before and after. The one extra AFTER gen line is
  "Registry: rebuilding from scratch for --all" (a registry existed on the second run).

## Layout (demon-lords-aspect, dark scheme, Cinzel loaded)
No cell's text leaves its box or enters a neighbour; scrollWidth == clientWidth on every cell; no page overflow.

| surface | Stamina cell width before -> after | other cells | height before -> after |
|---|---|---|---|
| card 1280 | 141 -> 150 | 131.3 -> 129 | 67.2 -> 95.1 (whole row) |
| card 390 (3 columns) | 141 -> 150 | 82.5 -> 78 | 67.2 -> 95.1 (first row) |
| preview 1280 | 137.2 -> 137.2 | 137.2 | 53 -> 75 |
| preview 390 | 109 -> 117 | 99.5 -> 95.5 | 53 -> 75 |
| sticky 1280 | 86 -> 107.5 | - | 36 -> 36 (one line) |
| sticky 390 | 71.9 -> 93.2 | - | 31.8 -> 31.8 (one line) |

"Your maximum" is two lines on the card and preview. The unequal column already happened with "SPECIAL".
Measured on the demon champion only. Card/preview shots hide the site header, settings drawer and sticky bar.

## Evidence (under /tmp/claude-1000/s/281410877227/scratchpad/sc452-impl-r1/)
- `shots/{before,after}-{1280,390}-{card,sticky,preview}.png`, `sc452-measure.json`
- `before/`, `after/` (data-unified, v2-docs, api, registry files); `sc452-diffq.txt`
- `sc452-test-baseline.log`, `sc452-test-red.log`, `sc452-test.log`, `sc452-gen-{before,after}.log`, `sc452-site-{before,after}.log`
- `site-before/`, `site-after/` (built mkdocs sites)

v2 and steelCompendium.github.io restored; `git status` clean in steel-etl, v2 and the org site. The superproject
shows only the unbumped `steel-etl` pointer. Generated data remains in the ignored `W/data/data-unified`.

## Drive-by fixes:
None.

## Follow-ups:
- A footnoted `SPECIAL` cell on an integer stat (Speed, Stability, characteristics) would omit the key from data,
  because the schema wants an integer; the text would survive only in the md body. No source does this today.
- v2 CSS: the 5-column stat row lets one long value widen its column and double the row height. Cosmetic.
- Before this change, a fresh gen + site in the worktree already differed from committed v2 `docs/` and the org
  API (unreleased work since the last deploy), so the next deploy publishes that together with this.
