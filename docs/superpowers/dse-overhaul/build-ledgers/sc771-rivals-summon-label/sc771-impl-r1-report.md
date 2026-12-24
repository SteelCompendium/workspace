# SC-771 implementer report (rounds 1 to 3)

**DONE.** Final: steel-etl `c5b4cd0` on base `fa4403b`; workspace `ae02155d` on base `41fa2ad6`. Not pushed, no pointer bump.
Rivals read "Monster"; the Devil Detective's 3 summons and the Elementalist's Source of Earth read "Summon" (R6, R7).
Round 3 diff against `cca7717` on the same base: 5 files, 5 labels, "Monster" to "Summon", all Source of Earth; data identical.
Gates on `c5b4cd0`: build 0, vet 0, gofmt 0 files, `go test ./...` 8/8 ok, gen 0 WARN.
The round 1 and 2 sections below are history; "Round 3" has the current shas.

## Shas and bases

| Repo | Commit | Base (origin/main) | Subject |
|---|---|---|---|
| steel-etl | `f61055679e70f4335e2c9160f47975080ad78aa6` | `3c507f1edaf134e9be593440491c291ab1199498` | fix(site): label rivals "Monster", not "Summon" (SC-771) |
| workspace | `a9eda411b32af88f7f0b31d2e4c6f328e49c3253` | `9b9da243cec317b0fc93b445205a284e390319f6` | docs: changelog for the rival card label (SC-771) |

Both rebases were clean. The workspace status shows ` M steel-etl`, the expected unbumped pointer. v2 and the org site are clean and have no commits.

| Evidence | Code it came from |
|---|---|
| Gates above, final gen | `f610556` (base `3c507f1`) |
| BEFORE build | `478caf4` |
| AFTER build, docs diff, screenshots | `f376516`, the same patch on `478caf4` |
| New test failing on old code | function at `478caf4` with the new test file |

A first BEFORE/AFTER pair on `52926cb` is superseded.

## Change

- `internal/site/statblock_page.go`: removed `strings.Contains(typePath, "rival")`; added two lines to the doc comment.
- `internal/site/statblock_card_test.go`: three cases with real codes (Rival Fury, Rival Summoner: "Monster"; the Rival Summoner's skeleton minion: "Summon"). gofmt realigned the map.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`, above the SC-762 and SC-768 bullets.
- No steel-etl doc or `DESIGN.md` says rivals are labelled "Summon", so none changed.

On the old code the test fails on both rival cases: `= "Summon", want "Monster"`.

## BEFORE/AFTER diff (base 478caf4)

- gen and site: exit 0, 0 WARN lines each side.
- `W/data`: `diff -rq` reports 0 files.
- v2 docs: 39 files, 72 changed lines, 128 labels, all "Summon" to "Monster"; 0 other differences.

| Folder | Files | Labels |
|---|---|---|
| `Browse/monster/rival/index.md` | 1 | 32 |
| `Browse/monster/rival/<ech>/index.md` | 4 | 32 |
| `Browse/monster/rival/<ech>/rival-*.md` | 32 | 32 |
| `Read/bestiary/monsters.md` | 1 | 28 |
| `Read/summoner/other-summoners.md` | 1 | 4 |

The two Read pages are not Rivals listings: they print the statblocks inline in book order (the 28 Monsters-book rivals, the 4 Rival Summoners). No other file in `v2/docs` changed.

- Relabelled names: the 8 rival names, 16 uses each.
- Rival Summoner minion pages: 14 of 14 byte-identical, still "Summon".
- Label totals: Monster 1282 to 1410, Summon 475 to 347, Retainer 81 to 81.

## Hand-authored v2 source

Nothing in `v2/docs/javascripts`, `v2/docs/stylesheets` or `v2/overrides` keys on the label text. CSS styles the `sc-head__left-eyebrow` class (`steel-cardhead.css`, `steel-traits.css`) without regard to its text.

## Screenshots

1400px, light scheme (`data-md-color-scheme=default`), from `mkdocs build` in W/v2 (exit 0) written to scratch, served on 127.0.0.1:8771 after checking the served page matched the build. Server stopped by PID. The labels visible in them read "Monster".

## For the reviewer

- After `gen`, `git checkout -- docs/api/v1/` is not enough in the org site: gen also leaves untracked files there. I ran `git -C W/steelCompendium.github.io clean -fdq docs/api/v1/` as well.
- The review brief expects the Devil Detective's 3 summons to read "Summon". They read "Retainer" on the base too.

## Drive-by fixes:

None.

## Follow-ups:

- Devil Detective's summons (Gorrre, Razor, Violent; `mcdm.summoner.v1/monster.retainer.summoner.minion.statblock/…`) are labelled "Retainer": the `retainer` case in `statblockKindNoun` comes before the `summoner` case. R3 says they keep "Summon". Not changed (R2 limits the fix to removing the `rival` test). If they should read "Summon", it is a case-order decision.

## Paths

- Diff: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc771-rivals-summon-label/sc771-docs.diff`
- Screenshots: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc771-rivals-summon-label/sc771-rivals-after.png`, `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc771-rivals-summon-label/sc771-rival-fury-after.png`
- BEFORE/AFTER copies (base 478caf4): `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/before`, `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/after`
- Diff checkers: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/scripts/sc771_check.py`, `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/scripts/sc771_names.py`
- Final gate logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/sc771-final-test.log`, `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/sc771-final-gates.out`

## Round 2 (R6)

### Shas and bases

| Repo | Commit | Base (origin/main) | Subject |
|---|---|---|---|
| steel-etl | `cca771747feeb6f68e45e692468a187170611915` | `fa4403b4b31c19e1cbe38ba465c78dfc30ad575d` | fix(site): correct the label on rivals and the Devil Detective's summons (SC-771) |
| workspace | `ae31c0210513cea007f17a69249aee99c6f8d6ba` | `41fa2ad64d645d124e2f68337b240daebdd929cb` | docs: changelog for the rival and Devil Detective summon labels (SC-771) |

Still one commit each. One CHANGELOG conflict with the SC-764 bullet, resolved with this bullet on top and the landed bullets kept. The last workspace rebase (onto `41fa2ad6`, two docs files) came after the gates; it changes no code.

| Evidence | Code it came from |
|---|---|
| gorrre case failing | `f610556` (base `3c507f1`) with the new test cases |
| BEFORE build | `3c507f1` |
| AFTER build, `sc771-docs.diff` | `6cb7b33`, the same patch on `3c507f1` |
| build, vet, gofmt, tests, gen | `cca7717` (base `fa4403b`) |
| Screenshots | round 1 (`478caf4`), rival pages only |

### Change

`statblockKindNoun`: the `summoner` case now comes before `retainer`, with a comment saying why. Two more test cases: gorrre = "Summon" (failed on `f610556` with `= "Retainer", want "Summon"`) and devil-detective = "Retainer". The CHANGELOG bullet now names Gorrre, Razor and Violent.

### BEFORE/AFTER diff (base 3c507f1)

- gen and site: exit 0, 0 WARN lines each side.
- `W/data`: `diff -rq` reports 0 of 37336 files.
- v2 docs: 44 files, 81 changed lines, 128 labels "Summon" to "Monster", 15 "Retainer" to "Summon", 0 other differences.
- The 39 files from round 1 all changed again. The 5 extra files:

| File | "Retainer" to "Summon" |
|---|---|
| `Browse/monster/retainer/devil-detective.md` | 3 |
| `Browse/monster/retainer/summoner/minion/index.md` | 3 |
| `Browse/monster/retainer/summoner/minion/gorrre.md` | 1 |
| `Browse/monster/retainer/summoner/minion/razor.md` | 1 |
| `Browse/monster/retainer/summoner/minion/violent.md` | 1 |

`Read/summoner/other-summoners.md` (already one of the 39) also has 6: each summon prints once under the detective's "Summons" heading and once under its own.

- The Devil Detective's own label stays "Retainer" on its Browse page and the Read page.
- Label totals: Monster 1282 to 1410, Summon 475 to 362, Retainer 81 to 66.
- Rival Summoner minion pages: 14 of 14 byte-identical.

### State

steel-etl, v2 and the org site are clean (org `docs/api/v1/` restored and cleaned). The workspace shows two unstaged pointers: `steel-etl` (expected, unbumped) and `draw-steel-elements`: main moved its pin to `ceb80e08`, and W's checkout is still at `1ca93051`. I did not touch it. Landing must not commit that pointer.

### Paths (round 2)

- BEFORE/AFTER copies: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/r2-before`, `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/r2-after`
- Diff checker: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/scripts/sc771_check_r2.py`
- Gate logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/sc771-r2-final-gates.out`, `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/sc771-r2-final-test.log`

### Drive-by fixes / Follow-ups

None new. The round 1 follow-up is resolved by R6.

## Round 3 (R7)

### Shas and bases

| Repo | Commit | Base (origin/main) | Subject |
|---|---|---|---|
| steel-etl | `c5b4cd08296e55bbec5243cc8415ad7caa0cf5a5` | `fa4403b4b31c19e1cbe38ba465c78dfc30ad575d` | fix(site): correct the label on rivals and two kinds of summon (SC-771) |
| workspace | `ae02155d7f922d4ed091851638df832318ebe21c` | `41fa2ad64d645d124e2f68337b240daebdd929cb` | docs: changelog for the rival and summon card labels (SC-771) |

Neither main had moved, so no rebase. Still one commit each.

### Change

`statblockKindNoun`: the `summoner` case also matches `monster.summon.`; comments updated to say "summons" rather than "summoner summons". New test case `mcdm.heroes.v1/monster.summon.elementalist.statblock/source-of-earth` = "Summon", which failed on `cca7717` with `= "Monster", want "Summon"`. In the generated docs it is the only code under `monster.summon.`. The CHANGELOG bullet now names Source of Earth.

### Diff (cca7717 to c5b4cd0, both on fa4403b)

The `cca7717` side is the reviewer's branch build (`sc771-review-r1/branch`, read only).

- gen and site: exit 0, 0 WARN lines.
- Data (`data-unified`): `diff -rq` reports 0 of 37336 files.
- v2 docs: 5 files, 5 changed lines, 5 labels "Monster" to "Summon", 0 other differences:
  - `Browse/monster/summon/elementalist/source-of-earth.md` (its page)
  - `Browse/class/elementalist.md`
  - `Browse/feature/elementalist/level-8/8th-level-specialization-feature.md`
  - `Browse/feature/elementalist/level-8/summon-source-of-earth.md`
  - `Read/heroes/classes.md`
- That is the page and 4 cards (R7 says 3).
- Label totals: Monster 1410 to 1405, Summon 362 to 367, Retainer 66 to 66.

### State

steel-etl, v2 and the org site are clean (org `docs/api/v1/` restored and cleaned). The workspace shows only ` M steel-etl` (unbumped pointer); `draw-steel-elements` is at `ceb80e08`, matching the pin.

### Paths

- Diff: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc771-rivals-summon-label/sc771-docs-r3.diff`
- AFTER copy: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/r3-after`
- Diff checker: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/scripts/sc771_check_r3.py`
- Gate logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/sc771-r3-final-gates.out`, `/tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/sc771-r3-final-test.log`

### Drive-by fixes / Follow-ups

None.
