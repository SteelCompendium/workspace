# SC-394 round 1 implementation report

## Executive summary
- STATUS: DONE. Not pushed, not deployed, tracker not touched.
- steel-etl `6c2c320` (table parser retired), `ca89003` (mini header fix). Workspace `f1f0169` (docs + pointer).
- Commit 1 site diff over all of `v2/docs` (7310 files): empty. Base build deterministic (empty diff, two runs).
- Commit 2 site diff: 16 files, 42 lines, all inside `sb__sticky-row2`; 45 links stripped; no raw link left.
- `go build`, `go vet`, `go test` clean. Passing tests 1197 (base), 1199 (commit 1), 1200 (commit 2); 0 fail, 0 skip.
- Nothing under `v2/` changed in source; all four trees are clean.

## Base
steel-etl `HEAD` = `origin/main` = cf6b486 at start and at the end (no rebase needed). Workspace origin/main 048569c9.

## Commit 1: `6c2c320ccc6088b36b80288048e8ae7fcf781407`
- `buildCompanionStatblockIsland` starts from `buildStatblockIsland`; overrides `KindNoun` (empty), the Skills cell, `Features`, and relinks Immunity.
- `Role` / `RoleKey` come out of the shared builder as `Companion` / `leader`; not re-hardcoded (asserted in the test).
- New `relinkFromPreamble(value, preamble)` with helpers `isWholeWord`, `overlapsAny`. A link text linked twice in the preamble is applied once.
- Deleted `parseCompanionGrid`, `splitCompanionCell`, `companionGrid`, `companionLevelRe`, `TestParseCompanionGrid_Panther`.
- Comments: header of `companion_statblock.go`, the cache comment, `build.go` call site, one test comment. `docs/statblocks.md` paragraph.
- Tests: panther stats moved into `pantherCompanionFM` (used by the island and page tests); added drake linked Immunity (also covers the em-dash for no skills, and that links below the first `##` are not used), frontmatter-wins, and the helper table.
- The panther test now expects Reason `-1` (the frontmatter value, ASCII as in real data), not the fixture table's U+2212 form.

## Commit 2: `ca89003`
`renderStatblockSticky` passes the four meta values through `linkText` before `sbEsc`. One new test in `statblock_card_test.go`. Golden files unchanged.

Changed files (commit 1 output vs commit 2 output):
- 14 `Browse/monster/companion/beastheart/<species>.md`: 1 line each, 1 link each (drake 2).
- `Browse/class/beastheart.md`: 14 lines, 15 links.
- `Read/beastheart/the-beastheart-class.md`: 14 lines, 15 links.

Grep for `</b>[^<]*](`: 16 files after commit 1, 0 after commit 2. All 1190 mini headers in `v2/docs`: 0 with a raw relative/scc link or `**`.

## Workspace commit `f1f016948eef28b39aa28f9c87b22db9a4e4c601`
`CHANGELOG.md` (one Unreleased bullet, one Internal bullet), the stale adapter phrase in `DESIGN.md`, steel-etl pointer.

## TDD red runs
- `red1.log`: old code, 3 assertion failures (frontmatter-wins got `99`/`Swim`; drake Immunity got an em-dash; Reason got the table's U+2212 value).
- `red2.log`: build failure, `undefined: relinkFromPreamble`.
- `red3.log`: mini header test shows the raw markdown.

## Gates
`gofmt -l` on the five touched Go files: no output. `go build ./...`, `go vet ./...`, `go test ./...`: exit 0.

## Evidence (all under `/tmp/claude-1000/s/281410877227/scratchpad/sc394-r1/`)
- Trees: `before/`, `before-run2/`, `after1/`, `after2/`
- Diffs: `determinism.diff` (0 lines), `after1.diff` (0 lines), `after2.diff` (184 lines), `after2-files.txt` (16), `after2-check.log`, `check-after2-l4.py`
- Logs: `step0-base-a9.log`, `step0-site-b7.log`, `red1.log`, `red2.log`, `red3.log`, `green1.log`, `green2.log`, `base-test-v.log`, `c1-test-v.log`, `c2-test-v.log`, `leftover-after1.txt`, `leftover-v2docs.txt`

## Drive-by fixes:
none

## Follow-ups:
none. (Design limit, per ruling O2: a Skills or Immunity value gets a link only when the body above the first `##` links the same text.)

## Fix round 1
- Origins unmoved (steel-etl cf6b486, workspace 048569c9); no rebase, so no site re-diff. Only a test file and `DESIGN.md` changed.
- steel-etl `bf107768add4948c2c07cf8c1aea9fac5a108521`: the "not in a longer word" case is now `Hidebound, RawHide, Hideé, Hide2`.
- Workspace `80508b8ac8883ba7a19a49ca3530f959243b7c7e`: `DESIGN.md` parenthesis reworded so the adapter embeds the card; pointer bump.
- Real code: `TestRelinkFromPreamble` passes.
- Mutation (a), `before` check removed: fails, got `Raw[Hide](hide.md)`.
- Mutation (b), digit check removed: fails, got `[Hide](hide.md)2`.
- Source restored after each mutation; `relinkFromPreamble` unchanged.
- `go vet` exit 0; `go test ./...` 1200 pass, 0 fail, 0 skip; `gofmt -l` on the test file: no output. All four trees clean.
- Evidence in the scratch dir: `fix1-gates.log`, `fix1-real.log`, `fix1-mut-before.log`, `fix1-mut-digit.log`, `fix1-test-v.log`.
