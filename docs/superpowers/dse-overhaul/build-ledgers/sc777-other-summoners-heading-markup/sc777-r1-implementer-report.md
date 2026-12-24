# SC-777 round 1: implementer report

## Summary

- **DONE_WITH_CONCERNS.** steel-etl `4795fde` (base `13c65d5`), superproject `999882a`. Not pushed or landed.
- Both passes now run after `embedItemCards`. The second leaf-card walk is removed: its index matched the first (2304 entries, 0 differing) and docs are byte-identical with and without it.
- Data is identical. One docs file and one html page differ (`Read/summoner/other-summoners`). The search index is byte-identical.
- Gates pass: build, vet, tests (8 ok), 3,110 codes, bench #1 98.4%.
- Concern: with one index, a pass put back in its old spot (after the index, before embedding) changes nothing, so no test can fail there.

## Changes

- `internal/site/build.go`: the rival and retainer loops follow `embedItemCards`, ahead of `augmentClassOwnedBackLinks`. `embedItemCards` takes `leafCards`. The index invariant and pass comments are rewritten.
- `internal/site/build_test.go`: `TestBuild_EmbeddedCardsSeeSummonerRetainerAugments` is replaced by `TestBuild_SummonerCrossReferencesStayOnOwnPages` (retainer and minion, rival and minion, advancement features, a chapter that embeds four cards).
- Comments: `rival_summons.go`, `summoner_retainer.go`, `embed_cards.go`, `embed_cards_test.go`. `cards.go` mentions neither the order nor the re-walk, so it is unchanged.
- `TestEmbedItemCards_ReflectsLeafMutationAfterEarlyIndex` is kept. Its comment described the re-walk as `Build`'s fix; it now says the index is a snapshot.
- `docs/site-builder.md`: timing for both passes, and a short "One index, taken once" paragraph.
- `CHANGELOG.md`: one bullet at the top of Unreleased.

## Test must fail when a pass moves back

Run on a scratch copy of the source (`mutate.py`, output in `mutrun.out`).

| Pass | Where it was moved | Result | Chapter page carries |
|---|---|---|---|
| rival | before the leaf-card index | fails | `## Summons`, `sb-backlink` |
| rival | old spot, second walk restored | fails | `## Summons`, `sb-backlink` |
| rival | old spot, one index | passes | nothing |
| retainer | before the leaf-card index | fails | `## Summons`, `## Advancement Features`, `sb-backlink` |
| retainer | old spot, second walk restored | fails | same three |
| retainer | old spot, one index | passes | nothing |

The "passes" rows are correct behavior. With both passes in the old spot and one index, a real-corpus build gives docs identical to the new build (`oldspot.diff` is empty).

The new test also failed on the unchanged base code with all three strings.

## Builds (both on `13c65d5`)

| Comparison | Result |
|---|---|
| `data` | 37,348 files, 0 differing |
| `v2/docs`, second walk on vs off | 7,336 files, 0 differing |
| `v2/docs`, base vs new | 7,336 files, only `Read/summoner/other-summoners.md` differs |
| `v2/site` | 6,847 files (6,705 html), only `Read/summoner/other-summoners/index.html` differs |
| search index | 9,895 entries both, byte-identical |
| literal `## ` in rendered text (code excluded) | base 1 page with 6 hits, new 0 pages |

Removing 1 `## Advancement Features` section, 5 `## Summons` sections and 17 `sb-backlink` elements from the base page gives the new page exactly. 3 of the 17 links (retainer minions) each took a following blank line with them; the 14 rival ones sit inside the card.

## Gates

- `go build ./...` 0, `go vet ./...` 0.
- `gofmt -l internal cmd`: 9 files, the same list as the base, none newly unformatted by this change. The list includes `internal/site/class_page_test.go`, `feature_index.go`, `kit_page_test.go`, none of them touched.
- `go test -count=1 ./...`: 8 packages ok (rerun on the final source before commit).
- `validate --scc-stable`: passed; registry holds 3,110 codes. Data is identical between builds.
- Search bench `--gate`: PASS, #1 98.4% (492 of 500), 0 missing.

## Screenshots (1400px, light)

Served from copies of W's two builds by the script's own server on ephemeral ports; the served chapter page matched the file on disk.

- Browse `devil-detective` and `rival-summoner`: base and new PNGs are byte-identical.
- Chapter: in the new shots the advancement features heading and the Skeleton heading follow the stat block directly. The gap after a card is 35px before an H6 and 45px before an H5 throughout the chapter, and 65px before the "Rival Summoner" H2, as in the base.

## State of the worktree

`v2`, `steelCompendium.github.io` and `steel-etl` are clean. The `gen` run left untracked files under `steelCompendium.github.io/docs/api/v1/` (that repo was clean before), removed with `git clean` on that folder only. Ignored build output (`data/`, `classification.json`) is left in place.

## Artifacts

All under `/tmp/claude-1000/s/281410877227/scratchpad/sc777-r1-impl/`:

- `base/`, `new/` (data, docs, site); `rewalk/docs`, `oldspot/docs`
- `shots/` (`base-*.png`, `new-*.png`, `followup-*.png`)
- `compare.py`, `compare.log`, `other-summoners.diff`
- `mutate.py`, `mutrun.out`, `oldspot.diff`
- `gates.out`, `precommit.out`, `bench-new.log`, `g-validate.log`, `g-test.log`

## Drive-by fixes

In `steel-etl/docs/site-builder.md` (named in the commit message):

- the rival tree is `monster/rival`, not `monster/rivals`;
- the rival and class-owned back-links are inserted as the card's first child, not before the card (`firstCardOpenEnd`, not `firstCardMarker`).

## Follow-ups

- The retainer minions' "Summoned by" line sits above the card (Gorrre, Razor, Violent), while rival minions have it inside the card. `summoner_retainer.go` inserts it before `.sb-wrap`, which the comment in `rival_summons.go` warns against. I saw no duplicate title on the Razor page (`shots/followup-razor.png`), so it is a placement inconsistency only. Changing it would move Browse output, which R3 forbids here.
- 9 files are not `gofmt`-clean at the base.
