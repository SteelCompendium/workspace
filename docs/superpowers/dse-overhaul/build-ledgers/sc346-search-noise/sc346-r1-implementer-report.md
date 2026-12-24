# SC-346 round 1: implementer report

**Round 2 DONE.** steel-etl `7ae2c9d` + `13c65d5` on f029984; superproject `0f636630` on 97c69c75. Not pushed.
The grid exclusion and boost now cover the four `Read/<book>/` landings only; `Read/index.md` is byte-identical to base.
Search index 9,955 -> 9,895; embedded-heading entries 60 -> 0; nothing added; only the four book landings changed.
Data identical; 7 docs files differ, all explained; heading ids identical on 6,705 pages (12,841 ids).
Gates pass. Bench 98.4% on both; patched bench PASS on new (20 ok, 23 with sc345), FAIL on base ("flow of play").
"Round 2" at the end has the numbers. Everything between here and it is round 1's record, on the old bases.

## Base

Every number below is from base **steel-etl 3134af8** (superproject 61fedcea), rebuilt after SC-774 landed.
An earlier 4335c22 run was discarded. The brief's expected 60 entries, 98.4% and 3,110 codes all hold on 3134af8.

## The concern: landing boost (`28a4099`)

At base "the summoner" was a near tie: `Read/summoner/` 21703.5, `Read/summoner/the-summoner/` 21575.6.
The landing's chapter-card text was what won it. With the grid excluded (R2) the chapter comes first,
which fails the brief's NAMED case and R2's "right first result". The other four title queries are unaffected.

- Fix: `landingFrontmatter` in `build.go`, skipped for a `search_exclude` section (it would get a second `search:` key).
  No v2 change. Landing scores for book titles roughly double (summoner 39044.4 vs 21550.0).
- Side effects measured: exact-title sweep over all 2,601 unique Browse titles is identical to base
  (2534 at #1, 63 at 2-3, 3 at 4-10, 1 at >10). Top 4 for "beastheart", "summoner", "heroes", "monsters",
  "bestiary" match the no-boost build. For "draw steel" the landings go back to 3rd and 4th, as at base.
- To drop it: remove `28a4099`, remove "the summoner" from `sc346-v2.patch`, and remove the boost sentences in
  `ARCHITECTURE.md` and the spec (superproject commit), then re-point the submodule.

## Changes

- `markSearchExcluded`: every `<h1>`-`<h6>` with an `id` inside the wrapper also gets `data-search-exclude=""`;
  already-marked headings, id-less headings and escaped code are left alone.
- `landingGrid` (new, `build.go`): the card grid on `Read/` and `Read/<book>/` goes through `markSearchExcluded`.
- Comments, `site-builder.md`, the SC-329 spec, `ARCHITECTURE.md` (one sentence, not in the brief's list), CHANGELOG
  (kept above SC-774's bullet after resolving the conflict).

## Comparisons (base 3134af8 vs final)

- `sc346-index-diff.py`: removed 60, all embedded-heading entries (32 `Read/heroes/downtime-projects/`,
  15 crafting-project, 13 research-project); none remain; added 0; changed `Read/`, `Read/heroes/`,
  `Read/beastheart/`, `Read/summoner/`, `Read/bestiary/` (text 505/3406/670/899/889 -> 0, boost none -> 2, title same).
- Data: 37,348 files, 0 differing, none one-sided.
- Docs: 7,336 files, 8 differ: 60 heading attributes in 3 files, 5 landings (wrapper + frontmatter). 0 unexplained.
  No nested `<address>`.
- Built HTML: 6,705 pages, same set, 8 differ; heading ids and all ids identical on every page.
- The final build was made at `2b6e148`; `28a4099` amends only `build_test.go`.

## Gates (at `28a4099`)

- `go build ./...`, `go vet ./...`: exit 0.
- `gofmt -l internal cmd`: 9 files, list identical to base 3134af8, none touched by me.
- `go test -count=1 ./...`: 8 packages ok.
- `validate --scc-stable`: "Validation passed"; 3,110 SCC stubs in both builds, `docs/scc` identical.
- New tests against base 3134af8 source: `TestMarkSearchExcluded_HeadingsWithIDs` and
  `TestBuildBookIndexesUseCards` fail. Against `9ae9f3f` (no boost): `TestBuildBookIndexesUseCards` fails.
  `TestBuildBookIndexesSearchExcluded` is a guard and is not expected to fail at base.

## Search bench (`--gate`)

| Index | unpatched | with sc346-v2.patch | with sc345 + sc346 |
|---|---|---|---|
| base 3134af8 | 98.4%, 14 ok, PASS | 18 ok, LEAK "flow of play", FAIL | 21 ok, same LEAK, FAIL |
| final | 98.4%, 14 ok, PASS | 19 ok, PASS | 22 ok, PASS |

`sc346-v2.patch` applies alone, after `sc345-v2.patch` and before it; both orders give the same `bench.cjs`.
Its new NAMED lines sit after "knockback", away from sc345's. v2 files were restored; nothing committed there.

## Screenshots (1400px, light scheme)

- First pass, base vs new: `Read/` 0 differing pixels, `Read/heroes/` 6, research-project 48, `Browse/kit/` 0,
  one kit tile 0.
- The 6 and 48 are rendering noise. Three repeats per build: base vs new is 0 pixels on two of three pairs for
  research and `Read/heroes/`, and the odd shot differs just as much from another shot of the same build.
- Search "downtime projects", Downtime Projects list opened: base "34 more on this page", mostly blank rows;
  new "2 more on this page", both with text.
- Empty section rows before -> after: Downtime Projects 32 -> 0, Research Projects 13 -> 0, Crafting Projects 15 -> 0.

## Artifacts

- Ledger dir `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc346-search-noise/`:
  `sc346-v2.patch`, `sc346-r1-search-base.png`, `sc346-r1-search-new.png`, this report.
- Scratch `/tmp/claude-1000/s/281410877227/scratchpad/sc346-r1-impl/`: `base3134/{data,docs,site}`,
  `final/{data,docs,site}`, `shots/`, `index-diff-final.log`, `compare-final.log`, `bench-*.log`, `rank2.log`,
  `diag.log`, `g-test.log`, `g-validate.log`.

## Drive-by fixes

None.

## Follow-ups

- `Read/summoner/other-summoners/` shows the literal text `## Advancement Features` (present at base and final).
  The embedded Devil Detective card carries the markdown that `augmentSummonerRetainerPages` appended to the leaf,
  and it is not processed inside the raw-HTML wrapper.
- Title ties between a landing and a same-named chapter are decided by body text; the bench had no case for book
  titles until `sc346-v2.patch`.

## Round 2 (review fixes, rebased onto f029984)

Every number here is from base **steel-etl f029984** against tip **13c65d5**, both built fresh with `mkdocs build`.
Where this section and round 1 disagree, this section is current.

### Fixes

- **F1 (R6):** `Read/` is written by the base's own code again, with no wrapper and no boost. The book landings keep both.
  Helpers renamed to `bookLandingGrid` and `bookLandingFrontmatter`. Why they differ (`Read/` cards carry book
  descriptions found nowhere else, book landing cards repeat chapter text) is said in the code comment,
  `site-builder.md`, `ARCHITECTURE.md` and the spec.
- **F2:** one sentence each in the `search_boost.go` header and `site-builder.md`'s `search_boost.go` section.
  The v2 decision record's sentence is in `sc346-v2.patch`, with no v2 commit.
- **F3:** `(?i)` on the heading and id expressions, with a `<H3 ID="a">` case. The other listed forms are unchanged.
- **CHANGELOG:** reworded to "that book's list of chapters under Books", so it cannot be read as `Read/`.

### History

The two steel-etl commits were rewritten in place, so neither ever excludes `Read/`. `7ae2c9d` alone builds and
passes all 8 test packages. One superproject commit, pointer at `13c65d5`. The workspace main moved twice more
(32d54815, then 97c69c75); the last move changed only ledger docs and the `draw-steel-elements` pointer, so
nothing was rebuilt for it. The worktree's `draw-steel-elements` was fast-forwarded to the pinned bb88d9b0.

### Comparisons

- `sc346-index-diff.py`: removed 60, all embedded-heading entries (32 / 15 / 13, as before SC-775); added 0;
  changed exactly `Read/beastheart/`, `Read/bestiary/`, `Read/heroes/`, `Read/summoner/` (text 670/889/3406/899 -> 0,
  boost none -> 2, title same). The `Read/` entry is identical (505 chars).
- `Read/index.md` and its built `index.html`: byte-identical. Data: 37,348 files, 0 differing.
- Docs: 7 of 7,336 differ. `Read/heroes/downtime-projects.md`, `Browse/rule/downtime/crafting-project.md` and
  `research-project.md` (60 heading attributes); the four `Read/<book>/index.md` (wrapper + boost frontmatter).
- Built HTML: 6,705 pages, 7 differ; heading ids and all ids identical on every page.

### Gates (at `13c65d5`)

- `go build`, `go vet`: exit 0. `go test -count=1 ./...`: 8 packages ok.
- `gofmt -l internal cmd`: 9 files, identical to f029984's own list, none touched by this branch.
- `validate --scc-stable`: passed; 3,110 SCC stubs in both builds, `docs/scc` identical.
- New tests on f029984 source: `TestMarkSearchExcluded_HeadingsWithIDs` and `TestBuildBookIndexesUseCards` fail.
  Without the boost commit: `TestBuildBookIndexesUseCards` fails.

### Bench (`--gate`)

| Run | #1 | Named + absent | Gate |
|---|---|---|---|
| base, unpatched | 98.4% | 14 ok | PASS |
| new, unpatched | 98.4% | 14 ok | PASS |
| new, sc346-v2.patch | 98.4% | 20 ok | PASS |
| new, sc345 then sc346 | 98.4% | 23 ok | PASS |
| new, sc346 then sc345 | 98.4% | 23 ok | PASS |
| base, sc346-v2.patch | 98.4% | 19 ok, LEAK "flow of play" | FAIL |

The patch now adds NAMED "rulebook" -> `Read/` and the decision-record sentence. It applies alone and in both
orders with `sc345-v2.patch`, with the same resulting diff. v2's main has since gained a home-banner commit
(b890d08a) that touches neither file in the patch.

### First result per query

| Query | base | new |
|---|---|---|
| rulebook | `Read/` | `Read/` |
| core rulebook | `Read/` | `Read/` |
| hero book | `Read/` | `Read/` |
| monster book | `Read/` | `Read/` |
| draw steel books | `Read/bestiary/` (506.4; `Read/` 424.7) | `Read/` (424.6) |
| books | `Read/` | `Read/` |
| flow of play | `Read/heroes/for-the-director/` | `Read/heroes/for-the-director/` |
| the summoner | `Read/summoner/` | `Read/summoner/` |
| the beastheart | `Read/beastheart/` | `Read/beastheart/` |
| draw steel heroes | `Read/heroes/` | `Read/heroes/` |
| draw steel monsters | `Read/bestiary/` | `Read/bestiary/` |

"draw steel books" is the one change: the Monsters book landing won it at base on its chapter cards' text.
"flow of play" no longer returns `Read/heroes/` at all (third at base).

### Round 2 artifacts

- `sc346-v2.patch` (replaced) and this report, in the ledger dir.
- `/tmp/claude-1000/s/281410877227/scratchpad/sc346-r2-impl/`: `base/{data,docs,site}`, `tip/{data,docs,site}`,
  `index-diff.log`, `compare.log`, `bench-*.log`, `rank.log`, `g-test.log`, `g-validate.log`, `red-*.log`,
  `commit1.log`, `sc346-v2.r1.patch` (the round 1 patch).

### Drive-by fixes

None.

### Follow-ups

- None new. The literal `## Advancement Features` item is already filed (SC-777).
