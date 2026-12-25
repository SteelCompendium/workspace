# SC-369 round 1: implementer report

## Round 2 (rebase after SC-803 landed)

**DONE.** steel-etl `df253f3` (on 7142049), superproject `aab08498` (on 23ce40b1). Not pushed. All trees clean. These replace `0fbb043` and `b051074c` below; neither base had moved again at the end.

- steel-etl rebased with no conflict. The superproject conflicted in `CHANGELOG.md` and the pointer, as expected: every bullet from main is kept, the SC-369 bullet is on top (it is the only line added over main), the pointer is at `df253f3`, and the subject names that sha. No trailers.
- Gates on the new tip: `go build ./...`, `go vet ./...`, `gofmt -l` (cards.go, cards_test.go) clean; `go test -count=1 ./...` exit 0, 8/8 packages ok.
- Site: `gen --all` on the new source, then both `site` builds (all exit 0, identical site logs). The base binary is round 1's: SC-803 changed only the Heroes source, no Go.
- Diff: **22 lines removed and 22 added** (Monster 9, Treasure 6, Negotiation 7) in the three `Browse/rule/*/index.md` files, nothing else. No plural tile label remains. The new base differs from round 1's base only in `Browse/career/sailor.md` and `Read/heroes/background.md` (SC-803).
- Screenshots not repeated.

In `/tmp/claude-1000/s/281410877227/scratchpad/sc369-r1-impl/`: `docs-base-r2/`, `docs-after-r2/`, `docs-r2.diff`, `gate-build-r2.out`, `gate-vet-r2.out`, `gate-fmt-r2.out`, `gate-test-r2.out`.

## Round 1

**DONE.** steel-etl `0fbb043`, superproject `b051074c`. Not pushed. All trees clean.
`ruleCard` now labels tiles with `fileToTitle(groupDir)`: Monster, Treasure, Negotiation. Page and nav titles stay plural.
Gates: build, vet, gofmt pass; `go test -count=1 ./...` 8/8 packages ok.
`v2/docs` base against after: **22** changed lines, not 21. Treasure has 6 rules (Imbue Weapon, SC-772), not 5. No other difference.
The CHANGELOG bullet says 22 rules.
The before screenshot is from a local build of the base. The live site is behind and lives under `/v2/`.

## Bases

Fetched at the start and again at the end: steel-etl `origin/main` 02fc1e6, superproject c92cc433. Neither moved.

## Change (steel-etl `0fbb043`)

- `internal/site/cards.go`: `ruleCard` calls `fileToTitle` (title-cases without `typeTitles`); comment says why not `dirToTitle`.
- `internal/site/cards_test.go`: new `TestRuleCardGroupLabelIsSingular` (monster, treasure, negotiation, dice; `dirToTitle` still plural). `TestBuildCardsContent_RuleGroupNameCollision` asserted the old "Treasures" label; updated to "Treasure".
- `docs/site-builder.md`: the `cards.go` section already said rule tiles are "labelled by their topic group"; added that it is title-cased from the directory name, not the plural `typeTitles` heading. Nothing in `DESIGN.md` or `v2/.repo-docs` describes this label.

Superproject `b051074c`: pointer bump and one `## Unreleased` bullet in `CHANGELOG.md`. Neither commit has a trailer.

## Test fails without the fix

Test written first and run against the unchanged `cards.go` (exit 1): `TestRuleCardGroupLabelIsSingular` failed for monster, treasure and negotiation (not dice), and `TestBuildCardsContent_RuleGroupNameCollision` failed.

## Gates

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `gofmt -l` (cards.go, cards_test.go) | exit 0, no files listed |
| `go test -count=1 ./...` | exit 0; 8 packages ok (`cmd/steel-etl` has no test files) |

## Site diff

One `gen --all` (exit 0), then `site --config ../v2/site.yaml` with a base binary and an after binary (both exit 0, identical logs). 22 lines removed and 22 added, all `sc-card__type`, in three files:

| File | Change | Lines |
|---|---|---|
| `Browse/rule/monster/index.md` | Monsters to Monster | 9 |
| `Browse/rule/treasure/index.md` | Treasures to Treasure | 6 |
| `Browse/rule/negotiation/index.md` | Negotiations to Negotiation | 7 |

No rule tile appears on a second page. No plural tile label is left anywhere in the after tree. Each count equals the number of rule pages in that group.

## Screenshots (1440 x 1000, both looked at)

- `sc369-r1-treasure-after.png`: after build. Title "Treasures", six tiles labelled "Treasure", nav still "Treasures".
- `sc369-r1-treasure-before.png`: `mkdocs build` of the base `v2/docs` copy. Same page, labels "Treasures".
- `sc369-r1-treasure-before-live.png` (extra): https://steelcompendium.io/v2/Browse/rule/treasure/. It has five tiles, two of them with no text, and a different body font, so it is not a like-for-like pair with the after image.

`mkdocs build`: after 250.83 s, base 222.63 s, both exit 0.

## Cleanup

Generated files restored in `v2` and `steelCompendium.github.io`. `devbox run -c W/v2` had also bumped a `plugin_version` in `v2/devbox.lock`; restored. The local HTTP servers were stopped.

## Artifacts

L = `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc369-rule-tiles-plural-group-names`
S = `/tmp/claude-1000/s/281410877227/scratchpad/sc369-r1-impl`

- `L/sc369-r1-treasure-before.png`, `L/sc369-r1-treasure-after.png`, `L/sc369-r1-treasure-before-live.png`
- `S/docs.diff`, `S/docs-base/`, `S/docs-after/`
- `S/site-base/`, `S/site-after/` (built HTML)
- `S/gate-build.out`, `S/gate-vet.out`, `S/gate-fmt.out`, `S/gate-test.out`, `S/test-fail.out`

## Drive-by fixes

None.

## Follow-ups

- The ticket and ledger say 5 treasure rules (21 in all). At this base it is 6 (22).
- The implementer brief gives the live site as `https://steelcompendium.io/`; `/Browse/rule/treasure/` there is a 404. The pages are under `/v2/`.
