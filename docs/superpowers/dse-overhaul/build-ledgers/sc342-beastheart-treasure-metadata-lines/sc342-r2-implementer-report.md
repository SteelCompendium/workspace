# SC-342 round 2: implementer report (R4)

**DONE_WITH_CONCERNS.** steel-etl `c0c9fb6` (second commit on `0a41049`); superproject `4856098f`, one commit on f29263fd. Not pushed.
Both lines split; Third Eye Seeker's `level_effects` now has `1st`, `5th`, `9th`. Gates pass (8/8 packages ok, SCC stable).
Concern: one other field moved, in whitespace only: Blessing of Fortunate Weather `effects[0].effect` gains the blank line.
It is derived from the section body, so R4's split cannot avoid it.
Site: 6 pages added to the earlier 12. The Blessing of Fortunate Weather feature card changed on 4 pages; no list-page card changed.
The footer's `cb2f05c` is a stale deploy stamp in v2's committed `mkdocs.yml`, not the commit that built the output.

## Source

`input/heroes/Draw Steel Heroes.md`, one space replaced by a blank line at 6370 (`**Overcast:**`) and 25780 (`**5th Level:**`).

| Check | Result |
|---|---|
| Heroes against `0a41049`, whitespace collapsed | identical; +2 bytes; paragraphs 9508 to 9510 |
| Heroes against `58a0654` | identical; +3 bytes; paragraphs 9507 to 9510 |
| Beastheart against `0a41049` | unchanged |
| Bold `Label:` mid-line, tables excluded, all four books | base 15 (Beastheart 12, Heroes 3), `0a41049` 2, now 0 |

## Third Eye Seeker data

Same in `md`, `md-dse`, `md-dse-linked`, `md-linked`, `json`, `yaml`, per-book and unified. Text lengths (characters):

| Format | Before `1st` / `5th` / `9th` | After `1st` / `5th` / `9th` |
|---|---|---|
| md, json, yaml | 1002 / none / 291 | 387 / 599 / 291 |
| md-linked, md-dse-linked | 912 / none / 271 | 357 / 539 / 271 |

Checked: old `1st` equals new `1st` + ` **5th Level:** ` + new `5th`; `9th` is unchanged. The before and after blocks in md, JSON and YAML are in `L/sc342-r2-third-eye-level-effects.txt`.

## Output, base against the final build

Built at `c0c9fb6` with `gen --all` and `site`, all exit 0. File counts equal (data 37348, API 3114, `v2` 7337); nothing added or removed.

**Data: 147 files differ** (round 1: 115).
- 44 JSON/YAML. Keys differing: `content` (20 JSON, 20 YAML, whitespace only); `level_effects.1st` and `.5th` (Third Eye Seeker, 2 + 2 each); `effects[0].effect` (Blessing of Fortunate Weather, 2 JSON + 2 YAML, whitespace only).
- 103 markdown. Frontmatter differs in 8, all Third Eye Seeker `level_effects.1st`/`.5th`. All bodies differ in whitespace only.

**API:** `index.json`, `scc.json`, only `generated`. **SCC registry and map:** identical.

**Site: 18 pages** (12 from round 1, plus 6):
- `Browse/class/conduit.md`
- `Browse/feature/conduit/level-1/1st-level-domain-feature.md`
- `Browse/feature/conduit/level-1/blessing-of-fortunate-weather.md`
- `Browse/rule/treasure/leveled-treasure.md`
- `Browse/treasure/leveled/weapon/third-eye-seeker.md` (also frontmatter `level_effects`)
- `Read/heroes/classes.md`

Text on all 18 is the same apart from paragraph breaks. The earlier `Read/heroes/rewards.md` now also carries the Third Eye Seeker split.

**Cards:** the Blessing of Fortunate Weather card changed (Foggy and Overcast are two `<p>`) on its own page, the Conduit class page, the 1st-Level Domain Feature page and the Classes chapter. Its own page and the 1st-Level Domain Feature page also store a `data-src` copy, which changed the same way. No index or list page differs.

`mkdocs build` was not rerun: the four card pages already hold literal `<p>` HTML, and the two markdown pages (`third-eye-seeker`, `leveled-treasure`) show the blank line in the diff.

## The `cb2f05c` footer

`cb2f05cf` is "Merge pull request #22 ... link-ancestry-quick-build-traits" (2026-12-14), an ancestor of the base, 104 commits behind `0a41049`. Its content does **not** equal `0a41049` (116 files differ).

The footer reads `extra.etl_sha` from v2's committed `mkdocs.yml`. Only `just deploy` / `just update` rewrite it, and I ran neither, so it names the last deploy's steel-etl. It says nothing about the screenshotted build.

The round 1 "after" output was built from `58a0654` plus the uncommitted edits, which were then committed unchanged as `0a41049`. Consistent with that, the round 1 "after" and the round 2 build differ only in the two new splits (35 data files, 7 site pages, API timestamps).

## Gates

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `gofmt -l` (4 touched Go files) | exit 0, no output |
| `go test -count=1 ./...` | exit 0, 8 packages ok |
| `validate --scc-stable` (registry identical to base) | exit 0, "Validation passed." |

No tests added: source and CHANGELOG only.

## Trees

Superproject, `steel-etl`, `v2`, org-site, `data-gen`, `data-sdk-npm` clean. No co-author or AI trailer. `origin/main` unchanged in both repos.

## Artifacts

L = `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc342-beastheart-treasure-metadata-lines`
S = `/tmp/claude-1000/s/281410877227/scratchpad/sc342-r1-impl`

- `L/sc342-r2-implementer-report.md`, `L/sc342-r2-third-eye-level-effects.txt`
- `S/base/` (unchanged), `S/after/` (round 1, unchanged), `S/after2/` (final; no built `site/`)
- `S/logs/r2-full-data.diff`, `r2-full-api.diff`, `r2-full-site.diff`
- `S/split2.py`, `srccheck2.py`, `analyze2.py`, `le.py`

## Drive-by fixes

None.

## Follow-ups

None new. Both round 1 follow-ups are fixed here.
