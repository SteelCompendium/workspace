# SC-775 round 1: implementer report

## Summary

- STATUS: DONE (round 3). Tip: steel-etl `f029984`, workspace `5e43f192`, not pushed. v2 has no commit.
- 155 links (Beastheart 94, Summoner 61); sources identical to the base with links stripped. 27 of 27 treasures keep all four project fields.
- "Minions" now opens Monster Basics (which holds "Using Minions"); "elementalist" opens the Elementalist page, on every page showing either.
- Against round 2, data and docs differ only by these two links (the API only by its timestamp). Registry byte-identical, warnings 0.
- Card lines (round 2): Heroes 97 / 97, Beastheart 14 / 14, Summoner 13 / 13.
- Gates pass: build, vet, test (8 ok), validate, `mkdocs build`, search bench 98.4% PASS.
- Sections before "Round 3" record rounds 1 and 2 as they stood.

## The defect (round 1)

`steel-etl/internal/site/cards.go`, `treasureCard` (about lines 530 to 535) reads `bodyLabeledLine(body, "Item Prerequisite")` and `bodyLabeledLine(body, "Project Source")`. `bodyLabeledLine` matches the exact prefix `**Label:**`, so `**[Item Prerequisite](...):**` does not match and the line is left off the card. `bodyLabeledLineLoose`, a few lines below, handles linked labels (`projectCard` uses it). "Project Goal" and "Roll Characteristic" survive: the label is plain, or the card reads the frontmatter first.

| Treasure index cards | Base: Prerequisite / Source | After: Prerequisite / Source |
|---|---|---|
| Beastheart (14) | 12 / 9 | 0 / 0 |
| Summoner (13) | 13 / 13 | 0 / 0 |
| Heroes (97) | 0 / 0 | 0 / 0 |

Proposed change (not made; the brief says to stop first):

```go
if v := firstNonEmpty(parseFrontmatterField(fm, "item_prerequisite"), bodyLabeledLineLoose(body, "Item Prerequisite")); v != "" {
```

and the same for `project_source`. `item_prerequisite` and `project_source` are in the frontmatter of all 124 treasure pages (97 Heroes, 14 Beastheart, 13 Summoner), already split correctly. So this would restore the 47 lines, add the lines Heroes cards have been missing, and repair Precious Collar's card, which at the base ran all three fields into "Prerequisite". No Go change was tried or tested.

Screenshots: `sc775-r1-cards-base.png` and `sc775-r1-cards-after.png` (same folder).

## Commits

- steel-etl `08f6e99`: both book sources and `docs/linking-guide.md`.
- workspace `be4dd434`: pointer, `CHANGELOG.md`, `docs/scc-log.md`.
- v2: nothing. Neither message carries a trailer. Bases were still `origin/main` after fetch (3134af8, 61fedcea).

The linking guide lacked two rules I applied (treasure project labels; a named chapter or section of another book), so I added both.

## Links

`sc775-r1-added-links.tsv` lists every link (book, line, text, target). Beastheart 94: 56 label links, 35 characteristics, 3 others. Summoner 60: 52 label links, 8 others. Matches the ledger.

## Builds

`gen --all` and `site` at base and after; warnings 0 in all four logs; `classification.json` byte-identical.

| Tree | Files changed | Only by added links |
|---|---|---|
| data-unified | 446 (302 md, 72 json, 72 yaml) | all 446 |
| v2/docs | 50 | 43; the other 7 are treasure index pages that lost lines |
| API | 2 (`index.json`, `scc.json`) | only `generated` differs |

No file was added or removed in any tree. JSON and YAML were compared parsed, markdown as text, both with links stripped.

## Treasure fields

27 treasures, JSON and YAML: all four project fields present before and after, 0 differences with links stripped. Precious Collar: prerequisite "One collar worn by a royal pet", source "Texts or lore in Vaslorian", goal "150" are unchanged; the characteristic changes only by its two links.

## Built HTML

`mkdocs build` passed after (104 s) and on a scratch copy of the base docs. 6,705 pages on each side.

- Added anchors: Books 154 (equal to the 154 source links), Browse 164. All targets exist, with the expected titles. Full list: `sc775-r1-html-links.tsv`.
- "Kits" (4 anchors) opens `Read/heroes/kits/`; "Perks" (15) opens `Read/heroes/perks/`.
- "Minions" opens `Browse/rule/organization/minion/`.
- One anchor lost: the "size" link on `Browse/treasure/1st-echelon/trinket/`, part of Snakerattle Bangle's dropped Prerequisite line.

Screenshots (1440 px, served locally): `sc775-r1-beastheart-treasure.png` (Precious Collar), `sc775-r1-summoner-treasure.png` (Snakerattle Bangle). Both show the links.

## Gates

| Gate | Result |
|---|---|
| `go build ./...` | exit 0 |
| `go vet ./...` | exit 0 |
| `go test -count=1 ./...` | exit 0, 8 packages ok |
| `steel-etl validate --scc-stable` | exit 0, "Validation passed" |
| `bench.cjs --gate` | exit 0, #1 98.4%, all named and absent queries ok |

No tests added: this round is content only. All worktree repos are clean. Generated `data/data-unified/` and `v2/site/` (both ignored) are left in the worktree.

## Drive-by fixes

None.

## Follow-ups

- Heroes treasure cards lack Prerequisite and Source today (above). The proposed change covers it; if it is not approved here, it needs a ticket.

## Round 2

Rulings R8 and R9.

### Change

- steel-etl `3ee9b3b`: `treasureCard` reads `item_prerequisite` and `project_source` from the frontmatter, then `bodyLabeledLineLoose`. I also corrected the nearby comment, which said the parser does not put the project fields in the frontmatter.
- Test `TestTreasureCardPrerequisiteAndSource` (`internal/site/cards_test.go`): linked labels through the body fallback, frontmatter winning over a run-together body line, and no line when neither has a value. It failed before the fix and passes after.
- workspace `f288c4df`: pointer and a separate CHANGELOG bullet. No trailers. `docs/site-builder.md` does not describe these card lines, so it is unchanged.

### Card lines

| Treasure cards | Cards | Base: Prerequisite / Source | Now |
|---|---|---|---|
| Heroes | 100 | 0 / 0 | 97 / 97 |
| Beastheart | 14 | 12 / 9 | 14 / 14 |
| Summoner | 13 | 13 / 13 | 13 / 13 |

The only cards without lines are Blade of a Thousand Years, Encepter and Mortal Coil, which have no project fields. That is 248 lines on 12 index pages (47 at the base).

On the base build, seven Beastheart cards ran fields together: Precious Collar, Bandana of Invisibility, Battle Wings, Cavalry Armor, Longclaw, Rampant Shield and Thorn Dragonscale. Horned Champion had neither line. None does now.

### Docs and data

- v2/docs: 55 files differ from the base (round 1: 50; the extra 5 are index pages with only Heroes cards). The 12 treasure index pages differ only by the card lines; the other 43 only by added links. No page differs for another reason.
- data-unified: identical to the round 1 output (446 files against the base, only added links). API: only `generated`. Treasure fields and registry as in round 1.

### Built HTML

- Card lines appear on the 12 treasure index pages and nowhere else as treasure cards. (`Browse/project/` has Prerequisite and Source lines of its own project cards, unchanged.)
- Links inside treasure card lines, all opening existing pages: "size" to Size and Space, "devil" to Devil, "time raider" to Time Raider, "high elf" to High Elf. A click on "size" in the browser opened its rule page, so the card's own link does not cover it.
- Against the base site: Books 154 added anchors, Browse 167 (164 plus devil, time raider, high elf), 0 broken, 0 pages losing an anchor. List: `sc775-r2-html-links.tsv`.

Screenshot: `sc775-r2-cards-after.png` (Precious Collar and Quantum Satchel).

### Gates

`go build`, `go vet`, `go test -count=1 ./...` (8 packages ok) and `validate --scc-stable` exit 0. `gen` and `site` warnings 0. `mkdocs build` exit 0 (102 s). `bench.cjs --gate` PASS, #1 98.4%. All worktree repos are clean; `origin/main` is still 3134af8 (steel-etl) and 61fedcea (workspace).

### Follow-ups

None open. The round 1 follow-up (Heroes card lines) is fixed here.

## Round 3

Rulings R10 and R11.

### Change

- steel-etl `f029984`: Summoner 4225 "Minions" now links `mcdm.monsters.v1/chapter/monster-basics`; Summoner 495 "elementalist" links `mcdm.heroes.v1/class/elementalist`.
- workspace `5e43f192`: pointer and `docs/scc-log.md` (155, 61, "the other 12", both targets). The CHANGELOG bullet and the linking-guide rule still read correctly, so they are unchanged.
- `sc775-r1-added-links.tsv` now holds the 155 links, with the Minions row replaced.
- No trailers. `origin/main` is still 3134af8 (steel-etl) and 61fedcea (workspace).

### Compared with round 2

- data-unified: 28 files (20 md, 4 json, 4 yaml), Summoner only, each differing only by these links.
- v2/docs: 4 files (`Browse/class/summoner.md`, `Browse/feature/summoner/level-1/essence.md`, `Read/summoner/summoner-advice.md`, `Read/summoner/the-summoner-class.md`).
- API: `index.json` and `scc.json`, `generated` only. `classification.json` byte-identical to the base. `gen` and `site` warnings 0.

### Built site

- Only those four pages changed any anchor.
- "elementalist" opens `Browse/class/elementalist/` ("Elementalist") from all three pages that show the sentence: the Summoner class page, the Essence feature page and the Books Summoner Class chapter.
- "Minions" opens `Read/bestiary/monster-basics/` ("Monster Basics"), which has the `using-minions` heading, from the one page that shows the sentence (Books, Summoner Advice).

### Gates

`go build`, `go vet`, `go test -count=1 ./...` (8 packages ok) and `validate --scc-stable` exit 0. `mkdocs build` exit 0 (179 s). `bench.cjs --gate` PASS, #1 98.4%. All worktree repos are clean.
