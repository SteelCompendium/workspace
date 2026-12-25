# SC-803 round 1: implementer report

- Status: DONE. steel-etl `7142049`, superproject `f306bc18`. Not pushed, landed or deployed.
- The six Sailor rows are now `| 1  |` to `| 6  |`, 455 characters each. No wording changed.
- 19 generated files differ, base against after: the Sailor career, the Background chapter and two API `generated` stamps. Nothing unexpected.
- In the Sailor JSON and YAML only `content` changed. Row text is the same with markup, pipes, die numbers and whitespace removed.
- Built Browse and Read pages: six body rows, two cells each, first cells 1 to 6. Both screenshots looked at.
- Gates: build, vet, `test -count=1` (8 packages ok) and `validate --scc-stable` all exit 0.
- All trees are clean. Drive-by fixes: none. Follow-ups: none.

## Bases

`origin/main` had not moved in either repo after the fetch (steel-etl `02fc1e6`, superproject `c92cc433`), at the start or at the end. No rebase was needed.

## Change

- `steel-etl/input/heroes/Draw Steel Heroes.md`, lines 4098 to 4103: 6 lines changed. Header and separator rows are untouched.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`, ending in `(SC-803)`.
- No new tests or data fields, per rulings R2 and R3.
- Commit messages carry no trailer or attribution (checked with `git log --format=%B`).

## Generated output (`diff -rq base after`, 19 files)

Base and after each ran `gen --config pipeline.yaml --all` and `site --config ../v2/site.yaml`, all exit 0, with 0 WARN lines. The comparison covered `data/data-unified`, `v2/docs` and `steelCompendium.github.io/docs/api`.

- `api/v1/index.json`, `api/v1/scc.json`: only `$.generated`.
- `data/data-unified/en/books/heroes/`: `clean/Draw Steel Heroes.md`, `json/career/sailor.json`, `yaml/career/sailor.yaml`, `md/career/sailor.md`, `md-dse/career/sailor.md`, `md-dse-linked/career/sailor.md`, `md-linked/career/sailor.md`, `md-linked/chapter/background.md`.
- `data/data-unified/en/unified/`: `json`, `yaml`, `md`, `md-dse`, `md-dse-linked`, `md-linked` `career/sailor.*`, and `md-linked/chapter/background.md`.
- `v2/docs/Browse/career/sailor.md`, `v2/docs/Read/heroes/background.md`.

In each of the 17 non-API files the change is the six rows (for JSON, the single `content` line). The row comparison passed for all 17: same text, die numbers `123456`, names in order.

## Screenshots (1440 px wide, cropped to the table)

- `sc803-r1-sailor-before.png`: live site, `https://steelcompendium.io/v2/Browse/career/sailor/`. All incidents sit under "d6"; "Inciting Incident" is empty.
- `sc803-r1-sailor-after.png`: local `mkdocs build` of the after state (239.53 s, exit 0). Numbers 1 to 6 under "d6", incidents in their own column.
- The body font differs between the two: the local build has no licensed fonts and falls back to Zilla Slab. That is not from this change.

## Gates (from `steel-etl`)

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `go test -count=1 ./...` | exit 0, 8 packages ok (`cmd/steel-etl` has no test files) |
| `steel-etl validate --config pipeline.yaml --scc-stable` | exit 0, "Validation passed", 0 unknown `@type` |

## Cleanup state

The four restore commands ran; `git status` is empty in the superproject and all submodules. The ignored generated `W/data/data-unified` is left in place (after state).

## For the reviewer

Scratch is `/tmp/claude-1000/s/281410877227/scratchpad/sc803-r1-impl`: `base/` and `after/` (each with `data/`, `v2/docs/`, `api-repo/api/`), `diff-files.txt`, `compare.py`, `site-after/`, gate and build logs.
