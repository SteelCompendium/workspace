# SC-759 round 3: implementer report (LOW-1 fix, rebase)

## Executive summary
- DONE. Rebased onto steel-etl `01c7be5` and superproject `76e1d315`. Not pushed.
- steel-etl HEAD `9d8e18d`; superproject HEAD `4c9cbd58`, pointer `9d8e18d`.
- LOW-1 fixed (`dirs[b.Book] = b.Output.Dir`); test row red on `c0fe894`, green now.
- build / vet / test rc 0, 8 packages ok; main vs branch output as expected, dead links 0.

## Commits (after rebase, oldest first)
| Repo | Commit | Before rebase | steel-etl pointer |
|---|---|---|---|
| steel-etl | `04e91ec` | `69a801a` | |
| steel-etl | `e3c8516` | `c0fe894` | |
| steel-etl | `9d8e18d` (LOW-1) | `abe6cc7` | |
| superproject | `2f7615b1` | `080edc0d` | `04e91ec` |
| superproject | `2e61589f` | `42c503b0` | `e3c8516` |
| superproject | `4c9cbd58` | `d974811e` | `9d8e18d` |

## Rebase
- steel-etl: no conflict. Patch-id of the branch diff is `267c83bc...` before and after; range-diff shows all three commits `=`.
- Superproject: CHANGELOG.md conflicted once (both bullets kept unchanged, ours above SC-756's); the pointer conflicted on each of the three commits and
  was set to the matching rebased steel-etl commit. git printed `Could not read <sha>` during its own submodule merge attempt; pointers checked afterwards.
- `origin/main...HEAD` differs only in ARCHITECTURE.md, CHANGELOG.md and the pointer; added/removed lines of the two docs match the pre-rebase diff.

## LOW-1
Test row "shared path, secondary book without output.dir": `gen` now fails naming both codes and `output.dir for book "mcdm.summoner.v1"`, before the unified tree is cleaned.
ARCHITECTURE.md already said this and is unchanged by this fix.

## Gates (rebased branch)
- `go build`, `go vet`, `go test -count=1 ./...` rc 0; `gen --all` rc 0 for both binaries (main built from a `git archive` of `01c7be5`).
- en/books 18655 files, 0 differences. SCC API 3113 files, 2 changed, timestamps only.
- Unified, each format: 2 gone, 5 added. Changed: md 1 (`_index/chapter.md`, 5 lines), md-linked 44 (82 lines), md-dse-linked 29 (43 lines), all link targets only; json, yaml, md-dse 0.
- Moved files against their main en/books twins: md/json/yaml identical; md-dse differs in `file_dpath` only; linked formats only in link targets (md-dse-linked also `file_dpath`).
- Dead relative links: md-linked 0/77858 -> 0/80265; md-dse-linked 0/41252 -> 0/41337.
- `file_dpath/file_basename.md` equals the path: 0 wrong, 0 missing in all 10 DSE trees (unified 3109 + 3109; per-book 1975, 241, 231, 662, twice).
- Site not rebuilt (en/books has 0 differences).

## Artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/sc759-impl-r1/`: `r3-red.log`, `r3-gates.log`, `r3-gate-build.log`, `r3-gate-vet.log`, `r3-gate-test.log`,
`r3-main-gen.log`, `r3-branch-gen.log`, `r3-compare.log`, `r3compare.py`, `r3linked.py`, `r3/`. `W/data/data-unified` holds the branch output.
`git status --short` is clean in the superproject and every submodule.
