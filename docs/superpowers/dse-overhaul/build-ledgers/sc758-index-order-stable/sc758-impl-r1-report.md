# SC-758 implementer report, round 1

**Executive summary**
- Status: DONE_WITH_CONCERNS. `_index` entries now sort by name, then SCC code. Rebased onto new main, not pushed.
- Commits: steel-etl `941f3e9` (on `8bfe430`), superproject `2bff95f2` (on `98762cba`).
- Both new tests were red before the fix. build, vet and `go test ./...` are rc 0 on the rebased code.
- Real output: same 27 files, same lines in each. Moved: feature 215, statblock 38, ability 12, trait 12, all others 0.
- Concern (pre-existing, not fixed): unified output for `chapter/perks` and `chapter/rewards` collides across books, so some chapters are overwritten.

## Changes
- `steel-etl/internal/output/aggregate.go`: name, then `sccCode`, plus a two-line reason comment.
- `steel-etl/internal/output/aggregate_test.go`: helper `featureIndexLines`, `TestAggregateIndexOrdersByNameThenSCC`,
  `TestAggregateIndexOrderSurvivesAnExtraEntry` (60 entries, 6 tied names, one extra entry), `fmt` import.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`. The rebase conflicted with the SC-452 bullet; both are kept.
- steel-etl pointer: `941f3e9`. No other submodule pointer changed by these commits.

## Red output on the unfixed code (base 0a3984f)
- (a): got Aura, Blessing of Life (conduit), Blessing of Life (censor), Zeal. Wanted censor before conduit.
- (b): `adding one unrelated entry moved 8 of 60 original lines`.
- Log: `red.log`. SC-452 touches `internal/content` only, so red was not re-run on 8bfe430.

## Gates (rebased code)
- `go build ./...` rc 0, `go vet ./...` rc 0 (both logs empty).
- `go test ./... -count=1` rc 0: 9 packages ok, `cmd/steel-etl` has no test files.
- `TestAggregate*`: 5 of 5 pass.
- `gofmt -d` on the two files: 19 lines of output, all pre-existing alignment in `aggregate.go`. Not applied.
- `gen --config pipeline.yaml --all`: rc 0, 3109 classified items from 4 books.

## Real output against probe-base/run-1 (made at 0a3984f, unfixed)
No file differed in more than order, so no unfixed 8bfe430 build was needed. "Moved" is the number of line positions that differ.

| file | moved | tied names / lines | tied groups out of SCC order, before / after |
|---|---|---|---|
| feature.md | 215 | 79 / 291 | 48 / 0 |
| statblock.md | 38 | 22 / 68 | 15 / 0 |
| ability.md | 12 | 7 / 14 | 6 / 0 |
| trait.md | 12 | 9 / 18 | 6 / 0 |
| chapter.md | 0 | 2 / 5 | 0 / 0 |
| other 22 files | 0 | none | 0 / 0 |

- SCC codes were read from each linked file's `scc` frontmatter. Names are sorted in every file.
- `compare.py` ends with `failures: 1`. It is chapter.md's duplicate paths (below), not an ordering fault. The duplicate
  lines are byte-identical, so their mutual order cannot be seen, and the SCC-order check is blind inside those two groups.
- The ledger's F2 says 67 tied names in feature.md; I count 79 in both the old and the new file. The other four counts match.

## End state
- `steelCompendium.github.io/docs/api/v1` restored. `git status --short` is empty in the superproject, steel-etl and the org site.
- Generated output remains in the worktree's `data/data-unified` (not pinned).

## Drive-by fixes:
None.

## Follow-ups:
1. Unified output paths drop the book (`SCCToFilePath`), so codes from different books collide. Registry: 3109 codes, 2 colliding paths.
   `chapter/perks` is minted by beastheart and heroes; `chapter/rewards` by beastheart, heroes and summoner. The unified md and json
   files hold one book each (perks: beastheart; rewards: summoner), and `_index/chapter.md` lists the same link 2 and 3 times.
   The other unified formats use the same path function (I did not open them).
2. `internal/output/aggregate.go` is not gofmt-clean (struct field and method alignment), from before this change.

## Note
A harness reminder in my context listed `Agent`, `ToolSearch` and two Linear tools (one of them `UpdateIssue`) as used "before summary".
I see no such calls and no summary in my transcript. Flagging it because the brief forbids tracker access.

## Files
Logs and scripts, all under `/tmp/claude-1000/s/281410877227/scratchpad/sc758-impl-r1/`:
`red.log`, `green.log`, `build.log`, `vet.log`, `test.log`, `gofmt.diff`, `gen-build.log`, `gen.log`, `compare.log`, `extra.log`,
`red.sh`, `gates.sh`, `gen.sh`, `compare.py`, `extra.py`.
