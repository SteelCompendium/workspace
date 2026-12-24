# SC-753 implementer report, round 1 (includes the Minion Bridge scope addition)

**Verdict: DONE.** steel-etl `ab886fb` (heading cost), `fb6b8dd` (bare cost label); superproject `5f8c65e7` (CHANGELOG only). Not pushed.
Gates: build, vet, gofmt clean; `go test ./...` 8 packages ok; 1241 passing baseline, 1249 now, 0 fail, 0 skip.
Output: only Summoner-derived content changed (21 abilities); 0 files added or removed; no SCC code added, removed or renamed.
46 changed feature JSON records validate against `feature.schema.json`; 0 warnings in gen or site logs.
steel-etl, v2 and steelCompendium.github.io are clean. Superproject shows only the unbumped `steel-etl` pointer.
origin/main of steel-etl was still `c29e442` after the last commit.

## Code
- `internal/content/helpers.go`: `costSuffixRe` accepts `N+ Word`; new exported `SplitCostSuffix`.
- `internal/content/ability.go`: cost falls back to the heading when `@cost` is absent or empty; effect labels use `IsCostLabel`.
- `internal/content/featureparse.go`: new exported `IsCostLabel` over `fbCostLabelRe`, tested on the link-stripped label.
- `internal/site/trait_cards.go`: private `traitCostSuffixRe` / `splitCostSuffix` removed.
- `internal/site/ability_cards.go`: `spend` prefix test replaced by `IsCostLabel`; folding behavior unchanged.
- `internal/site/statblock_page.go`: `sbCostLabelRe` (identical copy of the rule) removed in favor of `IsCostLabel`, for the "one shared definition" ruling. This file was not named in the addition; it produced no output change.
- `ANNOTATION-GUIDE.md`: two sentences on heading cost and `@cost` precedence (it is at the steel-etl root, not in `docs/`).
- Behavior note: an empty `@cost:` now yields no `cost` key instead of `""`. No source file has one.

## Tests
- New: `ability_cost_test.go` (cost sources, embedded ability, all-books heading guard: 381 headings), `TestSplitCostSuffix`, extra `TestCleanHeading` cases, `TestParseTraitTree_PlusCostSuffix`, `TestAbilityParser_CostLabels`, `TestBookSources_MinionBridgeEssenceCost`, `TestRenderAbilityCard_MinionBridgeEssenceCost`.
- Red before fix: `red-tests.log` (needed a behavior-neutral `SplitCostSuffix` stub so the package compiled), `red2-tests.log`.
- Pass before and after by design (guards): annotation-only and neither cost cases; negative heading cases; "Spend 1 Essence", Effect, Special, Persistent 1, Strained labels.

## Output diff, BEFORE (c29e442) against final (fb6b8dd)
303 files changed, plus `api/v1/index.json` timestamp only.

| Group | Files |
|---|---|
| api (`resolve/…/call-forth.json`, `scc.json`, `types.json`) | 3 |
| data/books/summoner: json 23, yaml 23, md 21, md-dse 21, md-dse-linked 21, md-linked 24 | 133 |
| data/unified: json 23, yaml 23, md 22, md-dse 21, md-dse-linked 21, md-linked 24 | 134 |
| etl `scc-to-path.json` | 1 |
| v2 docs: Browse 31, Read 1 | 32 |

- Commit 2 alone (after commit 1 against final): 20 files, all Minion Bridge (16 data records, plus its two Browse pages, the class page and the Read chapter). No other effect moved between name and cost.
- JSON field changes: Call Forth `name` and `metadata.item_name` to "Call Forth", `cost` "1+ Essence" (standalone and embedded `ability`); 19 abilities gain `cost`; Minion Bridge `effects[2]` has `cost` "1 Essence" and no `name` (standalone and embedded).
- md-dse call-forth: `cost: 1+ Essence`, `cost_amount: 1+`, `cost_resource: Essence`.
- Non-ability aggregates: class/summoner and chapter/the-summoner-class (md-linked heading now "Call Forth" with `data-cost="1+ Essence"`), `unified/md/_index/ability.md` (link text).
- API: name "Call Forth" in resolve, scc.json, types.json. `classification.json` identical.
- Site: page title "Call Forth"; "1+ Essence" appears once, in the card's cost slot, on the leaf, class, feature and Read pages; the ability table shows costs in the cost column; feature browser JSON has 21 changed entries (20 abilities gain `cost`, Call Forth also `name`; the Call Forth feature's `grants` text). Preview link order on the Summoner ability indexes is unchanged.
- Links: 56 call-forth links resolve before and after; no `call-forth-1…` slug anywhere. "Call Forth (1+ Essence)" no longer occurs in any output. The remaining "Call Forth (1+ Malice)" lines are Rival Summoner statblock markdown.

## Drive-by fixes
None.

## Follow-ups
- `cost_amount: 1+` is a non-numeric string in md-dse frontmatter. A search of `data-sdk-npm/src` and `draw-steel-elements/src` for `cost_amount|costAmount` found no consumer. No change made.
- v2 `steel-feature-browser.js` card splitting `1+` is already recorded in the ledger as SC-754.
- Merge note for sc705: this touches `internal/content/{ability,helpers,featureparse}.go` and `internal/site/{ability_cards,statblock_page,trait_cards}.go`.

## Evidence
All under `/tmp/claude-1000/s/281410877227/scratchpad/sc753-impl-r1/` (session scratch, not durable):
`out-before/`, `out-after2/` (final), `out-after/` (commit 1 only), `changed-before-after2.txt`, `changed-after-after2.txt`,
`baseline-gotest.log`, `baseline-gotest-v.log`, `gate-test.log`, `gate-test-v.log`, `gates.exit`, `red-tests.log`, `red2-tests.log`,
`gen-before.log`, `gen-after2.log`, `site-before.log`, `site-after2.log`, `diffout.py`, `semdiff.py`, `sitecheck.py`, `linkcheck.py`, `validate.py`.

## Round 2 (review findings LOW-1, LOW-2, LOW-3, INFO-2)

Commits: steel-etl `8402de07f7e28c20f5ef989c82c1e10786ca43e4` (tests and one comment), superproject `3bfba2e7` (CHANGELOG.md only). Not pushed, no pointer bump.

- LOW-1: changelog now says "everywhere" in the lead-in, and that the other 19 showed their cost on the class page but not in the data, on their own pages or in the ability lists.
- LOW-2: added `[Spend](scc.v1:x/y/z) 1 Essence` to `TestAbilityParser_CostLabels`.
- LOW-3: added an `empty annotation` case to `TestAbilityParser_CostSources`; the case table now takes an annotation map so it can set `@cost` to "".
- INFO-2: the `extractOrderedEffects` comment names the bare "1 Essence:" form.

Mutations (applied, run, restored; `featureparse.go` has no diff and `ability.go` differs only in the comment):

| Mutation | Result |
|---|---|
| `IsCostLabel` without `linkDisplay` | content FAIL: `TestAbilityParser_CostLabels`, the new case only; site ok |
| `ability.go` `@cost` "present" instead of "non-empty" | content FAIL: `TestAbilityParser_CostSources`, `empty annotation` only; site ok |

Gates: build, vet, gofmt (touched files) clean; `go test ./...` 8 packages ok; 1249 passing, 0 fail, 0 skip (new cases are table rows, so the count is unchanged). No gen or site run.
`git fetch origin` before committing: steel-etl origin/main still `c29e442`. No rebase.
Logs in the scratch folder: `r2-mutation-strip.log`, `r2-mutation-empty.log`, `gate-test.log`.
