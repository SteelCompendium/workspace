# SC-778 round 1: implementer report

## Summary

- **DONE, round 2.** steel-etl `46e96c2` on `4795fde`; superproject `26f17edd` (one commit) on `18e3b6a4`. Not pushed; v2 untouched.
- Quoted frontmatter values are decoded as YAML by one helper (`scalarValue`); `displayName` keeps the five quoted ability names as before.
- Round 2: text after a closing quote mark is kept (F1); CHANGELOG sentence corrected (F2); both branches rebased.
- Data: 0 of 37,348 files differ. API: only the `generated` timestamp.
- Docs: 32 of 7,336 files, 39 lines, identical line for line to round 1; 0 unexplained.
- Gates all pass on `46e96c2`; bench #1 98.4%; 3,110 codes on both sides.
- Sections below up to "Round 2" describe round 1 (`6dce8a8` on `13c65d5`).

## What changed (steel-etl)

- `internal/site/build.go`: `parseFrontmatterField` is now `scalarValue(rawFrontmatterField(..))`; new `scalarValue` and `displayName`.
- `internal/site/cards.go`: `parseFrontmatterList` tests the raw value for a leading `[`, reads each item with `scalarValue`, and splits inline lists with `splitInlineList` (commas inside quotes or a markdown link do not split).
- `internal/site/bestiary_cards.go`: both trims in `terrainStat` use `scalarValue`.
- R4: all 22 reads of the top-level `name` go through `displayName`. It drops the marks only when the whole name is wrapped in one pair of double quotes.
- R2: `unquote()` is deleted. All its callers wrapped decoded values, so none needed it.
- A grep for other hand stripping of quote marks found none beyond the sites above.
- R5/point 4: frontmatter values reach HTML through escaping helpers and JSON through `json.Marshal`; none reaches `yamlScalar`. The site comparison shows no attribute change.
- `docs/site-builder.md`: new section "How frontmatter values are read". `CHANGELOG.md`: one bullet at the top of Unreleased.
- Tests: `internal/site/frontmatter_test.go`. On the base code all seven behavior tests failed (log `test-on-base-code.log`). The unquoted/missing-key guard passed there, as intended.

## Docs comparison, every changed line

| Reason | Lines | Edits | Files | Before | After |
|---|---|---|---|---|---|
| Closing or surrounding quote mark restored | 34 | 87 | 30 | `meaning &#34;ice.` | `meaning &#34;ice.&#34;` |
| `''` now `'` | 14 | 33 | 12 | `can&#39;&#39;t` | `can&#39;t` |
| Musical symbol decoded | 3 | 3 | 3 | `\U0001D160♪Viras` | `𝅘𝅥𝅮♪Viras` |

Lines overlap: 23 quote only, 10 quote and apostrophe, 1 all three, 3 apostrophe only, 2 symbol only = 39. Lines outside a group: none. The built HTML pages group the same way.

All 23 distinct new strings match a whole line of `steel-etl/input/` (links and emphasis stripped), including the marks.

The ledger lists `benefit`, `effect`, `tier1`-`tier3` and `drawback` among the misread fields. None of them changes anything a reader sees.

## Pages whose visible text changes (32)

- `Browse/treasure/1st-echelon/trinket/`: the three Color Cloak cards and Displacing Replacement Bracer gain the closing mark.
- `Browse/complication/`: Host Body gains surrounding quotes; Prisoner of the Synlirii, Shattered Legacy and War Dog Collar lose doubled apostrophes.
- `Browse/feature/` (Search & Filter data island): 15 flavor lines.
- 15 ability pages under `Browse/feature/ability/`:
  - `beastheart/level-1/heart-of-the-beast`
  - `censor/level-1/arrest`, `censor/level-9/terror-manifest`
  - `conduit/level-5/penance`, `conduit/level-6/invocation-of-mystery`, `conduit/level-8/blessing-of-the-blade`
  - `shadow/level-1/i-work-better-alone`, `shadow/level-3/misdirecting-strike`
  - `summoner/level-1/rallying-cry`
  - `tactician/level-1/hammer-and-anvil`, `tactician/level-2/try-me-instead`, `tactician/level-3/stay-strong-and-focus`
  - `troubadour/level-1/choreography` (closing mark only), `troubadour/level-1/riposte`, `troubadour/level-8/radical-fantasia` (symbol only)
- Their 14 level list pages (each ability's parent folder).

13 ability lines gain surrounding quotes (the ledger estimated about 20).

## Five quoted names

Only the 32 pages above differ, so no menu, heading, card name or table row changed anywhere. No attribute changed on those pages. Search titles for Strike Now (3 entries), Thunder Mother, Ballad of the Beast, Never-Ending Hero and Fire Up the Night are identical.

## Built site and search

- 6,847 files both sides; 33 differ (32 HTML pages and `search/search_index.json`).
- Links and anchors: 661,284 internal refs both sides, 0 newly broken, 0 pages with a changed id set. My checker flags 71 refs on both sides, all `/v2/`-rooted, which it cannot resolve against the site folder.
- Search index: 9,895 entries both sides, 0 gone, 0 new, 0 title changes, 31 entries with changed text.

## Gates

| Gate | Result |
|---|---|
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | base 9 files, tip 8, none new, no touched file listed |
| `go test -count=1 ./...` | 8 packages ok (`cmd/steel-etl` has no tests) |
| `validate --scc-stable` | passed; output identical to base; 3,110 codes both |
| `bench.cjs --gate` | PASS, #1 98.4% (500 pages), all named and absent cases ok |

`site` build time: first three runs base 7.75, 7.19, 8.23 s; tip 7.00, 7.59, 8.26 s. Nine alternating runs each: base median 7.46 (6.35-7.87), tip median 7.63 (6.92-7.81).

## Behavior notes

- A quoted string that starts with a link, under a key read as a list, now returns no list (before, it was split on commas). `joinField` and the class skills line fall back to the whole string. No page has this shape today.
- A quoted value that fails to decode (for example one running onto a second line) is shown as written, with its opening mark. The comparison shows no page with one.

## Screenshots (looked at, 1440 px wide)

In `/tmp/claude-1000/s/281410877227/scratchpad/sc778-r1-impl/shots/`: `base-color-cloak-cards.png`, `tip-color-cloak-cards.png`, `base-terror-manifest.png`, `tip-terror-manifest.png`, `base-bracer-card.png`, `tip-bracer-card.png`.

## Other artifacts

Under `/tmp/claude-1000/s/281410877227/scratchpad/sc778-r1-impl/`: `base/` and `tip/` (docs, site, data, api), `logs/` (`linediff.out`, `linediff-docs.json`, `visible.out`, `links.out`, `timing.txt`, `gates.out`, `gate-*.log`, `test-on-base-code.log`), `scripts/`.

## Drive-by fixes

- `yamlScalar` now escapes a backslash (tested).
- `gofmt` alignment of the `browseItem` struct in `feature_index.go`.
- The duplicated first line of the `parseFrontmatterField` comment is gone.

## Follow-ups

- `combineFrontmatterName` writes the combined kit-ability name back into frontmatter unquoted; a name containing `": "` would make invalid YAML. Existed before; no such name today.

## Round 2

### Changes

- **F1** (`build.go`, `scalarValue`): a quoted value is now decoded as a mapping value (`k: <value>`), so text after the closing mark is no longer dropped. New test `TestScalarValue_TextAfterClosingQuoteIsKept` covers `"Fire" and "Ice"`, `'Tis the Ranger's Way` and `"Halt!" She Cried`, each through `scalarValue` and through `synthAbilityFM` + `renderAbilityCard`. All three failed both ways on `6dce8a8` (`r2/logs/f1-test-before-fix.log`). The `scalarValue` comment and the `site-builder.md` note say so.
- **F2** (`CHANGELOG.md`): the four cards now "ended without the closing quote mark (`meaning "ice.`, for example)". The rest of the bullet is unchanged.
- **Rebase:** steel-etl replayed onto `4795fde` without conflicts (`16c386f`, `46e96c2`). SC-777 adds no new hand trim or `name` read. The superproject conflicted on `CHANGELOG.md` and the steel-etl pointer; both bullets are kept, SC-778 on top. `18e3b6a4` points at steel-etl `4795fde`.

### Comparison (base `4795fde`, tip `46e96c2`, both `gen --all` + `site`)

| Output | Result |
|---|---|
| Data | 37,348 files, 0 differ |
| API | 3,113 files; `index.json` and `scc.json` differ in `generated` only |
| `classification.json` | identical |
| Docs | 7,336 files, 32 differ, 39 lines: 34 quote mark, 14 apostrophe, 3 musical symbol (overlapping), 0 unexplained |

The set of (file, old line, new line) is identical to round 1. Between rounds, base docs differ in one file and tip docs in the same one, `Read/summoner/other-summoners.md` (SC-777). The tip's built site differs from round 1's only in that page; its search index is unchanged (9,895 entries).

### Gates on `46e96c2`

| Gate | Result |
|---|---|
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | base 9 files, tip 8, none new, no touched file listed |
| `go test -count=1 ./...` | 8 packages ok |
| `validate --scc-stable` | passed, output identical to base; 3,110 codes both |
| `mkdocs build` (tip) | exit 0, 96 s |
| `bench.cjs --gate` | PASS, #1 98.4% |

No new screenshots. Generated files restored; the superproject and submodules checked are clean.

### Worth knowing for landing

- The worktree's `draw-steel-elements` checkout was fast-forwarded to `cd331874`, main's current pin, so the tree is clean and the old pin is not carried back.
- The superproject rebase printed `error: Could not read 7ae2c9d...`. That is a steel-etl commit (SC-346) which git looked for in the superproject while merging the pointer; the pointer was then set by hand and verified.

Round 2 artifacts: `/tmp/claude-1000/s/281410877227/scratchpad/sc778-r1-impl/r2/` (`base/`, `tip/`, `logs/`).
