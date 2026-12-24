# SC-748 implementer report, round 1

## Executive summary
- Verdict: DONE. steel-etl `4100447` (source fix) and `7854560` (lint, tests, docs); superproject `3f624e7` (CHANGELOG). Not pushed; no pointer bump; no attribution lines.
- Three rows fixed (6973, 11203, 14784). `ScanBrokenPipeTables` warns in `validate` and `gen`; 0 findings on the four books.
- Gates: build 0, vet 0, `gofmt -l` empty on touched files, `go test ./...` 8 ok + 1 no-test package, before and after.
- Output diff: 54 files, all from Gnoll Malice, Lizardfolk Malice, Absence of All Light and pages containing them; 2 of the 54 are API `generated` timestamps.
- Unfixed source fails the corpus test (3 findings) and the parser test (both abilities).

## Commits
- steel-etl (base bbbaeb4 = origin/main, re-fetched at the end)
  - 4100447 fix(monsters): add the missing table pipes in Iron Jaws, Net Trap and Absence of All Light (SC-748)
  - 7854560 feat(lint): warn on broken pipe-table rows in gen and validate (SC-748)
- superproject
  - 3f624e7 docs(changelog): Iron Jaws and Net Trap are whole again (SC-748)

## What changed
- `internal/content/pipe_table_lint.go` (+ test), wired in `internal/cli/validate.go` and `internal/pipeline/pipeline.go` (`WARN: <file>:<line>: <problem>` on stderr, per book).
- Tests: `internal/content/pipe_table_lint_test.go`, `internal/pipeline/pipe_table_warn_test.go`, `internal/cli/validate_pipe_table_test.go`.
- Docs: `docs/statblocks.md` "Broken pipe-table rows"; CHANGELOG bullet at the top of `## Unreleased`.

## Lint behaviour the reviewer should know
- A "run" is consecutive lines holding an unescaped `|` after HTML comments and `>` prefixes are removed. A line with no pipe ends it.
- Code fences are not treated specially (the sources have none containing pipes). Multi-line HTML comments are not handled (the sources have none).
- `validate` scans only the primary book or the file argument, like the SC-199 lint beside it. `gen --all` scans all four.

## Red run (all three typos restored, then reverted; `cmp` identical afterwards)
    Draw Steel Monsters.md:6973: table row is missing its closing `|`
    Draw Steel Monsters.md:11203: table row is missing its closing `|`
    Draw Steel Monsters.md:14784: table row is missing its opening `|`
    FAIL TestFeatureblockParser_SC748AbilitiesFromSource/Iron_Jaws, /Net_Trap

## Output diff (before = gen --all + site on unmodified bbbaeb4)
- data-unified, `en/books/monsters` and `en/unified`: `gnoll-malice` and `lizardfolk-malice` (json, yaml, md, md-linked, md-dse, md-dse-linked); `monster/dragon/statblock/gloom-dragon.md` (md, md-linked); `chapter/monsters.md` (md-linked).
- v2 docs: `Browse/monster/dragon/gloom-dragon.md` (copy-source attribute only); 11 gnoll-family and 7 lizardfolk-family statblock pages (embedded Malice band); `gnoll-malice.md`; `lizardfolk-malice.md`; `Read/bestiary/monsters.md`.
- API: `v1/index.json`, `v1/scc.json` (`generated` timestamp only).
- Unchanged: `classification.json`, `output/scc-to-path.json`.
- WARN lines in gen logs: 0 before, 0 after. `validate` on the Monsters file passes with no warnings section.

Full list:

    api/v1/index.json
    api/v1/scc.json
    data-unified/en/books/monsters/json/monster/gnoll/gnoll-malice.json
    data-unified/en/books/monsters/json/monster/lizardfolk/lizardfolk-malice.json
    data-unified/en/books/monsters/md/monster/dragon/statblock/gloom-dragon.md
    data-unified/en/books/monsters/md/monster/gnoll/gnoll-malice.md
    data-unified/en/books/monsters/md/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/books/monsters/md-dse/monster/gnoll/gnoll-malice.md
    data-unified/en/books/monsters/md-dse/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/books/monsters/md-dse-linked/monster/gnoll/gnoll-malice.md
    data-unified/en/books/monsters/md-dse-linked/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/books/monsters/md-linked/chapter/monsters.md
    data-unified/en/books/monsters/md-linked/monster/dragon/statblock/gloom-dragon.md
    data-unified/en/books/monsters/md-linked/monster/gnoll/gnoll-malice.md
    data-unified/en/books/monsters/md-linked/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/books/monsters/yaml/monster/gnoll/gnoll-malice.yaml
    data-unified/en/books/monsters/yaml/monster/lizardfolk/lizardfolk-malice.yaml
    data-unified/en/unified/json/monster/gnoll/gnoll-malice.json
    data-unified/en/unified/json/monster/lizardfolk/lizardfolk-malice.json
    data-unified/en/unified/md/monster/dragon/statblock/gloom-dragon.md
    data-unified/en/unified/md/monster/gnoll/gnoll-malice.md
    data-unified/en/unified/md/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/unified/md-dse/monster/gnoll/gnoll-malice.md
    data-unified/en/unified/md-dse/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/unified/md-dse-linked/monster/gnoll/gnoll-malice.md
    data-unified/en/unified/md-dse-linked/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/unified/md-linked/chapter/monsters.md
    data-unified/en/unified/md-linked/monster/dragon/statblock/gloom-dragon.md
    data-unified/en/unified/md-linked/monster/gnoll/gnoll-malice.md
    data-unified/en/unified/md-linked/monster/lizardfolk/lizardfolk-malice.md
    data-unified/en/unified/yaml/monster/gnoll/gnoll-malice.yaml
    data-unified/en/unified/yaml/monster/lizardfolk/lizardfolk-malice.yaml
    v2-docs/Browse/monster/dragon/gloom-dragon.md
    v2-docs/Browse/monster/gnoll/abyssal-hyena.md
    v2-docs/Browse/monster/gnoll/gnoll-abyssal-archer.md
    v2-docs/Browse/monster/gnoll/gnoll-abyssal-summoner.md
    v2-docs/Browse/monster/gnoll/gnoll-bonesplitter.md
    v2-docs/Browse/monster/gnoll/gnoll-cackler.md
    v2-docs/Browse/monster/gnoll/gnoll-carnage.md
    v2-docs/Browse/monster/gnoll/gnoll-chainflail.md
    v2-docs/Browse/monster/gnoll/gnoll-mage-mauler.md
    v2-docs/Browse/monster/gnoll/gnoll-malice.md
    v2-docs/Browse/monster/gnoll/gnoll-marauder.md
    v2-docs/Browse/monster/gnoll/gnoll-wildling.md
    v2-docs/Browse/monster/gnoll/tusker-demon.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-bloodeye.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-deathrex.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-grunt.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-malice.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-scaletooth.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-shellguard.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-skyterror.md
    v2-docs/Browse/monster/lizardfolk/lizardfolk-tonguer.md
    v2-docs/Read/bestiary/monsters.md

## Before / after JSON (from `en/books/monsters/json/monster/`)

```
### before: gnoll-malice (4 features)
[{"cost": "3 Malice", "icon": "🔳", "keywords": ["Area", "Ranged", "Weapon"], "name": "Iron Jaws", "usage": "Maneuver"}, {"effects": [{"effect": "A gnoll acting this turn drops an iron-jawed snare into the area. The first time any enemy moves into the area, they make an **Agility test**. If they were unaware of the snare, the test takes a bane.", "name": "Effect", "tier1": "6 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (save ends)", "tier2": "4 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (EoT)", "tier3": "No effect."}, {"effect": "While an enemy is [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) this way, each gnoll in the encounter gains an edge on strikes made against them.", "name": "Effect"}], "icon": "|", "name": "📏 1 cube within 3**   | **🎯 Special", "power_roll": {"tiers": {"high": "No effect.", "low": "6 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (save ends)", "mid": "4 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (EoT)"}}, "sections": [{"label": "Effect", "text": "A gnoll acting this turn drops an iron-jawed snare into the area. The first time any enemy moves into the area, they make an **Agility test**. If they were unaware of the snare, the test takes a bane."}, {"label": "Effect", "text": "While an enemy is [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) this way, each gnoll in the encounter gains an edge on strikes made against them."}]}]
### before: lizardfolk-malice Net Trap (3 features)
[{"cost": "3 Malice", "effects": [{"effect": "**Area, Ranged, Weapon** |   **Maneuver** | |--------------------------|---------------:| | **📏 1 cube within 3**   | **🎯 Special** |"}, {"effect": "A lizardfolk acting this turn sets up a net trap into the area. The first time an enemy steps into a square with a net trap, they make an **Agility test**. If the creature was unaware of the trap, they take a bane on the test.", "name": "Effect", "tier1": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (save ends).", "tier2": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (Eot).", "tier3": "No effect."}, {"effect": "Any creature not also [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by a net trap who is [adjacent](scc.v1:mcdm.heroes.v1/rule.combat/adjacent) to a creature [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by the trap can free them as a maneuver.", "name": "Effect"}], "icon": "🔳", "intro": "**Area, Ranged, Weapon** |   **Maneuver** | |--------------------------|---------------:| | **📏 1 cube within 3**   | **🎯 Special** |", "name": "Net Trap", "power_roll": {"tiers": {"high": "No effect.", "low": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (save ends).", "mid": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (Eot)."}}, "sections": [{"label": "Effect", "text": "A lizardfolk acting this turn sets up a net trap into the area. The first time an enemy steps into a square with a net trap, they make an **Agility test**. If the creature was unaware of the trap, they take a bane on the test."}, {"label": "Effect", "text": "Any creature not also [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by a net trap who is [adjacent](scc.v1:mcdm.heroes.v1/rule.combat/adjacent) to a creature [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by the trap can free them as a maneuver."}]}]
### after: gnoll-malice (3 features)
[{"cost": "3 Malice", "distance": "1 cube within 3", "effects": [{"effect": "A gnoll acting this turn drops an iron-jawed snare into the area. The first time any enemy moves into the area, they make an **Agility test**. If they were unaware of the snare, the test takes a bane.", "name": "Effect", "tier1": "6 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (save ends)", "tier2": "4 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (EoT)", "tier3": "No effect."}, {"effect": "While an enemy is [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) this way, each gnoll in the encounter gains an edge on strikes made against them.", "name": "Effect"}], "icon": "🔳", "keywords": ["Area", "Ranged", "Weapon"], "name": "Iron Jaws", "power_roll": {"tiers": {"high": "No effect.", "low": "6 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (save ends)", "mid": "4 damage; [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) (EoT)"}}, "sections": [{"label": "Effect", "text": "A gnoll acting this turn drops an iron-jawed snare into the area. The first time any enemy moves into the area, they make an **Agility test**. If they were unaware of the snare, the test takes a bane."}, {"label": "Effect", "text": "While an enemy is [bleeding](scc.v1:mcdm.heroes.v1/condition/bleeding) this way, each gnoll in the encounter gains an edge on strikes made against them."}], "target": "Special", "usage": "Maneuver"}]
### after: lizardfolk-malice Net Trap (3 features)
[{"cost": "3 Malice", "distance": "1 cube within 3", "effects": [{"effect": "A lizardfolk acting this turn sets up a net trap into the area. The first time an enemy steps into a square with a net trap, they make an **Agility test**. If the creature was unaware of the trap, they take a bane on the test.", "name": "Effect", "tier1": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (save ends).", "tier2": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (Eot).", "tier3": "No effect."}, {"effect": "Any creature not also [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by a net trap who is [adjacent](scc.v1:mcdm.heroes.v1/rule.combat/adjacent) to a creature [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by the trap can free them as a maneuver.", "name": "Effect"}], "icon": "🔳", "keywords": ["Area", "Ranged", "Weapon"], "name": "Net Trap", "power_roll": {"tiers": {"high": "No effect.", "low": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (save ends).", "mid": "[Restrained](scc.v1:mcdm.heroes.v1/condition/restrained) (Eot)."}}, "sections": [{"label": "Effect", "text": "A lizardfolk acting this turn sets up a net trap into the area. The first time an enemy steps into a square with a net trap, they make an **Agility test**. If the creature was unaware of the trap, they take a bane on the test."}, {"label": "Effect", "text": "Any creature not also [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by a net trap who is [adjacent](scc.v1:mcdm.heroes.v1/rule.combat/adjacent) to a creature [restrained](scc.v1:mcdm.heroes.v1/condition/restrained) by the trap can free them as a maneuver."}], "target": "Special", "usage": "Maneuver"}]
```

## Drive-by fixes:
None.

## Follow-ups:
- Unmodified bbbaeb4 already differs from the committed generated output: 47 files in v2 `docs/` and 688 in `steelCompendium.github.io` `docs/api/`. The next deploy will carry those along with this change.
- `validate` with no argument checks only the primary (Heroes) book, so its warnings never cover Monsters, Beastheart or Summoner.

## Worktree state
steel-etl, v2 and steelCompendium.github.io are clean. The superproject shows only the expected ` M steel-etl` pointer. Gitignored generated files remain in the worktree (`data/data-unified/`, `steel-etl/output/`, `steel-etl/classification.json`).

## Evidence
All under /tmp/claude-1000/s/281410877227/scratchpad/sc748-impl-r1/ :
`before/`, `after/`, `changed-files.txt`, `v2-tokens.txt`, `abilities-before-after.txt`, `before-test.log`, `after-test.log`, `before-gen.log`, `after-gen.log`, `after-validate-monsters.log`, `unit.log`, `red.log`.

## Round 2 (review r1: L1, L2, L3, stray pipes)

Verdict: DONE. On top of 7854560; not pushed, no pointer bump, no attribution lines. steel-etl origin/main still bbbaeb4.

- steel-etl bd122b4 fix(monsters): drop the stray pipes after the Ashen Hoarder's Claw and Blade effect (SC-748)
- steel-etl c29e442 fix(lint): report pipe tables with no valid separator row (SC-748)
- superproject ffe3e17e docs(changelog): note the Claw and Blade stray pipes (SC-748)

Changes:
- L1: a run with no valid separator row and at least one line opening with `|` gives one finding, "table rows have no valid separator row", on the first such line. Comments updated.
- L2: cause of the Iron Jaws split corrected in `docs/statblocks.md` and the `pipe_table_lint.go` header; the docs passage mentions the separator check.
- L3 and L1 tests: five broken-row cases (nested blockquote without opening pipe, last line without closing pipe, bare `>` line before the body row, separator deleted, separator without its inner pipe) and a prose-only case.
- Monsters line 2937: stray `|  |` and the whitespace before it removed (1 line).

Gates: build 0, vet 0, `gofmt -l` empty on the six touched Go files, `go test ./...` 8 ok + 1 no-test package. Four-book corpus test passes (0 findings); 0 WARN lines in the gen log.

Output diff against the r1 "after" (18 files; 2 are API `generated` timestamps). In the other 16 the only difference is the removed text:

    api/v1/index.json
    api/v1/scc.json
    data-unified/en/books/monsters/json/monster/ashen-hoarder/statblock/ashen-hoarder.json
    data-unified/en/books/monsters/md/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/books/monsters/md-dse/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/books/monsters/md-dse-linked/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/books/monsters/md-linked/chapter/monsters.md
    data-unified/en/books/monsters/md-linked/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/books/monsters/yaml/monster/ashen-hoarder/statblock/ashen-hoarder.yaml
    data-unified/en/unified/json/monster/ashen-hoarder/statblock/ashen-hoarder.json
    data-unified/en/unified/md/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/unified/md-dse/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/unified/md-dse-linked/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/unified/md-linked/chapter/monsters.md
    data-unified/en/unified/md-linked/monster/ashen-hoarder/statblock/ashen-hoarder.md
    data-unified/en/unified/yaml/monster/ashen-hoarder/statblock/ashen-hoarder.yaml
    v2-docs/Browse/monster/ashen-hoarder/ashen-hoarder.md
    v2-docs/Read/bestiary/monsters.md

steel-etl, v2 and steelCompendium.github.io are clean; superproject shows only ` M steel-etl`.
Evidence, same folder as r1: `r2-after/`, `r2-changed-files.txt`, `r2-unit.log`, `r2-test.log`, `r2-gen.log`, `r2-site.log`, `r2-status.txt`.
