# SC-705 round 1: implementer report

## Executive summary
- DONE. steel-etl `910d006` (content), `07c6f21` (lint, script, tests, docs); superproject `d95059b4` (CHANGELOG, scc-log). Not pushed, no pointer bump, no attribution lines.
- 101 links fixed. With links stripped the Heroes source is byte-identical to c29e442.
- Gates: build 0, vet 0, gofmt clean on touched Go files, `go test ./...` 8/8 packages ok, gen 0 WARN.
- Lint on the OLD source prints 101, not 102: there are 68 mid-word endings, not 69.
- Output: 1005 files differ, all only by link spans (two API files only by the `generated` stamp). v2 changes: 98 Browse + 14 Read files.
- Outside scope, not fixed: 14 `[prone and]` links and 1 `[and prone]` link cover the word "and".

## Base
`git fetch origin`: steel-etl origin/main still c29e442; no rebase.

## Content (910d006)
| Change | Count |
|---|---|
| comma moved out of the link (`WEAK, [prone]`, and line 17291) | 25 |
| `land [prone]` | 4 |
| link removed: arranged 2, impatience 1, instability 1 | 4 |
| suffix moved in: bonuses 23, teleported 15, teleportation 5, supernaturally 5, force moves 3, talent traditions 3, nobles 1, force movement 1, shadow colleges 1, prone creatures 1, NPCS 1 | 59 |
| link removed: renowned 5, Renowned Warrior 1, implementing 1, objectively 1, interested 1 | 9 |

Line 26412: link removed. The other two names in that list ("Charge!", "Student of War") are unlinked, and "Renowned" is an adjective (R5). Elsewhere some benefit names do link a whole game term (e.g. `*Sly [Devil]:*`, line 26690). Nothing else was judged differently from the brief.

101 vs 102: the brief's split gives 32 + 1 + 69. A second count with `grep -P '\]\(scc[^)]*\)\w'` also finds 68 endings.

Other books, same patterns: beastheart 0, monsters 0, summoner 0.

R8: links stripped, old and new are both 1,985,020 bytes, sha256 `4758ef58...95771f6`, identical (`r8.py`, `r8.out`).

## Lint, script, tests (07c6f21)
- `internal/content/link_boundary_lint.go` (`ScanLinkBoundaries`), wired into `pipeline.go` and `validate.go` beside SC-748's loop. One finding per link; first match wins in the order starts mid-word, ends mid-word, leading space/punctuation, trailing space. The quote includes the whole word on both sides.
- "Digit" is `unicode.IsDigit`; combining marks do not count (an emoji variation selector before `[` must not warn).
- Tests: `link_boundary_lint_test.go` (bad shapes, clean shapes, corpus), `pipeline/link_boundary_warn_test.go`, `cli/validate_link_boundary_test.go`.
- Corpus test with one `l[and prone]` put back: FAIL, `Draw Steel Heroes.md:271: link starts mid-word: "l[and prone]"`; restored: rc 0.
- Old source through `validate`: 101 warnings = 68 ends + 32 starts + 1 punctuation (`oldlint.log`).
- `link_apply.py`: skips and lists mid-word matches, protects `scc:` and `scc.vN:` links, writes `scc.v1:`. Checked on a scratch doc (1 replaced, 2 skipped, 3 existing links untouched). No committed test: the repo has no Python tests.

## Output diff (BEFORE at c29e442, AFTER at 07c6f21; gen --all + site with v2/site.yaml)
Changed files (books / unified): json 70/69, yaml 70/69, md 65/64, md-dse 65/64, md-dse-linked 65/64, md-linked 113/112, clean 1. v2 docs: Browse 98, Read 14. API: index.json and scc.json (`generated` only). No file added or removed.

Check: after reducing every markdown link (including the `&#91;`-escaped ones in v2 `data-*` attributes) to its text and blanking `generated`, all 1005 pairs are identical. No file gained a link target it did not lose elsewhere in the same file.

Kinds (examples):
1. comma moved: `A < WEAK[, prone](…)` -> `A < WEAK, [prone](…)` (conduit judgments-hammer)
2. `l[and prone](…)` -> `land [prone](…)`
3. suffix moved in: `[bonus](…)es` -> `[bonuses](…)` (heroes clean)
4. link removed: `[renown](…)ed` -> `renowned` (career/farmer, all formats)

Formats without link markup: none; every format that changed carries links.

Power roll tiers, `unified/json/feature/ability/conduit/level-1/judgments-hammer.json` (yaml the same):
```
before "tier1": "3 + I holy damage; A < WEAK[, prone](scc.v1:mcdm.heroes.v1/condition/prone)",
after  "tier1": "3 + I holy damage; A < WEAK, [prone](scc.v1:mcdm.heroes.v1/condition/prone)",
before "tier2": "6 + I holy damage; A < AVERAGE[, prone](scc.v1:mcdm.heroes.v1/condition/prone)",
after  "tier2": "6 + I holy damage; A < AVERAGE, [prone](scc.v1:mcdm.heroes.v1/condition/prone)",
same   "tier3": "9 + I holy damage; A < STRONG, [prone and](scc.v1:mcdm.heroes.v1/condition/prone) can't stand (save ends)"
```
Same keys (`roll`, `tier1`, `tier2`, `tier3`) before and after.

gen WARN lines: BEFORE 0, AFTER 0 (site logs 0 too).

## Trees
steel-etl, v2, steelCompendium.github.io: `git status` clean. Superproject shows only the unbumped `steel-etl` pointer.

## Drive-by fixes:
- `scripts/link_apply.py` had the main checkout's book path hard-coded; it now uses the book of its own checkout. Named in the commit message.

## Follow-ups:
1. Links that cover a neighbouring "and": `[prone and]` x14 (Heroes lines 6779, 7285-7287, 7375, 7376, ...) and `[and prone]` x1 (line 15704). Whole words, so the lint and this ticket's rule pass them. List: `edge.out`.
2. Audit scripts: `link_audit.py` and `link_audit_category.py` exit 0 but read names from `workspace/data/data-rules/en/md`, which does not exist, so their reports are empty. `link_audit_sectioned.py` runs, but reads the main checkout's book, has fixed class line ranges, and like the other two matches only `scc:` links, so it counts `scc.v1:` links as unlinked (267 "unlinked" prone).

## Evidence
`/tmp/claude-1000/s/281410877227/scratchpad/sc705-impl-r1/`: `snap-before/`, `snap-after/`, `diffrq.txt`, `classify.py`, `classify.out`, `urls.py`, `urls.out`, `r8.py`, `r8.out`, `oldlint.log`, `corpus-broken.log`, `gates.out`, `test.log`, `gen-before.log`, `gen-after.log`, `examples.out`, `edge.out`.

## Round 2 (ruling R9)

DONE. steel-etl `c5ae41f` (content), superproject `9c5b53a4` (scc-log). Round 1 commits unchanged; not pushed; no pointer bump; no attribution lines. origin/main still c29e442.

- 27 links tightened, all in Heroes: `[prone and]` 14, `[are prone]` 9, `[is prone]` 2, `[and prone]` 1, `[are not prone]` 1. Beastheart, Monsters, Summoner: 0. Total links changed by the branch: 128.
- R8 holds against origin/main: 1,985,020 bytes both sides, same sha256 (`r8-round2.out`).
- `go build` 0, `go vet` 0, `go test ./...` 8/8 ok (`test-round2.log`). gen --all 0 WARN, site 0 WARN.
- Against the round 1 BEFORE snapshot: 1237 files differ, none added or removed; all identical after reducing links to text and blanking `generated`; no file gained a link target it did not lose.

| Format | books / unified |
|---|---|
| json | 86 / 85 |
| yaml | 86 / 85 |
| md | 81 / 80 |
| md-dse | 81 / 80 |
| md-dse-linked | 81 / 80 |
| md-linked | 137 / 136 |
| clean | 1 |

v2 docs: Browse 122, Read 14. API: 2 (`generated` only).

judgments-hammer tier3 is now `9 + I holy damage; A < STRONG, [prone](scc.v1:mcdm.heroes.v1/condition/prone) and can't stand (save ends)`.

The CHANGELOG bullet is still true and is unchanged. steel-etl, v2 and the org site are clean; the superproject shows only the unbumped `steel-etl` pointer.

Left as they are, not named in R9 (Heroes lines): `[prone target]` x4 (5599, 5616, 6474, 17511), `[creature prone]` x2 (11113, 11115), `[land prone]` x1 (10263), `[while prone]` x2 (16113, 21673). `[while prone]` also covers a connecting word.

Evidence added: `fix2.py`, `r8-round2.out`, `gates-round2.out`, `test-round2.log`, `gen-after2.log`, `site-after2.log`, `snap-after2/`, `diffrq2.txt`, `classify2.out`, `urls2.out`.

## Round 3 (review fixes)

DONE. steel-etl `a04f1f1` (content), `069d2e4` (link_apply.py, linking guide); superproject `f9d02493` (scc-log counts). No amend, push or pointer bump; no attribution lines. origin/main still c29e442.

1. `[while prone]` -> `while [prone]` on Heroes lines 16113 and 21673 (0 in the other books). R8 holds against origin/main: 1,985,020 bytes, same sha256 (`r8-round3.out`).
2. Medium 1: `link_apply.py` now also skips a display text that is empty, starts with whitespace or `,;:.`, or ends with whitespace; docstring, skip message and summary line reworded.
3. Low 1: clause added to the linking guide beside the whole-words rule.
4. scc-log: 29 and 130.

Reproduction on scratch copies with prone unlinked on line 17291 (`repro.py`, `repro.out`):

| Run | c5ae41f script | new script |
|---|---|---|
| `(, prone)`, line 17291 only | 1 replacement, wrote `[, prone]` | 0 replacements, 1 skipped |
| `(prone)`, line 17291 only (normal match) | n/a (ran after the bad write) | written; 2 replacements on the line (both unlinked "prone"s there) |
| `(ranged)`, whole book | 1 replaced, L22682 and L27556 skipped | 1 replaced, L22682 and L27556 skipped |

Gates: build 0, vet 0, `go test ./...` 8/8 ok (`test-round3.log`), gen --all 0 WARN, site 0 WARN.

Output against the round 1 BEFORE snapshot: 1250 files differ, none added or removed; all identical after reducing links to text and blanking `generated`; no file gained a link target it did not lose.

| Format | books / unified |
|---|---|
| json | 87 / 86 |
| yaml | 87 / 86 |
| md | 82 / 81 |
| md-dse | 82 / 81 |
| md-dse-linked | 82 / 81 |
| md-linked | 138 / 137 |
| clean | 1 |

v2 docs: Browse 123, Read 14. API: 2 (`generated` only).

steel-etl, v2 and the org site are clean; the superproject shows only the unbumped `steel-etl` pointer.

Still linked as before, not named in any ruling: `[prone target]` x4, `[creature prone]` x2, `[land prone]` x1.

## Round 5 (rebase onto SC-753)

DONE, no findings. Nothing pushed, no pointer bump, no attribution lines.

steel-etl rebased onto 8402de0 with no conflicts; `range-diff c29e442..15e9474 8402de0..HEAD` marks all six `=`:
```
910d006 = a83c9f9 fix(heroes): make every link cover whole words
07c6f21 = 27b46f0 fix(lint): warn on links that start or end mid-word
c5ae41f = 40d5eb8 fix(heroes): link only "prone", not the word beside it
a04f1f1 = c0203f6 fix(heroes): link only "prone" after "while"
069d2e4 = d639c1b fix(links): skip bad link text in link_apply.py
15e9474 = fe61e56 docs(linking): say the lint does not check connecting words
```

- R8 against 8402de0: all four books identical with links stripped (`r8-round5.out`).
- build 0, vet 0, gofmt clean on touched Go files, `go test -count=1 ./...` 8/8 ok (`test-round5.log`). gen --all and site: 0 WARN, both BEFORE and AFTER.
- New BEFORE built from scratch clones of steel-etl 8402de0, v2 86f1b88990 and org site e7101b1a (`r5base/`); AFTER from fe61e56 in W.
- 1250 files differ, none added or removed; all identical after reducing links to text and blanking `generated`; no file gained a link target (`check5.out`).
- SC-753 fields, 173 changed data JSON files: same key and list shape; `name` (255), `cost` (50), `ability_type` (44), `usage` (82), `level` (92) values all identical, raw (`fields5.out`). None of the 30 call-forth output files changed.

| Format | books / unified |
|---|---|
| json | 87 / 86 |
| yaml | 87 / 86 |
| md | 82 / 81 |
| md-dse | 82 / 81 |
| md-dse-linked | 82 / 81 |
| md-linked | 138 / 137 |
| clean | 1 |

v2 docs: Browse 123, Read 14. API: 2 (`generated` only).

Superproject rebased onto origin/main 0c45e316: `db8ffd1c`, `bbfce227`, `d7c14254`. One conflict, CHANGELOG.md top of `## Unreleased`; both bullets kept, SC-705 then SC-753, texts unchanged. data-sdk-npm fast-forwarded 4eb6517 -> 0efdae5 on branch sc705-linker-midword. `diff origin/main...HEAD` is CHANGELOG.md and docs/scc-log.md only; `status -s` is ` M steel-etl` only. steel-etl, v2, org site and data-sdk-npm clean.
