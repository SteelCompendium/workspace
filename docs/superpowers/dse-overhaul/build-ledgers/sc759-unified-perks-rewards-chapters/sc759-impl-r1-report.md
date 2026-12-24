# SC-759 round 1: implementer report

## Executive summary
- DONE. steel-etl `69a801a`, superproject `080edc0` (not pushed). Bases unmoved: `941f3e9`, `f7d83074`.
- D1-D4 implemented; D2/D5 hold: en/books, site and SCC API (timestamps aside) identical.
- Unified: every format loses 2 files and gains 5; dead links 0 before and after.
- build/vet/test rc 0, 8 packages ok; new tests red on the unfixed code, green now.
- Code with a shared path and a book not in the config: `gen` errors. Unshared codes need no config entry.
- Open for the owner: `file_dpath` in the moved md-dse files, and user-edited old notes in synced vaults (Follow-ups).

## Implementation
- `internal/scc/layout.go`: `Layout` (code -> book folder, zero value = today's rule), `NewLayout(codes, bookDirs)`, `Layout.Path`.
  It lives in `scc` because `output` imports `scc`, not the reverse.
- `SCCToFilePath` delegates to `Layout(nil).Path`. `sccToRootPath` is gone; `sccToRelPathFrom` is now `Layout.relPath`.
  One fallback changed: the resolver used to return a string with no "/" unchanged, it now gives `unknown<ext>` (one existing test row updated).
- `RunSharedOutputs` builds the layout before any directory is cleaned and hands it to the six unified generators, the unified resolver and the scc map.
- D4: an error names both codes and the path. The same code twice is one code. On failure the previous unified tree is untouched; the per-book
  outputs and the primary run's heroes-only `docs/api` and `scc-to-path.json` are already written by then (`gen` exits non-zero).
- Book order: covered by a test (items and `books:` reversed, identical tree).
- Letter case: 0 unified paths differ only by case (base and after), 0 codes. No handling added.

## Tests
`internal/pipeline/unified_paths_test.go`: (a) every format, (b) and (f) `_index` and scc map, (c) links to and from moved chapters,
(d) reversed order, (e) both errors plus the same code twice. Red on unfixed code for all of them: `red.log`.

## Gates
- `go build` rc 0, `go vet` rc 0, `go test ./...` rc 0: cli, content, context, output, parser, pipeline, scc, site ok; cmd/steel-etl has no tests.
- `gofmt -l` lists aggregate.go, generator.go, json.go, yaml.go: all four were already unformatted at base; left alone.

## Real output (base 941f3e9 vs 69a801a)
| Tree | Files base -> after | Gone / added / changed |
|---|---|---|
| en/books | 18655 -> 18655 | 0 / 0 / 0 |
| unified md | 3133 -> 3136 | 2 / 5 / 1 (`_index/chapter.md`, Total: 29, 5 lines) |
| unified json | 3106 -> 3109 | 2 / 5 / 0 |
| unified yaml | 3106 -> 3109 | 2 / 5 / 0 |
| unified md-linked | 3106 -> 3109 | 2 / 5 / 44 (82 lines, link targets only) |
| unified md-dse | 3106 -> 3109 | 2 / 5 / 0 |
| unified md-dse-linked | 3106 -> 3109 | 2 / 5 / 29 (43 lines, link targets only) |
| SCC API | 3113 -> 3113 | 0 / 0 / 2, 0 beyond the timestamp |
| site v2/docs | 7334 -> 7334 | 0 / 0 / 0 |

- Moved md/json/yaml/md-dse files: 20 of 20 byte-identical to the en/books twin. Moved linked files differ from the twin only in link targets.
- Relative `.md` links, dead before -> after: md-linked 0/77952 -> 0/80362; md-dse-linked 0/41301 -> 0/41386. Resolved before but not after: 0.
- Links into perks/rewards, md-linked: base 82 (53 to Summoner Rewards, 29 to Beastheart Perks); after 89 (59 heroes rewards, 30 heroes perks).
  md-dse-linked: 43 -> 44, all Heroes after. md-dse `scc:` links to the Heroes chapters: 43 in base. (F1 says 100 for md-linked; I measured 82.)
- scc-to-path.json: 3109 entries, 5 paths changed; entries pointing at another code's file 3 -> 0.

## Docs
`ARCHITECTURE.md` (Unified paths paragraph), `CHANGELOG.md` bullet, doc comments. `docs/scc-reference.md` and the steel-etl docs state no
code-to-unified-path rule, so they are unchanged.

## Drive-by fixes:
None.

## Follow-ups:
1. The 5 moved md-dse / md-dse-linked files keep `file_dpath: chapter` (required by the byte-identity gate), so it no longer spells their folder.
   The plugin's `CompendiumMigration.namesItsOwnPath` will not count them (5 files; its threshold is 20).
2. Read from `CompendiumSyncService` Phase 2, not run: a user-edited `chapter/perks.md` or `rewards.md` is kept on sync, and per F2 it would keep
   capturing those codes. The CHANGELOG bullet's plugin claim holds for unedited installs. The resolver was not run (F2 taken as given).
3. `gen` without `--all` writes `scc-to-path.json` from one book with unmoved paths, which do not exist in a unified tree built by `--all`.
   Nothing reads the file (F4). Noted in ARCHITECTURE.md.
4. `reference/scc-specification.md` §6.3 shows `scc-to-path.json` without the unified rule. Left.

## Artifacts
- Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/sc759-impl-r1/`: `base/`, `after/`, `red.log`, `gates.log`, `gate-build.log`,
  `gate-vet.log`, `gate-test.log`, `compare.py`, `compare.log`, `base.log`, `after.log`, `base-gen.log`, `after-gen.log`, `base-site.log`, `after-site.log`.
- `W/data/data-unified` is left as the final gen wrote it. `git status --short` is clean in the superproject and every submodule.
