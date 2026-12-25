# SC-781 round 1: implementer report

**DONE.** steel-etl `ad20ef7`, superproject `721256be` (bases 74bea46 and 83ad7b1f, which were still `origin/main` at the end). Not pushed.
`tagsBlock` now runs each tag through `stripMD`; two tests added; one CHANGELOG bullet. v2 and `site-builder.md` unchanged.
Base vs tip: data identical; docs differ in 5 lines of one page. Gates pass. Search bench #1 98.4%, gate PASS.
Scan of 6,705 built pages (19 treasure list pages): no Markdown link visible to a reader on the tip.
One by-design hit kind remains: the hidden export-source `data-src` attribute (2,186 pages).

## Change

- `steel-etl/internal/site/cards.go`: `tagsBlock` escapes `stripMD(t)`; three-line comment added.
- `steel-etl/internal/site/cards_test.go`: `TestTreasureIndexCardLinkedKeywordTag` (real `Build` path) and `TestTagsBlockPlainTags` (plain, `&`, `'`).
- `steel-etl/internal/site/project_cards_test.go`: the shared helper `buildIndexPages` now also includes `treasure/`.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`.

On unfixed code the link test failed (the card held `[Implement](../../../rule/treasure/implement.md)`) and the plain-tag test passed. Both pass with the fix.

## Comparisons (both built from the same bases)

- Data (`data/data-unified`): 37,348 files each, 0 differ.
- SCC API (`docs/api`): 3,114 files each. `v1/index.json` and `v1/scc.json` differ only in the `generated` timestamp.
- Docs (`v2/docs`): 7,336 files each, 1 differs: `Browse/treasure/leveled/implement/index.md`, lines 25, 53, 67, 81, 137. In each, the first tag goes from `[Implement](../../../rule/treasure/implement.md)` to `Implement`. Second tags are unchanged (Magic, Magic, Psionic, Psionic, Magic).
- Cards: Abjurer's Bastion, Chaldorb, Ether-Fueled Vessel, Foesense Lenses, Words Become Wonders at Next Breath.

## R3 scan

| Surface | Base | Tip |
|---|---|---|
| Built HTML, 6,705 pages | 2,191 hits on 2,187 pages | 2,186 hits on 2,186 pages |
| `span.sc-tag` visible text | 5 hits, 1 page | 0 |
| `template.sc-src` `data-src` attribute | 2,186 hits | 2,186 hits |
| `search_index.json`, 9,895 docs | 1 hit (the implement list page) | 0 |
| JSON islands (`Browse/feature/`, 1,605 records; `Bestiary/`, 556) | 0 | 0 |

- Example of the `data-src` kind, `Browse/dynamic-terrain/environmental-hazards/angry-beehive/index.html`: `... an [adjacent](../../rule/combat/adjacent.md) space without [shifting](...`.
- No other `title`, `alt`, `data-` or `aria-` attribute and no visible text matched.
- Treasure list pages covered: 19 (13 card grids and 6 folder lists: `treasure/`, the four echelons, `leveled/`), 0 hits each.
- The two kit equipment-line links seen in the older main checkout do not appear in the fresh base build.

## Gates

- `go build ./...` 0; `go vet ./...` 0.
- `gofmt -l internal cmd`: the same 8 files on base and tip, none of them touched here.
- `go test -count=1 ./...`: 8 packages ok, 1 with no test files. A `-v` run has 1,366 PASS lines, 0 FAIL, 0 SKIP.
- `steel-etl validate --scc-stable`: exit 0 on base and tip with identical output. `classification.json` holds 3,110 codes (the output itself prints no code count).
- Search bench `--gate` on the tip index: #1 98.4% (492/500), 2-3: 8, missing 0, feature/ability 103/103, all named and absent queries ok, PASS. Not run on base.
- `mkdocs build` exit 0 on both.

## Screenshots

1440x1100, served from each built site, both looked at. Base shows the raw link on Abjurer's Bastion and Chaldorb; tip shows "Implement" and "Magic" on both. Licensed fonts were not installed in either build.

- `/tmp/claude-1000/s/281410877227/scratchpad/sc781-r1-impl/base/implement-desktop.png`
- `/tmp/claude-1000/s/281410877227/scratchpad/sc781-r1-impl/tip/implement-desktop.png`

## Other artifacts (under `/tmp/claude-1000/s/281410877227/scratchpad/sc781-r1-impl/`)

- `base/{docs,site,api,data-unified,data-unified.orig}`, `tip/{docs,site,api,data-unified}` (also `tip/site.worktree`, `tip/data-unified.worktree`, moved out of the worktree at cleanup)
- `logs/docs.diff`, `logs/data.diff` (empty), `logs/api.diff`
- `logs/scan-base.{txt,json}`, `logs/scan-tip.{txt,json}`, `scripts/scan.py`
- `logs/gates.log`, `logs/gotest.log`, `logs/validate-{base,tip}.log`, `logs/bench-tip.log`
- `logs/newtests-base.log` (the failing run), `logs/newtests-tip.log`

## End state

Superproject and all eight submodules clean. `v2/site` and `data/data-unified` were moved to scratch. The HTTP servers are stopped. Ignored `.devbox/` and `.venv/` remain in the worktree.

## Drive-by fixes

None.

## Follow-ups

- `template.sc-src[data-src]` holds Markdown links on 2,186 pages. This is the export source (`internal/site/export_src.go`), inert and not shown on the page; no action seems needed.
