# SC-413 round 2 implementer report

## Executive summary

- Status DONE. Rebased; M1, L1, L2, L3 and the malice comment applied. steel-etl `bbbaeb44`, superproject `b1582c2b`; nothing pushed or deployed.
- Gates on `bbbaeb44`: build, vet, gofmt clean; 1200 pass at `bf10776`, 1218 at head, 0 fail, 0 skip.
- `-race`: 1217 pass, 0 fail, 1 skip (corpus test), 0 data races, 24.9 s wall.
- Real run: 3,097 of 3,097 urls correct; against the `bf10776` binary exactly the 685 urls differ; no WARN.
- Site output of the two binaries: `diff -r` empty (7,213 files each). All trees end clean.

## Commits

- `steel-etl`, on `origin/main` `bf107768add4948c2c07cf8c1aea9fac5a108521`:
  - `0ab2247` round 1, rebased (no conflict)
  - `bbbaeb44cf1846f3d7ac98176b51b2a717cd3c58` round 2 fixes
- superproject `b1582c2b197b77957749a1629acfbff1930ad33c`, on `origin/main` `dee0dbcc76bcceb4b6a51c693e7bd164832a3183` (not moved since the brief).
  - Conflicts: `CHANGELOG.md` (kept main's two new bullets and ours, ours first) and the `steel-etl` pointer.
  - `draw-steel-elements` and `data-sdk-npm` synced with `submodule update`.
  - `git diff origin/main...HEAD --raw` shows only `CHANGELOG.md` and `steel-etl`.

## Fixes

- **M1:** `setURLs` collects codes with no page when `Site != nil` and prints one line, `WARN: scc_api: N of M codes have no page on the site, their urls are dead (first: <code>)` (first by sort order). Exit code unchanged. Test `TestSCCAPIWarnsOnCodesWithoutPage` failed on empty stderr before the change.
- **L1:** fixture gained `mcdm.monsters.v1/feature.ability.sniper/wild-shot`.
- **L2:** the checker treats a url ending in `/index/` as malformed.
- **L3:** `raceEnabled` constant in `race_test.go` / `norace_test.go`; only the corpus test skips.
- **Comment:** note added to `buildMaliceBandCache`.
- **Docs:** `docs/site-builder.md` mentions the WARN and the race skip.

## Mutants (full `go test ./...`, each restored)

| Mutant | Failing tests |
|---|---|
| L1: API kit check matches any book | fixture test, 1 of 14 urls |
| L1: `buildSection` checks every source dir | fixture test, 1 of 14 urls |
| L2: `mdPathToURLPath` bypassed | `TestPageURLPath` (2 subtests), fixture 2 of 14, corpus 56 of 3097 |

The corpus has no same-named non-kit ability across books, so only the fixture catches the two L1 mutants.

## M1 on the reviewer's three scenarios

Bare `gen` with temp configs, every output in scratch, all exit 0:

| Config change | WARN count |
|---|---|
| `sections:` typed `section:` | 1963 of 1963 |
| heroes key absent from `books:` | 16 of 1963 |
| `kit/` include removed | 25 of 1963 |

## Real run at `bbbaeb44`

- `gen --all` with the `bf10776` binary, API saved; then `gen --all` and `site` with the head binary.
- 0 `WARN` lines in either gen log or the site log; the two gen logs are identical when sorted.
- Head urls: `scc.json`, `types.json`, `resolve/` each 3097 ok (0 missing, 0 other `scc`).
- Against `bf10776`, in each of the three: 685 urls changed, exactly the broken set; 0 codes added or removed; 0 other fields changed.
- Restored with the round 1 commands. Superproject, `steel-etl`, `v2`, `steelCompendium.github.io`, `draw-steel-elements` and `data-sdk-npm` all have an empty `git status --short`.

## Drive-by fixes:

None.

## Follow-ups:

None new. The round 1 follow-up (silent dead urls) is closed by M1.

Note for landing: the real run's `v2/docs` differed from committed in 47 files (`Browse/class`, `Browse/monster`, `Read/beastheart`). The base and head site builds are identical, so this comes from main's changes since the last deploy, not from this branch.

## Artifacts

- This report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc413-scc-api-url/sc413-r2-report.md`
- `/tmp/claude-1000/s/281410877227/scratchpad/sc413-r1-impl/r2/`: `base-test.log`, `head-test.log`, `race-test.log`, `mut-*.log`, `gen-base.log`, `gen-head.log`, `site-real.log`, `urlcheck.py`, `sitediff.txt` (empty), `m1/gen-*.log`, `api-base/`
- Ignored generated output still in the worktree: `data/data-unified/`, `steel-etl/classification.json`, `steel-etl/output/`.
