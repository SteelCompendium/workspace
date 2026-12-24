# SC-759 round 2: implementer report (D6)

## Executive summary
- DONE. steel-etl `c0fe894` (on `69a801a`), superproject `42c503b` (on `080edc0`). Not pushed.
- D6: unified md-dse / md-dse-linked `file_dpath` names the real folder; en/books keeps `chapter`.
- New test red on `69a801a` (10 files), green now. build / vet / test rc 0, 8 packages ok.
- Against round 1: only the 5 + 5 moved md-dse files changed, one line each; all else identical (API timestamps aside).
- Spec 6.3 unchanged: silent on the unified rule, not untrue.
- No other emitted field in any format spells the file's path.

## Change
- `buildDSEFile` / `buildDSEFrontmatter` take the generator's `scc.Layout`; `file_basename` and `file_dpath` come from `Layout.Path`.
  Comment in `internal/output/dse.go` rewritten. Two existing test calls in `coverage_test.go` pass nil.
- `ARCHITECTURE.md` Unified paths paragraph: the rule now lists md-dse `file_dpath`.
- Test: `TestUnifiedSharedPaths_DSEFrontmatterSpellsOwnPath` (every unified md-dse and md-dse-linked file; per-book generators keep `chapter`).

## Gates
- `go build` rc 0, `go vet` rc 0, `go test ./...` rc 0; `gofmt -l` on the four changed Go files prints nothing.
- `gen --all` rc 0. Round 1 `after/` vs round 2: en/books 18655 files 0 changed (so no site rebuild); unified md, json, yaml, md-linked
  0 changed; md-dse 5 changed; md-dse-linked 5 changed (each `file_dpath: chapter` -> `chapter/<book>`, 1 line); scc-to-path.json
  identical; SCC API 2 files, timestamps only.
- `file_dpath/file_basename.md` against the real path: md-dse 3109 files 0 wrong; md-dse-linked 3109 files 0 wrong.

## Other path-like fields
Every value in every unified file was checked against the file's folder, path and stem (`r2compare.py`; `_index` pages excluded).
- Real path fields: `file_dpath` (with `file_basename`), md-dse and md-dse-linked only.
- `type` / `metadata.type` match the folder on many files: it is the SCC type path (`feature/ability/fury/level-1`) or the type name
  (`chapter`), a classification taken from the code. Moved files keep `chapter`, the same as their en/books twin.
- json, yaml, md and md-linked have no path field. `scc` is the code; `_index` entries and linked-variant targets are links, already covered.

## Spec 6.3
"The `scc-to-path.json` output file provides a mapping from canonical SCC codes to file paths for URL generation" and its
`class/fury` example remain true. Left unchanged.

## Drive-by fixes:
None.

## Follow-ups:
None new.

## Artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/sc759-impl-r1/`: `r2-red.log`, `r2-gates.log`, `r2-gate-build.log`, `r2-gate-vet.log`,
`r2-gate-test.log`, `r2-gen.log`, `r2-compare.log`, `r2compare.py`, `r2/` (snapshot). `W/data/data-unified` is left as generated.
`git status --short` is clean in the superproject and every submodule.
