# SC-776 round 1: implementer report

## Summary (current state, after round 3)

- **DONE.** steel-etl `46e96c2..74bea46` (10 commits), superproject `2ba3d858..4a0017bc` (1 commit). Nothing pushed, nothing committed in v2, no Go change.
- 1,089 links added (954 into Heroes, 135 within the book), 2 retargeted, 1 removed.
- Source text unchanged. With links stripped, data, pages and API equal base `46e96c2`; all 6,705 built pages read the same; search index identical.
- Gates pass: `gen` 0 WARN, registry identical (3,110), build, vet, test (8 packages ok), `validate --scc-stable`, bench `--gate` (#1 98.4%).
- R10, R13, R18, R19 done. Companion ability tables stay plain (R11); ability data carries links (R12).
- The sections below up to "Round 2" describe round 1, with its old shas and counts.

## Commits

steel-etl (on `13c65d5`; origin had not moved):

| sha | section |
|---|---|
| `e8c92e1` | class introduction and level 1 |
| `41061c6` | companion stat blocks (1 Hide retarget, "weakened" unlinked) |
| `c3050c0` | companion rules to level 1 abilities (1 Hide retarget) |
| `2483c0f` | levels 2 to 5 |
| `0fed498` | levels 6 to 10 |
| `f512533` | rewards |
| `48396cf` | perks |
| `03415ae` | new `beastheart-linking-reference.md`, one new rule in `linking-guide.md`, `index.md` |

Superproject (on `687bae91`): `23355631`, pointer, `CHANGELOG.md`, `docs/scc-log.md`. No attribution lines in any message (checked with `git log --format=%B`).

## Evidence

- Source: every line equals the base once links are stripped. The file has 434 `scc` links before and 1,524 after.
- Data 37,348 files, site pages 7,234, API 3,113: **0 differ** once links are stripped and fenced YAML is parsed. Raw differences: 2,664 data, 228 pages, 2 API.
- The only non-link textual difference is YAML quoting in `ds-*` blocks (a value with a link is quoted). Nothing vanished; no card lost a line.
- Search index: 9,895 entries both sides, **no field differs**.
- Structured fields: names, costs, targets and stat grids are link-free. Companion stat block keywords, distance and usage are link-free. Class ability `keywords`, `distance`, `usage`, `action_type` and the class potency fields now carry links, as in Heroes.
- `mkdocs build`: 0 warnings. 140 book pages (5 Books, 135 Browse): 2,777 anchors, 0 broken, no raw Markdown. All 228 changed pages: 4,988 anchors, 0 broken, no link syntax in text or attributes. All 188 distinct targets open a page with the expected title.
- In the Books chapter, action type cells and power roll headers are drawn by the cards without links, so fewer `turn` (73 of 125), `power-roll` (23 of 65) and `triggered-action` (18 of 24) links show there than the source has. Ability cards do the same for Heroes.

## Terms still plain, and why

- `link_audit.py --book beastheart`: 0 truncated or wrong candidates. Its unlinked list is companion (first mention only), ferocity (R5), beastheart as keyword or heading, companion names in their own sections, skill and perk (generic), and table names.
- With `--terms-from heroes`: 0 truncated candidates. The rest are stat grid "Free Strike" labels, keyword tags ("Charge"), and ordinary English (grab, ride, shadow, order, wings, steel and so on).
- TSV terms: damage, save ends, creature, target, ally, enemy, ability, level, space, square, area, immunity, weakness and prose main action, maneuver and move action are plain because Heroes leaves them plain (R2).

## Judgment calls the rulings do not settle

Line numbers are in the Beastheart source.

1. **1050, 1140, 1699 and other distance cells:** `burst`, `cube` and `aura` link too. R3 names only Melee and Ranged; Heroes links the shapes.
2. **1329, 2038, 2376 and others:** "free triggered action" is linked whole, as the brief says. Heroes always writes `free [triggered action]` (106 times). "double edge" and "vertical push" follow Heroes (second word only).
3. **1177:** the "Triggered Action" column heading links, as in Heroes. All other column headings stay plain (301, 1836, 2136).
4. **279 to 295:** the Basics labels (Characteristics, Potency, Stamina, Recoveries) link, as in the Fury's Basics.
5. **2323:** "make a save" links to `rule.general/saving-throw`. Heroes has no such phrase; the reference table lists "save" as a variant.
6. **1822, 2112, 2429, 2439, 2441:** "ferocity" stays plain in the class features that change how it is gained, and in the Ferox text, as the Fury's own are. Only 1091 and 2536 link.
7. **328, 338:** "wild nature" plain (own section). **1109, 1175, 1508, 1832, 2132:** plain inside table names.
8. **2458:** only the chapter's own intro links "companion". The Trinkets (2462) and Leveled Treasures (2580) intros do not, reading "chapter text" as one unit.
9. **2550** "Lightbender fur" and **351** "white wolf" stay plain: a creature, not the companion.
10. Plain as ordinary English: 318 "Save Broadhurst", 332 "strikes from the shadows", 1035 "from any distance", 1091 "strike friends and foes", 2497 "pull a ... creature ... into the ring's ruby", 2536 "physical characteristics".
11. 1046 and 1537 are flavor lines that are not italic; left plain.
12. **830, 1157** and similar new "jump" uses stay plain, as in Heroes. The 3 existing `jump` links stay.
13. **808:** removed the link on "your grip on spatial reality is weakened"; it is not the condition.
14. **2700:** "Melee and Weapon keywords", "Charge keyword" are keyword tags.
15. **1269:** in "a leveled weapon, armor, implement", only "implement" links.

## Artifacts

In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc776-beastheart-linking-pass/`:

- `sc776-r1-links.tsv` (line, text, target, change, old target, then totals by target)
- `sc776-r1-feral-strike.png`, `sc776-r1-precious-collar.png`, `sc776-r1-companion-basilisk.png`
- `sc776-r1-index-abilities.png`, `sc776-r1-index-trinkets.png`, `sc776-r1-index-companions.png`
- `sc776-r1-implementer-report.md` (this file)

In `/tmp/claude-1000/s/281410877227/scratchpad/sc776-r1-impl/` (temporary): `base/` and `after/` (data, pages, API), `site-base/`, `site-after/`, `cmp-*.txt`, `targets.txt`, gate and bench logs, and the scripts (`link.py`, `skips.py`, `compare.py`, `check_site.py`).

All worktree trees are clean. `devbox run -c <worktree>/v2` had rewritten `v2/devbox.lock`; I restored it.

## Drive-by fixes:

None. The two Hide retargets and the "weakened" removal are R6 work.

## Follow-ups:

1. **Keyword chips on stat block pages do not render links** (the embedded ability card, `sb__feat`). Distance and action type do. Fixing the chips would let the 14 companion ability tables link.
2. **Flavor lines on companion stat block cards show literal asterisks** (`*The hellhound exhales infernal flames.*`). Present at base; 14 monster pages.
3. **Source typos, not fixed (R8):** 1002 "triggered free action" (linked whole); 1265 "You companion"; 2441 "to each to take"; 1424 "(Quick Build:" lacks italics; 1046 and 1537 flavor text lacks italics; 2348 "battle frenzied" against "battle-frenzied" elsewhere.
4. `linking-guide.md` still says "Link ALL instances of the term", which Heroes does not do for damage, maneuver, creature and others. I did not change it.

## Round 2

### Rebase

- steel-etl onto `46e96c2` (SC-777, SC-778), no conflict. The round 1 commits are now `b770489`, `c0a4c49`, `dd9c806`, `b6a9358`, `120d261`, `3940211`, `7121af7`, `8489ed1`.
- New commit `2c4df78`: R10, R13, R18, R19 (source, `linking-guide.md`, `beastheart-linking-reference.md`).
- Superproject onto `2ba3d858`. `CHANGELOG.md` conflicted as expected; every bullet stays, ours on top. Amended to `97e3f11b`.
- Upstream moved the `draw-steel-elements` pin, so I fast-forwarded that checkout in the worktree to `cd331874`. It is not part of our commit.

### Changes

- **R18:** "size" unlinked at 1103 (last one only), 1144, 2232. No other area-size link found.
- **R19:** first "jump" at 830 linked.
- **R10:** 11 links rewritten to `free [triggered action]` (one a table cell, 2376). **1002** "triggered free action" (a source typo, SC-780) stays linked whole: the words are out of order, so the Heroes form does not fit.
- **R13:** the two "Link when" bullets in `linking-guide.md` now say Heroes usage decides and every instance of a linked use is linked. I found no other sentence under "Linking Rules" that says otherwise.
- **Reference:** added the area-size rule, and one line giving the Heroes forms (`free [triggered action]`, `double [edge]`, `vertical [push]`).
- **Counts:** `scc-log.md` corrected to 1,089 (954, 135), as expected. The CHANGELOG bullet states no count.
- Round 1 judgment call 2 ("free triggered action" linked whole) is withdrawn.

### Comparison on the new base

Base `46e96c2` and tip `2c4df78`, each built from an emptied `data/data-unified`.

| what | files | raw differences | after stripping links |
|---|---|---|---|
| data, all formats | 37,348 | 2,664 | 0 |
| site pages (Markdown) | 7,234 | 228 | 0 |
| API | 3,113 | 2 | 0 |

- Built HTML, 6,705 pages each side: **0** differ in visible text or in attributes other than `href`, `data-src` and `class`; **0** differ in element classes outside `<a>`. So no card (class ability, treasure, perk, index) gained a quote mark or a backslash or lost text after SC-778.
- Search index: 9,895 entries each side, 0 differ.
- Registry identical, 3,110 codes.
- Link check: 140 book pages, 2,773 anchors, 0 broken; 228 changed pages, 4,981 anchors, 0 broken; 188 targets; no raw Markdown, none in attributes. `mkdocs build`: 0 warnings on both.
- Books chapter shortfall as in round 1 (`turn` 73 of 125, `power-roll` 23 of 65, `triggered-action` 18 of 24); the cards draw those labels without links.

### Gates on `2c4df78`

`gen` 0 WARN on both sides. build, vet, test (8 ok) and `validate --scc-stable` exit 0. Bench `--gate` passes on both builds: #1 98.4% (492 of 500), all named and absent queries ok.

### Artifacts

- `sc776-r2-links.tsv` in the ledger dir (replaces the r1 TSV).
- Scratch: `r2base/`, `r2after/`, `site-r2base/`, `site-r2after/`, `r2cmp-*.txt`, `r2html.txt`, `r2bench-*.log`, `r2gate-*.log`.
- The screenshots are from round 1 and were not retaken.

All trees are clean. No attribution lines in any commit message.

### Drive-by fixes:

None.

### Follow-ups:

None new. SC-779 (asterisks), SC-780 (typos) and SC-781 (Implement chips) are filed. The round 1 idea of rendering links in stat block keyword chips needs no ticket (R11).

## Round 3

Docs only: `74bea46` adds one sentence to the first "Link when" bullet of `linking-guide.md`, covering it and the next bullet ("every instance" contradicted the first-mention rule for "companion"): the two rules are about Heroes terms, and a book's own terms follow its term table. Superproject amended to `4a0017bc`. `git diff --stat 2c4df78..74bea46` shows only `docs/linking-guide.md`, so the round 2 builds and comparisons still hold. `go test -count=1 ./...` (8 ok) and `validate --scc-stable` pass. Neither `origin/main` had moved.
