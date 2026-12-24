# SC-413 round 2 brief: rebase and fixes

Context: `decisions.md`, `sc413-r1-brief.md` (its mechanics and rules all still apply: devbox script files, `git -C`,
foreground gates, no variable or glob `rm`, no tracker, no push, no deploy, no AI attribution) and `sc413-r1-report.md`,
all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc413-scc-api-url/`.
Worktree: `/home/scott/code/steelCompendium/worktrees/sc413-scc-api-url`.
Starting point: steel-etl `a4e8409e`, superproject `f5217d47`.

## 1. Rebase first

- steel-etl: fetch, rebase onto origin/main `bf107768add4948c2c07cf8c1aea9fac5a108521` (SC-412 and SC-394). SC-394 edited a
  comment in `internal/site/build.go` near our hunk; no conflict expected.
- Superproject: fetch, rebase onto origin/main (`dee0dbcc76bcceb4b6a51c693e7bd164832a3183` when this was written; use a
  newer one if it has moved, and report it). Keep every `CHANGELOG.md` bullet from main as well as ours. The steel-etl
  pointer must end at your final steel-etl commit.
- Main also moved the `draw-steel-elements` and `data-sdk-npm` pins. The branch must not revert them: after the rebase run
  `git -C <wt> submodule update draw-steel-elements data-sdk-npm`, and confirm that
  `git -C <wt> diff origin/main...HEAD --raw` shows only `CHANGELOG.md` and `steel-etl`.

## 2. Fixes (reviewer's findings, verbatim)

**M1. Dead URLs are still emitted silently when the site config loads.** `internal/output/scc_api.go:229-251` (the `!ok`
fallback). "The new WARN fires only when the config fails to load." With `sections:` typed as `section:`, a book key absent
from `books:`, or the `kit/` include removed, gen exits 0 with no WARN and 1,963, 16 and 25 dead URLs respectively.
"**Fix:** in `setURLs`, when `g.Site != nil`, collect the `!ok` codes and print one summary line to stderr. For example:
`WARN: scc_api: 25 of 1963 codes have no page on the site, their urls are dead (first: <code>)`. Add a test with one
uncovered code and one code from an unconfigured book."
Owner ruling: do this. The exit code stays 0, here and for a config that fails to load.

**L1. The same-book kit check is untested (owner call O2).** `internal/output/scc_api.go:238`, `internal/site/build.go:372`.
"Two mutants pass the whole suite: the API predicate matching a kit in any book, and `buildSection` checking every source
dir instead of the page's own. **Fix:** add `mcdm.monsters.v1/feature.ability.sniper/<x>` to the fixture in
`scc_api_urls_test.go`, where heroes already has `kit/sniper`. The two sides then disagree under either mutant."

**L2. The end-to-end checker accepts `.../index/` URLs that would 404.** `internal/pipeline/scc_api_urls_test.go:228-232`.
"With `mdPathToURLPath` bypassed, group landings become `Browse/skill/crafting/index/`. The checker finds `index.md` on disk,
so tests b and c both pass. **Fix:** in `check`, treat a `rel` ending in `/index/` as malformed."

**L3. The real-corpus test is slow under `-race`.** `scc_api_urls_test.go:108`. "**Fix:** skip this one test under a `race`
build-tag constant, and keep the fixture test under race. A plain `go test ./...` then still covers the corpus."

**Comment only:** `internal/site/monster_malice.go:123` "assumes malice pages are never relocated and passes the source path as
the destination. That is correct today, but a future `pageDest` rule touching those pages would need a change there too.
Adding a note to its comment would be enough."

Out of scope: same-path page collisions, and the two `rewriteSectionLinks` differences (accepted).

## 3. Gates, on the final rebased commit

- `go build ./...`, `go vet ./...`, `gofmt -l` on changed files, `go test ./...`: 0 failures. Give the pass count at `bf10776`
  and at your head. Also `go test -race ./...`: 0 failures, corpus test shown as skipped; give the runtime.
- Rerun the L1 mutants (both) and the L2 bypass: each must now fail a test. Restore after each.
- Real `gen --all` and `site`: API urls missing a page 0, urls opening a page with another `scc` 0, no new WARN from M1.
  Compare with a run from a binary built at `bf10776`: the only differing urls are the 685.
- Site output from the `bf10776` binary and yours over the same data: `diff -r` empty.
- Restore generated files with only the commands in the round 1 brief. All of superproject, steel-etl, v2 and
  steelCompendium.github.io end with a clean `git status --short`.

## 4. Commits and report

Fixes as one new commit on top of the rebased round 1 commit in steel-etl; the superproject keeps one commit whose pointer is
the final steel-etl sha. Report to `sc413-r2-report.md` in the ledger dir (at most 10 summary lines first; inline if blocked).
Final text to the ticket-owner: raw facts, shas, measured numbers, artifact paths, `Drive-by fixes:`, `Follow-ups:`.
