# SC-413 round 1 implementer report

## Executive summary

- Status DONE_WITH_CONCERNS. steel-etl `a4e8409`, superproject `f5217d47`; nothing pushed or deployed.
- Real run: 3,097 of 3,097 API urls open the page with their `scc` (0 missing, 0 wrong); old vs new changes exactly the 685 broken ones.
- Site output of base and branch binaries over the same data: `diff -r` empty (7,213 files each).
- Gates: build, vet, gofmt clean; tests 1196 pass at base, 1213 pass at head, 0 fail, 0 skip.
- Concern: the real-corpus test takes 10 to 24 s plain but 215 s under `-race`, which `just test` uses.
- The live API stays wrong until a deploy (owner call O4).

## Commits

- `steel-etl` `a4e8409e44200b235d0c1ffce0f5bf3a5676f20f`, branch `sc413-scc-api-url`, on base `cb2f05cf61e872cff9d042eb45ea29e6aa25e3ce`. `origin/main` had not moved after fetch.
- superproject `f5217d47facfb4924d44b8afefbeccf55f83ea53`: pointer bump plus `CHANGELOG.md`.

## What changed

- `internal/site/page_path.go` (new): `pageDest` is the one mapping; `Config.PageURLPath` wraps it for the API writer (section match via `matchesSection`, book folder, `mdPathToURLPath`).
- `internal/site/build.go`: `buildSection` and `rewriteSectionLinks` call `pageDest`; `applyGroups` takes an `exists` predicate; `sourceHasPage` answers it from disk.
- `internal/output/scc_api.go`: field `Sections` replaced by `Site *site.Config`; urls computed in `Finalize` (`setURLs`), kit check answered from the emitted codes of the same book; `resolveURL` and `matchesSectionIncludes` removed.
- `internal/pipeline/pipeline.go`: `WARN:` on stderr when `site_config` does not load.
- `docs/site-builder.md`: one shared function, three callers.
- Tests: `internal/site/page_path_test.go` (a), `internal/pipeline/scc_api_urls_test.go` (b, c, WARN). `TestMatchesSectionIncludes` removed with its function (`TestMatchesSection` in site already covers include and exclude).

## Tests first (on unchanged code)

- b: 9 of 13 urls failed. c: 685 of 3097 failed. WARN test: stderr was empty. a: did not compile (`PageURLPath` undefined).

## Tests bite (temporary mutations, restored)

| Mutation | a | b | c |
|---|---|---|---|
| API side: kit predicate always false | pass | 1 of 13 fail | 25 of 3097 fail |
| API side: url built from `relPath`, not `destRel` | 9 subtests fail | 9 of 13 fail | 685 of 3097 fail |
| Shared rule: statblock hoist removed from `pageDest` | 3 subtests fail | pass | pass |

The third row is by construction: a rule broken in `pageDest` moves the site and the API together, so b and c only catch divergence between them. Test a pins the rules themselves.

## Gates

- `go build ./...` exit 0; `go vet ./...` exit 0; `gofmt -l` on changed files empty.
- `go test ./...`: base 1196 pass / 0 fail / 0 skip; head 1213 / 0 / 0 (18 added, 1 removed; counts include subtests).
- Test c runtime: 12.2 to 23.5 s run alone or in the full suite; 214.6 s with `-race`. Under `-short` it skips with a message.
- Real run at `a4e8409`: `gen --config pipeline.yaml --all` then `site --config ../v2/site.yaml`, both exit 0, 0 `WARN` lines, 3,097 SCC stubs, no site errors.

## Real-run URL results

| Check | Result |
|---|---|
| `scc.json` entries opening their page | 3097 / 3097 |
| `types.json` entries | 3097 / 3097 |
| `resolve/` files | 3097 / 3097 |
| Codes only in old, or only in new | 0 / 0 |
| Old urls broken against this build | 685 |
| Urls changed | 685 |
| Changed but not previously broken | 0 |
| Previously broken but unchanged | 0 |

Changed by kind: statblock 527, monster group 51, featureblock 48 (4 `featureblock/` plus 44 advancement-features), chapter 29, kit ability 25, skill group 5.

Restored with the brief's four commands. `v2`, `steelCompendium.github.io`, `steel-etl` and the superproject all report a clean `git status`.

## Concerns

1. `-race` cost of test c (215 s) lands on `just test` / `just cover`. Options: accept it, or skip test c under a `race` build tag. I did not add a skip the brief did not ask for.
2. Two theoretical differences in `rewriteSectionLinks`, neither reachable with the current `site.yaml` (and the site diff is empty): a group landing is now checked before `group_by_book` (Read includes only `chapter/`); the disk check now asks "any source dir" per group instead of looping dirs outside `applyGroups`, which differs only with two groups sharing a `from` prefix.
3. The real corpus currently has no alias resolve files (resolve count equals entry count), so alias urls are covered by test b only.

## Drive-by fixes:

None.

## Follow-ups:

1. A code that no section builds (or whose book is not in `books:`) still gets an unsectioned url, which is dead by construction; no warning is printed. Zero such codes today, and test c would catch one.

## Artifacts

- This report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc413-scc-api-url/sc413-r1-report.md`
- Scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc413-r1-impl/`
  - `url-changes.tsv` (685 rows: code, old url, new url), `urlcheck.py`
  - `base-test.log`, `head-test.log`, `red-pipeline.log`, `red-site.log`, `mut-*.log`
  - `gen.log`, `site.log`, `sitediff.txt` (empty)
- Ignored generated output left in the worktree (none existed before the run): `data/data-unified/`, `steel-etl/classification.json`, `steel-etl/output/`.
