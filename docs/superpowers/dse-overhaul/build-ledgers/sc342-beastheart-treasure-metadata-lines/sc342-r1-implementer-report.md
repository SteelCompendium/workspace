# SC-342 round 1: implementer report

**DONE.** steel-etl `0a41049`, superproject `d02c92d9`; not pushed. Bases had not moved (58a0654, f29263fd).
R1/R2: 12 + 1 paragraph breaks, no other character changed. R3: comments only.
Gates pass: build, vet, gofmt, `go test` 8/8 packages ok, `validate --scc-stable` passed against the base registry.
Output: 9 treasure bodies and the pages that contain them change; no frontmatter change; no card change.
Follow-up found: Heroes Third Eye Seeker has its 5th Level band on the 1st Level line, so data lacks `level_effects.5th`.

## Source change

| Check | Beastheart | Heroes |
|---|---|---|
| Whitespace-collapsed text identical | yes | yes |
| Paragraphs | 1098 to 1110 | 9507 to 9508 |
| Bytes | 238620 to 238632 | 2831411 to 2831412 |

Scan of all four books, links reduced to text, lines holding two of the five labels: base 9 (all Beastheart, the nine ticket lines), after 0 in every book. No project field sits mid-line or on a line adjacent to another without a blank line, except the Monsters Shambling Mound project, which is a `> - ` list (one item per field).

R3 comments corrected: `internal/content/treasure.go`, `perk.go` (`extractField`), `treasure_test.go`, `helpers_test.go` (two). The "three shapes seen in source docs" comment on `extractLineFields` stays: the Summoner stat tables still put two bold fields on one line. No tests added: no code behavior changed.

## Generated output, base against after

Both builds: `gen --config pipeline.yaml --all`, `site --config ../v2/site.yaml`, all exit 0. File counts identical on both sides (data 37348, API 3114, `v2/docs` + mkdocs.yml 7337); no file added or removed.

**Data: 115 files differ.**
- 36 JSON/YAML: only `content` differs, whitespace only (9 treasures, per-book and unified).
- 79 markdown: frontmatter identical in all; bodies differ in whitespace only. They are 72 treasure files (9 x md, md-dse, md-dse-linked, md-linked x 2 scopes), 4 md-linked `rewards` chapters, 2 md-linked `rule/treasure/consumable`, 1 Heroes `clean` book.

**API: 2 files** (`v1/index.json`, `v1/scc.json`), only `generated`.

**`classification.json` and `scc-to-path.json`:** identical.

**Site: 12 files**, frontmatter identical, text identical apart from the breaks:
- the 9 treasure pages
- `Read/beastheart/rewards.md`, `Read/heroes/rewards.md`
- `Browse/rule/treasure/consumable.md`

The brief expected stored copies (`data-src`) in those pages: these pages have none.

**Cards:** no index/list page differs, so no treasure card text changed.

## Built HTML (mkdocs build of each side, exit 0, one WARNING line in each, the Material "MkDocs 2" notice)

`<p>` elements holding two or more field labels:

| Page | Base | After |
|---|---|---|
| 7 Beastheart pages other than Longclaw | 1 each | 0 |
| Longclaw | 2 | 0 |
| Portable Cloud (Item Prerequisite + Thunderhead Cloud) | 1 | 0 |

After: each of the 8 Beastheart pages has 5 labels in 5 `<p>`; Portable Cloud 9 in 9. Screenshots of Horned Champion (1440 px wide) match: before, three fields on one line; after, five paragraphs.

## Gates

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `gofmt -l` (4 touched Go files) | exit 0, no output |
| `go test -count=1 ./...` | exit 0, 8 packages ok (`cmd/steel-etl` has no tests) |
| `validate --scc-stable` | exit 0, "Validation passed." |

## Trees

`steel-etl`, `v2`, org-site, `data-sdk-npm`, `data-gen` and superproject are clean. Commit messages carry no co-author or AI trailer. Left in the worktree, all ignored by git: `data/data-unified` (the after build's output), `.venv`, `steel-etl/classification.json`, `steel-etl/output`.

## Artifacts

L = `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc342-beastheart-treasure-metadata-lines`
S = `/tmp/claude-1000/s/281410877227/scratchpad/sc342-r1-impl`

- `L/sc342-r1-horned-champion-before.png`, `L/sc342-r1-horned-champion-after.png`
- `L/sc342-r1-implementer-report.md`
- `S/base/`, `S/after/` (each: `data/`, `api/`, `v2/`, `etl/`, `site/`)
- `S/logs/full-data.diff`, `full-api.diff`, `full-site.diff`, gate and build logs
- `S/srccheck.py`, `scan.py`, `scan2.py`, `analyze.py`, `htmlcheck.py`, `shot.cjs`

## Drive-by fixes

None.

## Follow-ups

1. **Heroes, Third Eye Seeker** (`Draw Steel Heroes.md` line 25780 after this change): `**5th Level:**` is on the same line as `**1st Level:**`. It renders as one paragraph, and the generated JSON has `level_effects` `1st` (holding the 5th Level text too) and `9th`, no `5th`. A one-line source split, but it changes data fields, so it was left.
2. **Heroes, line 6370:** the `**Foggy:**` and `**Overcast:**` options share one line.
