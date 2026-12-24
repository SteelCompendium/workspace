# SC-756 implementer report, round 1

Current state (fix round, see end): steel-etl 01c7be5d, superproject 696ffc41; 29 removed, 13 re-pointed. The lines below are round 1.
Status: DONE. steel-etl d35a2608 (book), a20f824e (linking guide); superproject 5c2502f8 (CHANGELOG, scc-log). No pointer bump, no push, nothing committed in v2.
R5 holds: stripped book byte-identical; 28 links removed, 13 re-pointed, 0 added.
Gates: build/vet exit 0; test exit 0, 8/8 packages ok; gen --all exit 0, 0 WARN; site exit 0, 0 WARN. Registry byte-identical, 3,109 codes.
Outputs: 586 files differ (data 522, v2 61, API 2, source 1); links stripped, only the 2 API `generated` timestamps differ.
Note: Browse/kit/vuken.md has no Growing Ferocity line; the requested line is pasted from the Fury pages instead (below).

## Method notes
- Bases did not move: steel-etl origin/main 941f3e9, workspace origin/main f7d83074.
- Line numbers: brief 10606 is 10605 (primordial power), brief 12044 is 12043 (wall of ice); words matched.
- Old and new gen/site ran in mirrored copies (git archive of steel-etl at 941f3e9 / d35a2608, plus v2 and org-site docs/api) under the scratch folder, so W/v2 and W/steelCompendium.github.io were never written and needed no restore. Same commands and relative layout as W/justfile. a20f824e adds docs only.
- git status: steel-etl, v2, org-site clean. Superproject shows only ` M steel-etl` (pointer, deliberately not bumped).
- No lint test added (R6).

## Changed files per format
| format | books/heroes | unified |
|---|---|---|
| clean | 1 | - |
| json | 40 | 40 |
| yaml | 40 | 40 |
| md | 39 | 39 |
| md-dse | 39 | 39 |
| md-dse-linked | 39 | 39 |
| md-linked | 64 | 63 |

v2/docs/Browse 54, v2/docs/Read 7, SCC API 2 (timestamp only), classification.json and scc-to-path.json identical. File sets identical (48,199 each, none added or removed).
json/yaml have one file more than md (feature/shadow/level-1/im-no-threat); md-linked has more because it renders full subtrees.

## One example per kind
```
## data/books/heroes/clean :: data/data-unified/en/books/heroes/clean/Draw Steel Heroes.md
  - world/saint):** A legendary disciple of a god who can grant [divine power](scc.v1:mcdm.heroes.v1/feature.conduit.level-10/divine-power) to creatures w
  + world/saint):** A legendary disciple of a god who can grant divine power to creatures who venerate them.
## data/books/heroes/json :: data/data-unified/en/books/heroes/json/chapter/gods-and-religion.json
  - rule.world/saint) and heroes feature characters of enormous [divine power](scc.v1:mcdm.heroes.v1/feature.conduit.level-10/divine-power) battling over 
  + rule.world/saint) and heroes feature characters of enormous divine power battling over the soul of a normal person with no station or power or inherit
## data/books/heroes/md-dse-linked :: data/data-unified/en/books/heroes/md-dse-linked/chapter/gods-and-religion.md
  - e/world/saint.md) and heroes feature characters of enormous [divine power](../feature/conduit/level-10/divine-power.md) battling over the soul of a no
  + e/world/saint.md) and heroes feature characters of enormous divine power battling over the soul of a normal person with no station or power or inherit
## data/books/heroes/md-linked :: data/data-unified/en/books/heroes/md-linked/chapter/classes.md
  - ut the enemies most worthy of your wrath and place a divine [judgment](../feature/ability/censor/level-1/judgment.md) upon them, censoring them with t
  + ut the enemies most worthy of your wrath and place a divine judgment upon them, censoring them with the power of your god. You have the following abil
## data/books/heroes/yaml :: data/data-unified/en/books/heroes/yaml/chapter/gods-and-religion.yaml
  - rule.world/saint) and heroes feature characters of enormous [divine power](scc.v1:mcdm.heroes.v1/feature.conduit.level-10/divine-power) battling over 
  + rule.world/saint) and heroes feature characters of enormous divine power battling over the soul of a normal person with no station or power or inherit
## steelCompendium.github.io :: steelCompendium.github.io/docs/api/v1/index.json
  -   "generated": "2026-12-24T17:01:07Z",
  +   "generated": "2026-12-24T17:01:25Z",
## v2/docs/Browse :: v2/docs/Browse/class/censor.md
  - ut the enemies most worthy of your wrath and place a divine <a href="../../feature/ability/censor/level-1/judgment/">judgment</a> upon them, censoring
  + ut the enemies most worthy of your wrath and place a divine judgment upon them, censoring them with the power of your god. You have the following abil
## v2/docs/Read :: v2/docs/Read/heroes/classes.md
  - ut the enemies most worthy of your wrath and place a divine <a href="../../../Browse/feature/ability/censor/level-1/judgment/">judgment</a> upon them,
  + ut the enemies most worthy of your wrath and place a divine judgment upon them, censoring them with the power of your god. You have the following abil
```

## Generated site pastes
Fury class table, 1st level (v2/docs/Browse/class/fury.md:62):
```
| 1st   | [Primordial Aspect](../feature/fury/level-1/primordial-aspect.md), [Ferocity](../feature/fury/level-1/ferocity.md), [Growing Ferocity](../feature/fury/level-1/growing-ferocity.md), [Aspect Features](../feature/fury/level-1/1st-level-aspect-features.md), [Aspect Triggered Action](../feature/fury/level-1/aspect-triggered-action.md), [Mighty Leaps](../feature/fury/level-1/mighty-leaps.md), [Fury Abilities](../feature/fury/level-1/fury-abilities.md)           | Signature, 3, 5           | -                |
```
Vuken Growing Ferocity line (v2/docs/Browse/feature/fury/vuken/growing-ferocity.md:19; on that page the link resolves to the page itself):
```
<p>As your ferocity grows, you gain benefits as noted on the <a href="../../../../kit/vuken/">Vuken</a> <a href="../growing-ferocity/">Growing Ferocity</a> table. Benefits are cumulative except where an improved benefit replaces a lesser benefit.</p>
```
Same line in the class page (v2/docs/Browse/class/fury.md:2281):
```
<p>As your ferocity grows, you gain benefits as noted on the <a href="../../kit/vuken/">Vuken</a> <a href="../../feature/fury/vuken/growing-ferocity/">Growing Ferocity</a> table. Benefits are cumulative except where an improved benefit replaces a lesser benefit.</p>
```

## Changed links (R5 proof output)
```
old bytes 2845282 new bytes 2843468
stripped old 1985533 stripped new 1985533 byte-identical: True
line counts 29512 29512
links old 18027 new 17999
removed 28 re-pointed 13 added/other 0 total 41
changed lines 40
line | words | old code | new code
475 | divine power | scc.v1:mcdm.heroes.v1/feature.conduit.level-10/divine-power | removed
969 | tooth and claw | scc.v1:mcdm.heroes.v1/feature.fury.level-2/tooth-and-claw | removed
4815 | judgment | scc.v1:mcdm.heroes.v1/feature.ability.censor.level-1/judgment | removed
5190 | sentenced | scc.v1:mcdm.heroes.v1/feature.ability.censor.level-2/sentenced | removed
5379 | divine power | scc.v1:mcdm.heroes.v1/feature.conduit.level-10/divine-power | removed
6181 | divine power | scc.v1:mcdm.heroes.v1/feature.conduit.level-10/divine-power | removed
7952 | avatar | scc.v1:mcdm.heroes.v1/feature.conduit.level-10/avatar | removed
9544 | unfettered | scc.v1:mcdm.heroes.v1/feature.fury.level-5/unfettered | removed
9578 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
9633 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
9633 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
9673 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
9685 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
9692 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
10232 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
10524 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
10605 | primordial power | scc.v1:mcdm.heroes.v1/feature.fury.level-10/primordial-power | removed
10779 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
10853 | kit bonuses | scc.v1:mcdm.heroes.v1/feature.fury.boren/kit-bonuses | removed
10862 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-1/growing-ferocity
10867 | primordial ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-10/primordial-ferocity | removed
10932 | primordial ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-10/primordial-ferocity | removed
10984 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.corven/growing-ferocity
11000 | primordial ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-10/primordial-ferocity | removed
11052 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.raden/growing-ferocity
11068 | primordial ferocity | scc.v1:mcdm.heroes.v1/feature.fury.level-10/primordial-ferocity | removed
11118 | Growing Ferocity | scc.v1:mcdm.heroes.v1/feature.fury.boren/growing-ferocity | scc.v1:mcdm.heroes.v1/feature.fury.vuken/growing-ferocity
12043 | wall of ice | scc.v1:mcdm.heroes.v1/feature.ability.null.level-6/wall-of-ice | removed
12243 | feedback loop | scc.v1:mcdm.heroes.v1/feature.ability.talent.level-1/feedback-loop | removed
12567 | subterfuge | scc.v1:mcdm.heroes.v1/feature.shadow.level-10/subterfuge | removed
14527 | parry | scc.v1:mcdm.heroes.v1/feature.ability.tactician.level-1/parry | removed
16537 | choreography | scc.v1:mcdm.heroes.v1/feature.ability.troubadour.level-1/choreography | removed
17785 | jam session | scc.v1:mcdm.heroes.v1/feature.ability.troubadour.level-9/jam-session | removed
18364 | Shock and Awe | scc.v1:mcdm.heroes.v1/feature.tactician.level-7/shock-and-awe | removed
21945 | take two | scc.v1:mcdm.heroes.v1/feature.ability.troubadour.level-5/take-two | removed
25590 | fancy footwork | scc.v1:mcdm.heroes.v1/feature.ability.swashbuckler/fancy-footwork | removed
26133 | stand fast | scc.v1:mcdm.heroes.v1/feature.censor.level-5/stand-fast | removed
26437 | shower of blood | scc.v1:mcdm.heroes.v1/feature.ability.fury.level-9/shower-of-blood | removed
27150 | divine power | scc.v1:mcdm.heroes.v1/feature.conduit.level-10/divine-power | removed
27352 | Unquenchable Fire | scc.v1:mcdm.heroes.v1/feature.ability.elementalist.level-9/unquenchable-fire | removed
27993 | seek and destroy | scc.v1:mcdm.heroes.v1/feature.ability.fury.level-6/seek-and-destroy | removed
```

## Drive-by fixes
None.

## Follow-ups
- Pre-existing, unchanged here: v2/docs/Browse/kit/vuken.md and boren.md show a dash in all 8 kit stat boxes (the Vuken page also has an empty Equipment box), although the book's Vuken `##### Kit Bonuses` gives +9 Stamina per echelon, +2 Speed, +2/+2/+2 melee damage, +1 Disengage. Only these two pages were checked.

## Evidence (scratch; may be cleared by a reboot)
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756-r5-proof.txt
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756_prove_r5.py
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756-output-diff.txt
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756_diff_outputs.py
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756-changed-files.txt
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756-examples.txt
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/build-old
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/build-new
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/gen-old.log
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/gen-new.log
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/site-old.log
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/site-new.log
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/gates.out
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/go-test.log
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/go-build.log
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/go-vet.log
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756-book-old.md
- /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/sc756-book-new.md

## Fix round (review r1)

Bases unmoved (941f3e9, f7d83074). New commits, nothing pushed, no pointer bump, nothing in v2:
- steel-etl 059f8e1884e4cfb0ac3d48e92cc1052996325efb, book: first "tactical doctrine" on line 13764 unlinked.
- steel-etl 01c7be5de176a11d2f0aec2790eef3c53bdc9036, linking guide: sentence on things a feature creates.
- superproject 696ffc41196eab7d742598012bf4dfdc31a6710a, scc-log counts 29 and 28.

R5 against 941f3e9: byte-identical stripped (1,985,533 bytes); 29 removed, 13 re-pointed, 0 added. The only new row is 13764.
Gates: build/vet/test exit 0, 8/8 packages ok; gen --all exit 0, 0 WARN; site exit 0, 0 WARN; 3,109 codes; registry identical to base and to round 1.
Output diff, round 1 new vs fix-round new: 24 entries differ. data 17 (clean 1; json/yaml/md/md-dse/md-dse-linked 1 per tree; md-linked 3 per tree), v2 Browse 2, v2 Read 1, API 2 (timestamps), sources 2 (book, guide).
With links stripped, only the API timestamps and the guide differ (the guide shows as a whole added section because round 1's mirror was taken at d35a2608, before the guide commit). Changed links: only "tactical doctrine". The second link on that line remains.
Trees: steel-etl, v2, org-site clean; superproject only ` M steel-etl`.

Evidence in /tmp/claude-1000/s/281410877227/scratchpad/sc756-impl-r1/: sc756-r5-proof-fix.txt, sc756-output-diff-fix.txt, sc756-changed-files-fix.txt, gates.out, go-test.log (round 1 copies: gates-r1.out, go-test-r1.log), gen-new2.log, site-new2.log, build-new2/.
