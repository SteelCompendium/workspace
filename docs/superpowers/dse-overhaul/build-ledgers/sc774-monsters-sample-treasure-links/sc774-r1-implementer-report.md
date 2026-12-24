# SC-774 round 1: implementer report

**DONE_WITH_CONCERNS.** steel-etl `c958bb6` (links, linking guide) and `970267c` (site fix); superproject `c675242` (pointer, CHANGELOG, scc-log). Not pushed, landed or deployed.
103 links added (Monsters 89, Beastheart 14), R9 included; both sources equal 87e1b87 with links stripped.
**Concern: one Go change the brief did not ask for.** The site builder placed every chapter link inside the linking page's book, so all 17 Monsters chapter links opened missing pages. Fixed in `970267c`, with one test.
Gates on `970267c`: build, vet, test (8 packages ok), `validate --scc-stable` all exit 0; search bench PASS, #1 98.4%.
`gen` 0 warnings before and after; registry byte-identical; `mkdocs build` 0 warnings; 212 built anchors checked, 0 errors.
No v2 commit and no v2 patch. All trees clean; both repos 0 behind `origin/main`.
**Round 3 (last section) supersedes all shas, totals and counts: tips are `3134af8` and `4e61e92` on the new mains, 138 links.**

## Links added

Every link with line, displayed text and target: `sc774-r1-evidence/links.tsv` (all targets are `scc.v1:mcdm.heroes.v1/<code>`).

| Monsters lines | Links |
|---|---|
| 63-68, 184, 199, 208, 327, 817, 826, 1262, 1286, 17282, 17327, 18711 | 17 chapter names |
| 425, 429, 17282, 17327 | 12 classes (`fury's` and `talent's` include the possessive) |
| 5587-5593, 6664-6677, 12529-12531, 15243-15246, 15882-15884 | 22 treasures, 3 titles, 8 enhancement names, 8 "enhancement", 5 "Project Sources", 6 "Wealth"/"wealth" |
| 15261, 20040, 24953 | 3 "Find a Cure" |
| 18713-18716 | Item Prerequisite, Project Source, Project Roll, Characteristic, Project Goal |

Beastheart: 1259 (5 consumable, Healing Potion, Lachomp Tooth), 1263 (3 trinket, Necklace of the Bayou), 2458 (trinkets, leveled treasures), 2580 (leveled treasures).

"Characteristic" is linked because the Heroes book links both halves of "Project Roll Characteristic".

## The site builder fix

- Before this change no book but Heroes had a link to a Heroes chapter, so the fault had never shown. `mkdocs build` on the first after-build reported `./combat.md`, `./kits.md` and others missing under `Read/bestiary/`.
- `linkedBookFolder` (`steel-etl/internal/site/build.go`): a chapter link stays in the linking page's book when that book has the chapter, and otherwise goes to the first book in `source_dirs` order that does. `rewriteSectionLinks` gained a variadic `books` argument, so existing callers in tests are unchanged.
- Test `TestBuildGroupByBookLinksToAnotherBooksChapter` failed before the fix and passes after. `docs/site-builder.md` updated.
- Effect compared with the build without it: only the chapter link paths on 6 pages changed (`bestiary` to `heroes`); no other byte of text, and no data file.
- Limit: `md-linked` paths carry no book, so a Beastheart or Summoner page naming the Heroes "Rewards" or "Perks" chapter would still open its own. No source does that today.

## Builds and data

Base (87e1b87) and final (970267c) built with `gen --all` then `site --config ../v2/site.yaml`.

- 209 files differ: 188 data files, 19 v2 pages, `api/v1/index.json` and `scc.json`. None added or removed.
- All 209: equal once links are stripped, and no link removed (`sc774-r1-evidence/diff.txt`, every file listed). The two API files differ only in the `generated` timestamp. v2 pages needed HTML-unescaping first, because the copy-source attribute holds `&#91;text](path)`.
- Lines 20040 and 24953: the link is present in JSON, YAML, md-dse and md-dse-linked for the zombie and werewolf statblocks.
- `classification.json` and `docs/scc/` identical.
- Unified data: every new chapter link resolves to the Heroes chapter, including `heroes/rewards.md`. In the per-book `books/monsters/` trees they do not resolve, because those trees hold only that book; other cross-book links there behave the same way.

## Audit

`link_audit.py --terms-from heroes --type treasure` (`sc774-r1-evidence/audit.txt`):

- Monsters: 4 left. Three plain "trinkets" (6651, 7357, 12525; R7) and "Divine Vine" at 1670, an ability name.
- Beastheart: 0. The audit misses the singular "trinket" mentions listed under Follow-ups.

## Built HTML and screenshots

- 19 changed pages (five group pages, Medusa, Rival, Shambling Mound, zombie, werewolf, two rule pages, both Monsters Books pages, the Beastheart class, feature and Books pages): every added link is an anchor that opens an existing page with the target's title (compared without case). The two Books pages together hold all 89 Monsters links. `sc774-r1-evidence/html-check.txt`.
- Screenshots at 1440 px, served locally, opened in Brave: `sc774-r1-evidence/hag-goodies.png`, `sc774-r1-evidence/devil-temptations.png`.

## Gates

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `go test -count=1 ./...` | exit 0; 8 packages ok, 1 without tests |
| `validate --scc-stable` | exit 0, passed (compares all four books' codes) |
| `validate` on the Monsters and Beastheart files | exit 0, 0 warnings |
| `bench.cjs --gate` | PASS; #1 98.4% (492/500), all named and absent cases ok |
| `mkdocs build` | exit 0, 0 warnings, 118 s |

## Drive-by fixes

None. The site builder fix is required by R9.

## Follow-ups

- Beastheart singular "trinket" is still plain at 1265, 2462, 2467, 2519, 2541 and 2561, outside the lines R6 names. The linking guide says to link all instances.
- Monsters 18715 "Reason or Intuition" (and 18705 "Reason test") are plain; Heroes links characteristic names.
- Monsters 67 lists "Discovering Lore, Finding a Cure, Crafting Treasures" as plain topic names.
- The builder limit above (same-named chapters).
- Books pages have sentence-case browser titles ("Downtime projects") under title-case headings. Not caused by this change.

## Round 2

Three round 1 follow-ups, as ruled in the ledger. steel-etl `ee3b003`; superproject `71847f3` (pointer, scc-log counts, CHANGELOG bullet). Not pushed. No v2 commit or patch.

**Links added in this round (20):**

| Line | Text | Target (`mcdm.heroes.v1/`) |
|---|---|---|
| Monsters 67 | Discovering Lore; Finding a Cure; Crafting Treasures | `project/discover-lore`; `project/find-a-cure`; `project/craft-treasure` |
| Monsters 18705 | Reason; test | `rule.character/reason`; `rule.test/test` |
| Monsters 18715 | Reason; Intuition | `rule.character/reason`; `rule.character/intuition` |
| Beastheart 1265 | trinket | `rule.treasure/trinket` |
| Beastheart 2462 | trinket; echelon | `rule.treasure/trinket`; `rule.general/echelon` |
| Beastheart 2467, 2519, 2541, 2561 | echelon and trinket in each | `rule.general/echelon`; `rule.treasure/trinket` |
| Beastheart 2585 | leveled armor treasures | `rule.treasure/leveled-treasure` |
| Beastheart 2666 | leveled weapon treasures | `rule.treasure/leveled-treasure` |

All nine target codes exist in the generated Heroes data.

**Judgment call at 2585 and 2666.** These two group intros name leveled treasures with "armor" or "weapon" inside the phrase, so the whole phrase is one link. Heroes also links the whole phrase in its matching intros, but to `chapter/rewards`. I did not copy that target: from a Beastheart page it would open Beastheart's own Rewards chapter (the builder limit above). No other plain trinket, echelon or leveled treasure prose remains in that chapter; headings stay plain.

**Totals:** 123 (Monsters 96, Beastheart 27). `sc774-r1-evidence/links.tsv` is the full cumulative list, and `diff.txt`, `html-check.txt`, `audit.txt` and `bench.log` there are refreshed.

**Checks on `ee3b003`:**

- Source: both files equal 87e1b87 with links stripped; line counts unchanged.
- Data and docs against the base: 209 files differ, all by added links only (API files: timestamp only); registry and `docs/scc/` identical.
- `gen` and `site`: exit 0, 0 warnings. `mkdocs build`: exit 0, 0 warnings.
- Built HTML: 19 changed pages, 239 anchors, 0 errors; the two Monsters Books pages hold all 96 Monsters links.
- `go build`, `go vet`, `go test -count=1` (8 packages ok, 1 without tests), `validate --scc-stable`, `validate` on both files: all exit 0, 0 warnings.
- `bench.cjs --gate`: PASS, #1 98.4% (492/500), 14 named and absent cases ok.
- Treasure audit: Monsters 4 (the R7 "trinkets" and "Divine Vine"), Beastheart 0.
- Screenshots not retaken: the Hag and Devil pages are byte-identical to the round 1 build.

## Round 3

Review fixes, then a rebase because both mains moved. Tips: steel-etl `3134af8` on `4335c22`; superproject `4e61e92` on `cf0ed36b`. Not pushed. No v2 commit or patch. All trees clean.

**Commits after the rebase**

| Before | After | |
|---|---|---|
| `c958bb6` | `b7e1c05` | links, linking guide |
| `970267c` | `ca74671` | site builder fix |
| `ee3b003` | `c1648fb` | round 2 links |
| `eb1b4fc` | `3134af8` | round 3 (review findings) |

- `git range-diff 87e1b87..eb1b4fc 4335c22..3134af8`: all four `=` (unchanged). No conflicts.
- Superproject: one commit `4e61e92` for the whole effort, replacing `c675242` and `71847f3`. Both pointer bumps named shas the rebase replaced. SC-773's CHANGELOG bullet is kept; the commit adds one line to that file. `range-diff` pairs `c675242` with `4e61e92` (pointer, subject, bullet and counts differ) and shows `71847f3` as dropped.
- SC-773's new code adds no call to `rewriteSectionLinks` and resolves no chapter link itself. Its index cards read the stored page markdown, whose links are already rewritten. No rule or project index page differs between the new base and tip.

**Changes since round 2 (net 15 links)**

- 6 "troubadour"/"censor" in Customizing Rivals, possessive inside the link.
- "shadows" at 4039 and 14584.
- 8 hero ability and feature names: 425, 429, 17603-17605, 17610-17612.
- "Project Goal" unlinked at 18716.
- `docs/site-builder.md` says the first book in `source_dirs` order wins. The test has a third book, listed first in `Books`, so only `source_dirs` can decide; it fails if the rule is changed to "last wins".
- CHANGELOG bullet rewritten in short sentences; scc-log counts updated.

**Totals:** 138 (Monsters 111, Beastheart 27). `links.tsv`, `diff.txt`, `html-check.txt`, `audit.txt`, `bench.log` and both screenshots in `sc774-r1-evidence/` are from this tip.

**Checks, with base outputs rebuilt at `4335c22`**

- Source: both files equal `4335c22` with links stripped; line counts unchanged.
- Data and docs: 235 files differ, all by added links only (API files: timestamp only). Registry and `docs/scc/` identical.
- `gen` and `site`: exit 0, 0 warnings, base and tip. `mkdocs build` on the tip: exit 0, 0 warnings.
- Built HTML: 21 changed pages, 267 anchors, 0 errors; the two Monsters Books pages hold all 111 Monsters links.
- `go build`, `go vet`, `go test -count=1` (8 packages ok, 1 without tests), `validate --scc-stable`, `validate` on both files: all exit 0, 0 warnings.
- `bench.cjs --gate`: PASS, #1 98.4% (492/500), 14 named and absent cases ok.
- Treasure audit: Monsters 4 (the R7 "trinkets" and "Divine Vine"), Beastheart 0.

