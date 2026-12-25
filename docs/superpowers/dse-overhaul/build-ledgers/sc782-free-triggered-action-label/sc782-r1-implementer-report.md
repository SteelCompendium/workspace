# SC-782 round 1: implementer report

**DONE_WITH_CONCERNS.** Current tips after round 2: steel-etl `222024e`, superproject `c6520d1c` (on 88c43e9 and 100b0db4), v2 change in `sc782-v2.patch`. Nothing pushed.
- R1 to R3, R10, R12 and R13 done. 19 free triggered actions and 4 free maneuvers now carry the right label.
- Gates on 222024e: build, vet, 8 packages, validate pass; node 123/123. All trees clean.
- Open and filed by the owner: title squeeze on wide screens (SC-786), broken Summoner list cards (SC-785), nested "Main Action" (SC-787).
- The sections before "Round 2" describe round 1 (251848c; comparison on ad20ef7) and count 18 free triggered actions.

## Changes

- `ability_cards.go`: `actionInfo` has a `Free Maneuver` case (key `maneuver`); comment added.
- `feature_index.go`: `browseItem.ActionLabel` (`action_label`, omitempty), set only when `actionInfo`'s label differs from `actionByKey`'s; `renderAbilityPrev` prints it. Comments updated.
- Tests: `TestActionInfo_GeneratedActionTypes`, `TestExtractPreviewItem_ActionLabel`.
- Patch: `abilityCard` prints `it.action_label || a.label` (escaped), item-shape comment, new `tests/steel-feature-browser-card.test.js`.
- `CHANGELOG.md`: one bullet, no claim about Search & Filter.
- Docs: nothing in `steel-etl/docs/site-builder.md` or `v2/.repo-docs/` is made wrong; no edit.

## Bases

- Main moved twice during the round (SC-781, then SC-779). Final: steel-etl 88c43e9, superproject 100b0db4; a last fetch showed neither had moved past them.
- The only rebase conflicts were CHANGELOG.md (both bullets kept, this one on top) and the steel-etl pointer.
- 100b0db4 also moves the `draw-steel-elements` pin, so I fast-forwarded that submodule's ticket branch to 484c31e4 (it had no commits of its own).
- v2 `origin/main` is b890d08a2a (one home-page banner commit past the pin 86f1b88990); the patch passes `git apply --check` on both.

## Tests and gates

On the final tip (251848c):

- `go build ./...` 0; `go vet ./...` 0; `go test -count=1 ./...` 8 packages ok.
- `gofmt -l internal/site` lists `class_page_test.go` and `kit_page_test.go`, both untouched by this change.
- `validate --config pipeline.yaml --scc-stable`: passed.
- Node tests with the patch applied: 123 pass, 0 fail.

Without the fix (on tip 020f68e, base ad20ef7): both new Go tests fail; node is 121 pass, 2 fail with the script change removed.

## Generated output, base against after

Base ad20ef7, after 020f68e. A first round on 74bea46 gave the same counts.

- `data/data-unified`: 0 files differ.
- SCC API: 2 files differ, `generated` timestamp only.
- Docs: 32 generated `.md` files differ (plus the copied browser script). No files added or removed.
  - 39 insertions of "Free " in a card chip, 1 of "free " in a grant phrase, 1 `data-grant` attribute. Nothing else.
  - Features page JSON: 23 of 1605 items. 22 gain `action_label`; 1 (the Time Bomb feature item) changes `grants` to "the Time Bomb free maneuver". `action` keys unchanged.
- Grant phrase: only Time Bomb, on the Shadow Level 8 feature list.
- Free triggered (18): Anticipating Strike, Arrestor Cycle, Coordinated Execution, Death Strike, Finish Them!, For the Pack!, Hesitation Is Weakness, Inertial Absorption, Instant Retaliation, Intercede, My Turn!, Pain of Your Own Making, So Gullible, Strike for Me, Synaptic Anchor, Time Loop, Too Slow, Word of Final Redemption.
- Free maneuver (4): Blitz Tactics, Distraction Tactics, Make Peace With Your God!, Time Bomb.

## Card label against page label (script, same pair)

| Input | Static cards | JSON items | Mismatches |
|---|---|---|---|
| Base, generated docs | 623 | 621 | 36 (18 cards + 18 JSON) |
| After, generated docs | 623 | 621 | 0 |
| After, built HTML | 622 | 621 | 1 (Essence Funnel, garbled markup) |
| Base, built HTML | 622 | 621 | 37 (the 36 + the same Essence Funnel) |

All 621 ability pages have a label and at least one card or JSON item.

## Browser (Brave, local server, same pair)

- "Triggered Action" chip on Search & Filter: 57 results at base and after. After: 39 "Triggered Action" + 18 "Free Triggered Action".
- Search "For the Pack": 1 result, with and without the chip. No page errors.
- For the Pack! list card at 1440 and 390: chip on one line (23 px), no overlap, no spill.

### Concern 1: wrapping

Static list cards (22 free cards), title or provenance line gaining a line against base:

| Width | Cards |
|---|---|
| 390, 768, 1280 | 0 |
| 1440 | 14 |
| 1920 | 15 |

The chip stays on one line and nothing overlaps, but the right column widens and the title column narrows. Worst case `sc782-r1-narrow-title-worst-case.png` (base already broke it as "COORDINATE / D EXECUTION"). For the Pack! itself: provenance goes from 1 line to 2.

I tried one CSS rule in the browser only (`.sc-prev .sc-head__right-deck` with `white-space:normal; max-width:9.5em`): still 12 cards gain a line at both widths, so I did not adopt it. A real fix is a card-header layout choice in v2 CSS.

Search & Filter cards (patch applied): the eyebrow above the title wraps to 2 lines on 14 more cards at 1440 (For the Pack! among them, 27 to 54 px); at 390 the count of wrapped eyebrows is unchanged (207). It does not overlap the title.

## Concern 2 and follow-ups

1. **Broken cards on two list pages (live behavior, same at base).** `boldNums` (`feature_index.go`) bolds digits after `html.EscapeString`, so "Summoner's Range" becomes `Summoner&#<b>39</b>;s Range` (10 places, both in `feature/ability/summoner/level-1` and `level-3` index pages). The built pages garble: Level 3 shows empty boxes, "Essence Funnelle", "Main Actionon" and a one-letter-wide card; Level 1 mangles Call Forth. Blitz Tactics and Distraction Tactics themselves render correctly with the new label. The garbled fragments differ between base and after because the added "Free " shifts offsets; the same cards are broken in both. Images: scratch `summoner-l3-base.png`, `summoner-l3-after.png`. Not fixed: it changes output outside this ticket's expected diff. Likely a small fix; worth its own ticket soon.
2. `SCBrowse.card` still builds the old `sc-prev__head` markup while the build-time cards use `sc-head`; the script's header comment says they are identical.

Drive-by fixes: none.

## Artifacts

In this folder: `sc782-v2.patch`, `sc782-r1-list-card.png`, `sc782-r1-list-card-mobile.png`, `sc782-r1-free-maneuver-page.png`, `sc782-r1-browser.png`, `sc782-r1-narrow-title-worst-case.png`.

`sc782-r1-browser.png` is a tall shot (1440 x 2400) with the search box, the filter rows and the result card.

In `/tmp/claude-1000/s/281410877227/scratchpad/sc782-r1-impl/`: `base2/` and `after2/` (data, docs, api: the comparison above), `base/` and `after/` (the first round on 74bea46), `docs2.diff`, `diff-analysis2.txt`, `labels2-*.txt`, `gates3.log`, `node3.log`, `e2e-all2.log`.

All trees are clean; generated files restored.

## Round 2

Main had not moved (88c43e9 / 100b0db4), so no rebase. Both commits were amended: still one in each repo.

### Changes

- `Draw Steel Beastheart.md:1534`: This One's Yours is now `@action: Free Triggered Action` (R10). Line 1724 untouched.
- `TestActionInfo_GeneratedActionTypes` compares the glyph in all 15 cases (R13). With "Free Maneuver" given glyph "Z" it fails on both Free Maneuver cases (`r2-glyph-wrong.log`); with the real glyph it passes.
- CHANGELOG bullet: "Site and data", 19, This One's Yours on its own page and in the data, and Search & Filter keeps the old labels for now (R10, R12).

### 251848c against 222024e (data and `steel-etl site`; no `mkdocs build`)

Data, 16 files, only `action_type` and `usage` changing from "Triggered Action" to "Free Triggered Action". Each path below is under both `en/books/beastheart/` and `en/unified/`:

- `json`, `yaml`, `md`, `md-dse`, `md-dse-linked`, `md-linked`: `feature/ability/beastheart/level-2/this-ones-yours.*`
- `json`, `yaml`: `feature/beastheart/level-2/this-ones-yours.*` (parent feature)

Site, 4 pages, only "Free" added:

- `Browse/feature/ability/beastheart/index.md` (class ability table)
- `Browse/feature/ability/beastheart/level-2/index.md` (list card)
- `Browse/feature/ability/beastheart/level-2/this-ones-yours.md` (frontmatter and card)
- `Browse/feature/index.md` (JSON: that item gains `action_label`)

SCC API: 2 files, `generated` timestamp only.

Card label against page label on the new docs: 623 list cards and 621 JSON items, 0 mismatches; 19 "Free Triggered Action" and 4 "Free Maneuver" pages.

### Gates on 222024e

`go build` 0, `go vet` 0, `go test -count=1 ./...` 8 packages ok, `gofmt -l internal/site` lists only the two untouched test files, `validate --config pipeline.yaml --scc-stable` passed, node 123 pass 0 fail with the patch. The patch passes `git apply --check` on v2 86f1b88990 and on v2 `origin/main` b890d08a2a. Generated files restored; all trees clean.

Logs and builds: `/tmp/claude-1000/s/281410877227/scratchpad/sc782-r1-impl/` (`r2base/`, `r2tip/`, `r2-data.diff`, `r2-docs.diff`, `gates4.log`, `node4.log`, `r2-glyph-*.log`).
