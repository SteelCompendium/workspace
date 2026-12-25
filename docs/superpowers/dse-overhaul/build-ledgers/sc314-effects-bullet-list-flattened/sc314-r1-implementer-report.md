# SC-314 round 1: implementer report

**DONE_WITH_CONCERNS.** steel-etl `d224a40`, superproject `12668865` (branch `sc314-effects-bullet-list-flattened`, not pushed). Bases had not moved (58a0654, f29263fd); all trees clean.
Lists now keep one item per line in all three parsers and draw as `<ul>` on the Throne of Aan and War Dog Iron Priest cards (Browse and Read).
Gates: build 0, vet 0, gofmt (touched files) clean, `go test -count=1` 8/8 ok, `validate --scc-stable` passed. Golden unchanged.
Output diff: 262 changed string values, all space-to-newline only; 0 structural differences; item counts match the book (0 mismatches).
Concerns: (1) a card ending in a list has 19px more bottom space (optional v2 patch saved, not committed); (2) two existing `* ` test expectations changed under R4.

## What changed

- `internal/content`: `IsListItemLine` and `JoinProseLine` (in `featureparse.go`) are the shared rule. `fbCollapse` (so `parseRichFeature`), `extractOrderedEffects` and `parseStatblockEffects` join through it. Tier lists untouched.
- `fbJoinTrailing`: in the spec-table case, `trailing` paragraphs still join with a space; a paragraph holding a list is set apart with a blank line. This is my call. No book text hits it today.
- `internal/site`: `renderListText`, `cardTextEl`, `sectionBodyHTML` and `renderProseBlock` (which `renderSectionBlock` now calls with `richInline`; statblock cards pass `richSb` to keep `sb-term` links). `isListBlock` uses `content.IsListItemLine`. The statblock site parser uses `collapseKeepItems`.
- A list wraps in `<div>` with the same class where the wrapper was `<p>` or `<span>`. Text without a list takes the old code path.
- Docs: note in `steel-etl/docs/statblocks.md`; CHANGELOG bullet. I also corrected the `extractOrderedEffects` comment, which wrongly said Judgment's lead-in and list share one entry (a blank line separates them).

## Existing test changed (check this)

`TestParseStatblockIslandFeature_NotAFlavorLine` had two inputs opening with `* ` (`* a *`, `* one *two*`) expected as literal text in a `<p>`. Under R4 they are list items, so they now expect `<div class="sb__feat-trailing"><ul>...`. The test's point (not a flavor line, same position) still holds. No page in the corpus changed because of it.

## Tests

One per parser (`TestAbilityParser_ListItemsKeepTheirLines`, `TestParseStatblockEffects_ListItemsKeepTheirLines`, `TestParseRichFeatures_ListItemsKeepTheirLines`) and one per card renderer (`TestStatblockCard_RendersLists`, `TestRenderFbFeat_RendersLists`). All five fail against an export of the base source with only the test files overlaid (log: `nofix.log` in scratch), and pass with the fix.

## Evidence

**Diff base vs after** (both built from clean generated trees):

| Tree | Differing files | What differs |
|---|---|---|
| data-unified | 44 JSON, 44 YAML, 124 md | strings only; md diffs are frontmatter, plus the fenced data block in 64 md-dse files (parsed and compared) |
| v2/docs | 18 md | page frontmatter; card HTML on 4 pages (Throne, Iron Priest, `Read/bestiary/dynamic-terrain.md`, `Read/bestiary/monsters.md`) |
| api | 2 JSON | `generated` timestamp only |

No files added or removed. Every changed value differs only by ' ' becoming '\n'. Changed fields: `effects[].effect`, `ability.effects[].effect`, `features[].effects[].effect`, `features[].body`, `features[].trailing`.

**Item counts** ("- " lines in the value = items in the book's list; all match; same in yaml, md, md-dse, md-linked):

| File (unified JSON) | Items |
|---|---|
| dynamic-terrain/supernatural-objects/the-throne-of-aan (body / effects / effects / trailing) | 3 / 3 / 4 / 4 |
| monster/war-dog/3rd-echelon/statblock/war-dog-iron-priest | 3 |
| feature/ability/beastheart/level-1/feral-strike | 4 |
| feature/ability/beastheart/level-6/elements-unleashed | 3 |
| feature/ability/censor/level-1/judgment | 4 |
| feature/ability/conduit/level-1/healing-grace | 4 |
| feature/ability/conduit/level-2/blessing-of-fate-and-destiny | 2 |
| feature/ability/elementalist/level-1/practical-magic | 3 |
| feature/ability/elementalist/level-2/o-flower-aid-o-earth-defend | 3 |
| feature/ability/elementalist/level-6/magma-titan | 5 |
| feature/ability/null/level-1/null-field | 3 |
| feature/ability/summoner/level-1/essence-transfer | 3 |
| feature/ability/tactician/level-1/mark | 4 |
| feature/ability/talent/level-8/rejuvenate | 3 |
| feature/ability/troubadour/level-1/dramatic-monologue | 3 |
| feature/ability/troubadour/level-8/saved-in-the-edit | 4 |
| feature/censor/level-1/judgment (parent) | 4 |
| feature/conduit/level-1/healing-grace (parent) | 4 |
| feature/elementalist/level-1/practical-magic (parent) | 3 |
| feature/null/level-1/null-field (parent) | 3 |
| feature/tactician/level-1/mark (parent) | 4 |
| feature/troubadour/level-1/dramatic-monologue (parent) | 3 |

**Data scan** (`sc314-scan.py ... list`): path hits before `effects[] 14, ability.effects[] 6, features[].effects[] 5, potencies 3+3, keywords 2, body 2`; after `potencies 3+3, keywords 2, body 2, features[].effects[] 2`. What remains is the ledger's not-lists (class potencies, bugbear "8 - the number") and the two siege engines' "- Area". The scan skips strings that already hold a newline, so I also counted mid-line item markers (`". - X"`) in `effect`/`body`/`intro`/`trailing`/`text`: 57 at base, 0 after.

**Site scan** of generated pages: 36 hits in 20 files before, 30 in 18 after. The 6 removed are the two lists on the Throne and the one on the Priest, each on its Browse and Read page. The rest are potencies, bugbear, "- Area" keywords and non-card markdown that the scanner picks up. No other card shows a list as text.

**Screenshots** (`mkdocs build` of the after state, 201 s, served locally; before images from the live site under `/v2/`). List indent, item gap and font match Judgment's list exactly (ul left margin 11.5px, li left margin 23px, item gap 9.2px, 18.4px). Line height is 27.6px against 28.5px, the same as the surrounding card text. No horizontal overflow at 1440 or 390.

**Bottom space:** text bottom to card bottom is 19px on the live site and 38px after, on cards that end in a list: the list's margin collapses through the wrapper `div`. The patch `sc314-r1-v2-list-bottom-margin.patch` (two CSS rules, `git apply --check` passes on v2 86f1b88990) restores 19px, measured by injecting the same CSS. Per R5 I did not commit it, because the lists themselves look right.

## Notes on the run

- `devbox` in `W/v2` created `.venv/` (ignored) and rewrote `devbox.lock`; I restored the lock.
- `validate --scc-stable` with the default config validated the Heroes book only; `gen --all` succeeded for all four.
- After the build I changed one comment in `statblock_card.go` and re-ran gofmt, build, vet and tests.
- I stopped one of my own slow diff scripts; nothing else was killed except the two local HTTP servers I started.

## Artifacts

In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc314-effects-bullet-list-flattened/`:
`sc314-r1-throne-before.png`, `sc314-r1-throne-after.png`, `sc314-r1-priest-before.png`, `sc314-r1-priest-after.png`, `sc314-r1-priest-after-390.png`, `sc314-r1-judgment-after.png`, `sc314-r1-v2-list-bottom-margin.patch`, this report.

In `/tmp/claude-1000/s/281410877227/scratchpad/sc314-r1-impl/`:
`base/` and `after/` (each: `data-unified/`, `v2-docs/`, `api/`, `steel-etl` binary, logs), `cmp.py` + `cmp.log`, `base-scan.txt`, `after-scan.txt`, `base-sitescan.txt`, `after-sitescan.txt`, `nofix.log`, `gates.log`, `mksite/`.

## Drive-by fixes

None.

## Follow-ups

1. Bottom space under a card-ending list (patch above); owner to decide.
2. Ability and trait cards still flatten a list that sits directly under a prose line with no blank line, or inside a cost entry (`ability_cards.go`, `trait_cards.go`). No page hits it today.
3. A list directly under a `**Effect:**` line with no blank line becomes a separate unlabeled entry in the ability and statblock data parsers, but stays in the labeled entry in the featureblock parser. Pre-existing difference (SC-311 territory); no case seen today.
4. Book source typo: `**- Area, Ranged, Weapon**` in `Draw Steel Monsters.md` lines 26593 and 26707 publishes a "- Area" keyword (arrow-launcher, catapult).
5. I did not check how `draw-steel-elements` or the SDK render the new newlines in `effect`. No schema change, and published `effect` strings already held newlines.
6. `gofmt -l internal/` lists files untouched here (for example `internal/output/json.go`, `internal/pipeline/config.go`).
