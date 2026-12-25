# SC-787 round 1: implementer report

## Summary

- **DONE.** R1 to R4 implemented. steel-etl `6cc440b`, superproject `37607522`. Not pushed.
- All three wrong cards now say "Free Triggered Action"; the parent's grant phrase says "free triggered action".
- Gates: build, vet, gofmt clean; 8 of 8 test packages ok; `validate --scc-stable` passed.
- Output diff is as the ledger predicts: 18 data heading lines, 7 site files, 2 API timestamps. No other differences.
- Cross-check: 1,872 nested ability cards, 3 mismatches at base, 0 after. 8 cards have no own page to compare with.
- Superproject `origin/main` moved to `98da2973` during the work (no file overlap). Not rebased.

## Commits and bases

- steel-etl: base `4731c3a` (still `origin/main`), commit `6cc440b`.
- Superproject: base `e6334c43`, commit `37607522` (pointer and CHANGELOG). `origin/main` was `e6334c43` at the start and `98da2973` at the end (gh360: docs, a ledger folder and the `draw-steel-elements` pointer).
- Neither message has a trailer (checked with `git log --format=%B`). The four trees are clean.

## Change

- `internal/content/render_subtree.go`: writes `data-action-type="<@action>"` on a child heading.
- `internal/site/trait_cards.go`: `traitNode.actionType`, read in `parseTraitTree`, passed by `synthAbilityFM` as `action_type`, used by `singleGrantPhrase` before the table.
- Comments updated on `RenderSubtree`, the `trait_cards.go` header, `synthAbilityFM`, `singleGrantPhrase`, and `dataSCCHeadingRe` in `embed_cards.go` (comment only).
- No doc under `docs/`, `ARCHITECTURE.md`, `DESIGN.md` or `v2/.repo-docs` lists these heading attributes (dated specs and plans left as history).
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`. It is for site readers and does not mention the data headings.

## Tests

- `TestRenderSubtree_StampsActionTypeOnChildHeadings` (with and without `@action`).
- `TestRenderTraitCard_NestedAbilityActionType` (attribute without table; attribute over table; table only), checking label, `data-action` and `data-grant`.
- Without the fix: both fail; the two attribute cases fail and the table-only case passes. With it: all pass. Logs `tests-without-fix.out`, `tests-with-fix.out`.

## Gates (at `6cc440b` content)

| Gate | Result |
|---|---|
| `go build ./...` | rc 0 |
| `go vet ./...` | rc 0 |
| `gofmt -l` (5 touched files) | no output |
| `go test -count=1 ./...` | 8 packages ok, rc 0 (`cmd/steel-etl` has no tests) |
| `steel-etl validate --scc-stable` | "Validation passed", rc 0. Its output names only the Heroes input |
| `mkdocs build` in `v2` | rc 0, 186.92 s |

The gates ran on the working tree just before the commit; the after build and the site build ran on the committed tree.

## Generated output, base against after

Generated files were restored and `data/data-unified` removed between the two builds.

**Data (10 files, 18 lines; `md-linked` only).** In both `en/books/beastheart` and `en/unified`: `chapter/the-beastheart-class.md` (3 lines), `class/beastheart.md` (3), `feature/beastheart/level-2/this-ones-yours.md` (1), `level-3/7-ferocity-ability.md` (1), `level-9/9th-level-wild-nature-ability.md` (1). Each line only gains the attribute ("Free Triggered Action" for This One's Yours and For the Pack!, "Triggered Action" for Death and Violence).

**API.** `v1/index.json` and `v1/scc.json`: the `generated` timestamp only.

**Site (7 files).**

- `Browse/class/beastheart.md`, `Browse/feature/beastheart/level-2/this-ones-yours.md`, `Read/beastheart/the-beastheart-class.md`: nested card label, `data-action` main to triggered, glyph `l` to `)`, parent `data-grant`.
- `this-ones-yours.md` (level 2) also: the attribute inside its `sc-src` copy-source template.
- `level-3/7-ferocity-ability.md`, `level-9/9th-level-wild-nature-ability.md`: the attribute inside the `sc-src` template only.
- `Browse/feature/beastheart/level-2/index.md`: preview card grant phrase.
- `Browse/feature/index.md`: the same phrase in the features JSON.

## Cross-check of nested ability cards (`crosscheck.py`)

A nested ability card is an `article.sc-ability.sc-fil` on a page that is not an ability page. 621 ability pages give the own labels.

| | base | after |
|---|---|---|
| Nested cards on the site | 1,880 | 1,880 |
| Compared | 1,872 | 1,872 |
| Mismatches | 3 (This One's Yours on the three pages) | **0** |
| No own page to compare | 8 | 8 |

- Join: the card's own heading code 63, the enclosing heading's data page 1,153, the page's data page 631, unique ability name 25 (weaker join; listed as `BYNAME` in the log).
- The 8 unjoined are the imbued-treasure grants Stop Right There and Nova, on four pages each. They have no SCC code. The source tables say free triggered and main action, which is what the cards say.
- Two other markups share the `sc-ability` class. Statblock entries (`sb__feat`): the 28 that are companion abilities match their own pages; the other 5,407 have no own page. Featureblock entries (`fb__feat`, 1,184) were skipped.

## Built HTML (`htmlcheck.py`, 6,705 pages)

- Visible text containing `data-action-type` or `{data-`: 0 pages. Search index (9,895 docs): 0.
- Elements on the site carrying `data-action-type` as a real attribute: **0**. All three ability headings are replaced by cards on the site, so there is no heading left to carry it. The only copies are in the `sc-src` templates of three feature pages.
- To show the attribute does parse as an attribute, the 18 data heading lines were rendered with Python-Markdown `attr_list`: 18 of 18 became a real attribute, 0 leaked.

## Screenshots (all viewed)

- `sc787-r1-feature-page.png` (1440): nested card says "Free Triggered Action", triggered crest.
- `sc787-r1-class-page.png` (1440, cropped to the feature): the same.
- `sc787-r1-feature-page-390.png` (390): the same; no horizontal page scroll (`scrollWidth` 390). Taken with a tall viewport, because full-page capture draws the closed settings sheet over the content.

## Drive-by fixes

None.

## Follow-ups

- "Copy as Markdown" on feature pages copies the heading attribute lists (`{data-scc=… data-subclass=… data-action-type=…}`) into the user's clipboard text. Older than this change (`data-scc`, `data-subclass`, `data-cost` already go through); this adds one more attribute on three pages.
- At 390 px, the "Spend 1 Ferocity" row of the nested card squeezes its text into a narrow column, and "companions" runs past the dashed box. No CSS was touched here. I did not check whether the ability's own page does the same.

## Artifacts

All under `/tmp/claude-1000/s/281410877227/scratchpad/sc787-r1-impl/`:

- Builds: `base/{data,api,docs}`, `after/{data,api,docs}`; binaries `steel-etl-base`, `steel-etl-after`.
- Scripts: `build.sh`, `diffsum.py`, `crosscheck.py`, `htmlcheck.py`, `attrlist.py`, `shots.cjs`, `shots.sh`.
- Logs: `logs/gates.out`, `logs/validate.out`, `logs/diff-data.txt`, `logs/diff-docs.txt`, `logs/crosscheck-base.txt`, `logs/crosscheck-after.txt`, `logs/htmlcheck.txt`, `logs/mkdocs.log`.
