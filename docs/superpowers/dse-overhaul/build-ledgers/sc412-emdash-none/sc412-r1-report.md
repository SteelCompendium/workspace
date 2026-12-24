# SC-412 round 1 report

## Executive summary
- DONE, fix round included (see end). Tips: steel-etl `cf6b486`, superproject `b587d557`. Not pushed. Superproject `origin/main` has moved to `b262609f`.
- All five stat cells now drop "-", "–" and "—". Companion-only movement clean-up removed.
- build, vet, test: exit 0; 1197 PASS lines, 0 FAIL, 0 SKIP.
- Data diff: only `movement` lines removed, 31 statblocks, 372 files. Registry 3097 = 3097, same set.
- Schema: 1054/1054 statblock json pass before AND after (a dash string was already schema-valid).
- Site: 31 `movement: —` frontmatter lines, nothing else.
- Deviation: data-sdk-npm has no lockfile, so `npm ci` failed; Ajv installed in the private folder.
- One thing to weigh: the DSE plugin shows "-" instead of "—" for these 31 once the data ships.

## Shas and bases
- Bases unchanged after fetch: steel-etl `origin/main` = `cb2f05c`, superproject `origin/main` = `cbb6d421`. No rebase.
- steel-etl `8a4df30d84d76deed5a23249c9386ac84f975655`
- superproject `30328d75b5fe1a86133443a68dde2c6e09fce8ee` (docs only)

## Change
- `internal/content/statblock_parse.go`: Stamina, Size, Movement, With Captain, Free Strike Damage Type use `isDashPlaceholder`.
- `internal/content/monster.go`: redundant companion movement clean-up and comment removed.
- `internal/content/statblock_parse_test.go`: `TestParseStatblockFields_DashStringCells` (5 labels x 3 dashes, plus "Climb" and "Half-size" kept). Failed on 9 cases before the fix.
- Comment in `internal/site/statblock_page.go` and the companion paragraph in `docs/statblocks.md` corrected.
- `docs/scc-log.md`: dated 2026-12-24 entry. `CHANGELOG.md`: one bullet under Unreleased.

## Gates
1. `go build`, `go vet`, `go test ./...`: all exit 0; 8 packages ok, `cmd/steel-etl` has no tests.
2. `gen --all`, base `cb2f05c` vs `8a4df30`: 37174 files each, none added or removed. 372 files changed = 31 items x 6 formats x 2 scopes.
   - `books/summoner`: json, md, md-dse, md-dse-linked, md-linked, yaml, 31 each. No other book.
   - `unified`: the same six formats, 31 each. Same 31 items everywhere.
   - `clean` carries no such field; no change.
   - Distinct changed lines, both of them: `-movement: —` x434, `-  "movement": "—",` x62.
   - SCC API (3101 files): only the `generated` timestamp, in 2 files. `scc-to-path.json`: identical.
3. Registry: 3097 before, 3097 after, 0 added, 0 removed (heroes 1963, beastheart 241, monsters 662, summoner 231).
4. Ajv 2019-09 with `statblock.schema.json` + `feature.schema.json` (SDK copies, identical to `steel-etl/schemas`):
   - before: 6191 json files, 1054 statblocks checked, 1054 passed, 0 failed, 0 with `null`, 62 with dash movement.
   - after: 1054 checked, 1054 passed, 0 failed, 0 with `null`, 0 with dash movement.
   - By scope: beastheart 14, heroes 1, monsters 437, summoner 75, unified 527.
   - Negative control: `immunities: null` and `features[].keywords: null` are both rejected.
   - Dash values left in unified statblocks (statblocks per key): `ev` 29 (R2); `features[].usage` 52, `distance` 2, `target` 2 (R3).
5. Site: 7310 files each. 31 files differ, each by the one line `-movement: —`. 18 minion/summoner, 3 retainer, 10 rival pages. Card html, search json and page bodies identical.
6. Cleanup: every submodule `git status --short` is empty; the superproject shows only ` M steel-etl`.

## Drive-by fixes
None.

## Follow-ups
- DSE plugin, `draw-steel-elements/src/elements/statblock/view.ts:242`: Movement renders `sb.movement ?? '-'`. These 31 will show "-" (ASCII) rather than "—" after the next data release and re-sync. Immunity and Weakness already render this way.
- `parseStatGrid`'s header `cost` check (`statblock_parse.go`) and `joinOrDash` (`statblock_page.go`) test only "-" and "—", not "–". No current data is affected; `cost` was out of scope.
- `gofmt -l internal cmd` lists 10 files; none were touched here.

## Artifacts
All under `/tmp/claude-1000/s/281410877227/scratchpad/sc412-r1-impl/` (638 MB, mostly the `base/` and `after/` build trees):
- `red.log`, `test.log`, `test-v.log`, `build.log`, `vet.log`, `gofmt.log`, `gate-exits.log`
- `compare.py`, `compare.log`, `diff-data-unified.txt`, `diff-v2-docs.txt`, `diff-api.txt` (empty), `diff-etl-output.txt` (empty)
- `validate.js`, `validate.log`, `control.js`, `control.log`
- `base/gen.log`, `base/site.log`, `after/gen.log`, `after/site.log`

## Fix round (wording only; replaces the "pointer left unstaged" and clean-status notes above)
- steel-etl `cf6b486`: "optional" dropped in `statblock_parse.go` and `docs/statblocks.md`; short line reflowed.
- superproject `e50ad567`: CHANGELOG and scc-log name Monsters (28) and Heroes (1) for `ev: "-"`.
- superproject `b587d557`: steel-etl pointer to `cf6b486`.
- `go build ./...` and `go test ./...`: exit 0, 1197 PASS, 0 FAIL (`build2.log`, `test2.log`, `test2-v.log`).
- `origin/main` is an ancestor of the steel-etl tip, not of the superproject tip: it moved `cbb6d421` to `b262609f` (SC-415, gh288). Changed files do not overlap ours; `src/schema` is unchanged by the SDK bump. Not rebased.
- All status output empty. `git diff origin/main...HEAD --stat`: `CHANGELOG.md`, `docs/scc-log.md`, `steel-etl`.
