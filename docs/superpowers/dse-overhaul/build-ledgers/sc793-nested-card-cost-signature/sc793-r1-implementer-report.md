# SC-793 round 1: implementer report

## Summary

- **DONE.** R1, R2, R3 implemented; the text guess is removed (no card on the site lost a badge without it). Not pushed.
- steel-etl `4a529a4` (base `6cc440b`, still `origin/main`). Superproject `4b7375f0` (base `55808dbf`; `origin/main` moved to `55e6b33b`, no file overlap, not rebased).
- Nested ability cards: 139 badge mismatches at base, 0 after (1,872 compared). Level and action: 0 mismatches.
- Gates: build, vet, gofmt clean; 8 of 8 test packages ok; `validate --scc-stable` passed.
- Output diff: data 1,120 heading lines in 230 `md-linked` files; site 139 badges plus attributes; API timestamps. No other kind.
- At 390 px the badge takes no width from the name, but nested-card names already break mid-word there (follow-up).

## Change

- `internal/content/helpers.go`: new `sectionCost` (`@cost`, else the heading suffix), used by `ability.go`, `feature.go` and `render_subtree.go`.
- `render_subtree.go`: writes `data-subtype="<@subtype>"`.
- `internal/site/trait_cards.go`: `traitNode.subtype`, read in `parseTraitTree`, passed by `synthAbilityFM`. `signatureHint` is gone, and so is `synthAbilityFM`'s second argument (callers updated in `project_cards.go` and `frontmatter_test.go`).
- Comments corrected on `RenderSubtree`, the `trait_cards.go` header, `synthAbilityFM`, and `dataSCCHeadingRe` (`embed_cards.go`, comment only).
- No living doc lists the heading attributes; no doc changed.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`.

## Tests

- `TestRenderSubtree_StampsCostOnChildHeadings` (`@cost` alone, `@cost` over heading text, heading text alone, neither).
- `TestRenderSubtree_StampsSubtypeOnChildHeadings` (present, absent).
- `TestRenderTraitCard_NestedAbilityCostBadge` (through `RenderSubtree`: annotated cost, "Signature" with no hint, cost wins, neither, only the text says "signature").
- Changed: `TestRenderTraitCard_GrantsAbility` now stamps `data-subtype` (it relied on the guess). `TestPageBody_SubheadingsCarryDataSCC` expected `data-scc` to be the last attribute; Gouge now has `data-cost` after it.
- Against the unfixed sources (`logs/tests-without-fix.out`): all three new tests fail (four of the five badge cases; "neither" passes, as it should). With the fix they pass.

## Gates (content of `4a529a4`)

| Gate | Result |
|---|---|
| `go build ./...` | rc 0 |
| `go vet ./...` | rc 0 |
| `gofmt -l` (touched files) | no output |
| `go test -count=1 ./...` | 8 packages ok, rc 0 (`cmd/steel-etl` has no tests) |
| `validate --config pipeline.yaml --scc-stable` | "Validation passed", rc 0 (it names only the Heroes input) |
| `mkdocs build` in `v2` | rc 0, 94.69 s |

The first test run failed one test (`TestPageBody_SubheadingsCarryDataSCC`, above); the numbers are from the rerun.

## Output diff, base against after

| Set | Files / lines | Kind |
|---|---|---|
| data | 18 / 264 | `data-cost="N Ferocity"` on Beastheart headings |
| data | 156 / 574 | `data-subtype="signature"` on headings |
| data | 78 / 278 | `data-subtype="triggered"` on headings |
| data | 2 / 4 | `data-subtype="free-strike"` on headings |
| data total | 230 / 1,120 | all `md-linked` (unified 115 files, books/heroes 91, books/beastheart 24) |
| API | 2 / 2 | `generated` timestamp |
| site | 14 / 139 | card badge added (132 Ferocity in 9 files, 7 "Signature" in 7; 2 files have both) |
| site | 29 / 56 | attribute on a heading that stays in the page's Markdown (54 signature, 2 free-strike) |
| site | 56 / 56 | attribute in the copy-source `<template>` (44 cost, 69 signature, 49 triggered) |
| site total | 89 / 251 | |

A script (`classify.py`) checked that removing the added badge or attribute makes each changed line equal the old one. "Other": 0 in all three sets. No text, link, id or anchor changed. Nothing besides the cards reads a nested card's cost: no other site line differs.

## R3: with and without the guess

Built once with the attribute and the guess (`guess/`), once without the guess (`after/`): data 0 files differ, site 0 files differ, API timestamps only.

## Cross-check (`crosscheck.py`)

Nested ability cards (`article.sc-ability.sc-fil` on non-ability pages), badge, level and action against the ability's own page:

| | base | after |
|---|---|---|
| Found / compared | 1,880 / 1,872 | 1,880 / 1,872 |
| Badge mismatches | 139 | 0 |
| Level or action mismatches | 0 | 0 |

The 8 with no own page are the same at base and after: **Stop Right There** (Free Triggered Action) and **Nova** (Main Action), each on `Browse/project/imbue-treasure`, `Browse/rule/downtime/crafting-project`, `Browse/rule/treasure/imbue-weapon` and `Read/heroes/downtime-projects`. None has a badge or a level, before or after. 25 cards are joined by unique name only (a weaker join).

Nested feature and trait cards (`section.sc-trait` other than a page's own), badge and level:

- 2,936 found, 2,215 compared, 249 with a badge on either side: **0 badge mismatches** at base and after.
- 721 have no page to compare with; none of them shows a badge.
- 6 level differences, identical at base and after, from my join and not from the site: a structural "Signature Ability" heading with no page of its own matched to the Troubadour's feature of that name (4, `Read/heroes/classes`), and the "Control the Elements" table heading inside that feature matched to the feature (2, `Browse/class/summoner`, `Read/summoner/the-summoner-class`).

Statblock and featureblock entries (`sb__feat`, `fb__feat`) use another renderer and were not compared; no line of theirs changed.

## Built HTML (`htmlcheck.py`, 6,705 pages)

- `data-subtype`, `data-cost` or `{data-` as visible text: 0 pages. Search index (9,895 docs): 0.
- As real attributes: 91 elements on 30 pages. In copy-source templates: 243 pages (includes `data-cost` that predates this change).

## Screenshots (all viewed)

- `sc793-r1-class-page.png` (1440, the 5-Ferocity group): all four cards show "5 Ferocity". No overlap or squeeze.
- `sc793-r1-class-page-390.png` (390, the same group, then "One Roar and We're Back In the Fight", which sits in the level 2 group): the badge stacks under the name. No overlap. "All of You Versus All of Me" breaks as "VERSU / S", and its "Spend 1 Ferocity" text is squeezed (SC-784).
- `sc793-r1-feral-strike.png` (1440): "Signature". Fine.
- `sc793-r1-shadowmeld.png` (1440): "Signature". Fine.

Removing the added badge in the browser and measuring again (`squeeze.cjs`, all 51 badged cards on the class, Heart of the Beast and Polder pages, at 1440 and 390): no name changes width or line count, and no name box meets a slot box. `shots.out` reports 24 "overlaps" at 390; that test used font rectangles, which are taller than the line box. The box test and the zoomed images show none.

## Drive-by fixes

None.

## Follow-ups

- At 390 px the name column of a nested ability card is narrow (134 to 179 px against 228 px on the own page for the longest name), and long words break mid-word ("VERSU / S"). Older than this change.
- `internal/site/class_page_test.go` and `kit_page_test.go` are not `gofmt`-clean at the base (not touched).
- For SC-792: "Copy as Markdown" now carries `data-subtype` too, and `data-cost` on Beastheart headings.

## Artifacts

In this folder: `sc793-r1-class-page.png`, `sc793-r1-class-page-390.png`, `sc793-r1-feral-strike.png`, `sc793-r1-shadowmeld.png`.

In `/tmp/claude-1000/s/281410877227/scratchpad/sc793-r1-impl/`:

- Builds: `base/{data,api,docs}`, `after/{data,api,docs}`, `guess/{data,api,docs}`; binaries `steel-etl-base`, `steel-etl-guess`, `steel-etl-after`.
- Scripts: `build.sh`, `restore.sh`, `classify.py`, `crosscheck.py`, `htmlcheck.py`, `shots.cjs`, `squeeze.cjs`, `gates.sh`.
- Logs: `logs/gates.out`, `logs/diff-kinds.txt`, `logs/crosscheck-base.txt`, `logs/crosscheck-after.txt`, `logs/htmlcheck.txt`, `logs/tests-with-fix.out`, `logs/tests-without-fix.out`, `logs/squeeze.out`, `logs/shots.out`, `logs/mkdocs.log`.

The worktree trees are clean. `v2/site` and `data/data-unified` were removed from the worktree (the latter moved to `logs/data-moved-final`).
