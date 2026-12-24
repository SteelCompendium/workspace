# SC-760 implementer report, round 1

Status: DONE. steel-etl 25def946 (book), 9ac312b7 (linking guide); superproject 2b504313 (CHANGELOG, scc-log). No pointer bump, no push, nothing in v2.
R6 holds: stripped book byte-identical; 239 links removed, 13 re-pointed, 0 added. All 13 new codes (5 distinct) are in the registry.
Gates: build/vet/test exit 0, 8/8 packages ok; gen --all exit 0, 0 WARN; site exit 0, 0 WARN. Registry byte-identical, 3,109 codes.
Outputs: file sets identical (48,199); links stripped, only the guide and the 2 API `generated` timestamps differ.
Two rows look wrong (applied anyway): 26928 "peace bringer" (R3), 2668 "Prone" (R4).

## Rows that look wrong under R2 to R5 (applied as the TSV says)
- 26928 `peace bringer` (REMOVE): the Peace Bringer title's own flavor line, "There goes Diana, peace bringer." The words name the title on its own page (R3).
- 2668 `Prone` (REMOVE): "Prone heroes scrambled to their feet." The word has its rule meaning, in fiction (R4).
- Weak, for information: 8044 `speed` (REMOVE), "Air abilities allow you to manipulate speed, quickness, flight, and breath" (R5 "in doubt, the link stays").

## Bases and method
- Bases did not move: steel-etl origin/main 01c7be5, superproject origin/main 76e1d315. TSV line numbers matched.
- Apply script checked words and old_code on all 252 rows (230 lines) before writing; no mismatch.
- Old and new gen/site ran in mirrored copies (git archive of steel-etl at 01c7be5 / 9ac312b, plus v2 and org-site docs/api), same commands and layout as W/justfile.
- git status: steel-etl, v2, steelCompendium.github.io clean. Superproject shows only ` M steel-etl` (pointer, not bumped).
- No lint test (R7).

## R6 proof
```
old bytes 2843399 new bytes 2833248
stripped old 1985533 stripped new 1985533 byte-identical: True
line counts 29512 29512
links old 17998 new 17759 difference 239
removed 239 re-pointed 13 added 0
changed lines 230
new codes:
  1 feature.ability.conduit.level-2/saints-tempest
  1 feature.censor.level-2/saints-vigilance
  1 feature.common.maneuvers/hide
  4 feature.elementalist.level-2/disciple-of-the-green
  6 feature.fury.stormwight-kits/aspect-benefits-and-animal-form
```

## Changed files per format (2,318 total)
| format | books/heroes | unified |
|---|---|---|
| clean | 1 | - |
| json | 167 | 166 |
| yaml | 167 | 166 |
| md | 162 | 161 |
| md-dse | 162 | 161 |
| md-dse-linked | 162 | 161 |
| md-linked | 226 | 224 |

v2/docs/Browse 213, v2/docs/Read 15, SCC API 2 (timestamp only), steel-etl sources 2 (book, guide). classification.json and scc-to-path.json identical.

Non-link fields: none changed. Raw data values that differ (effect, tier3, flavor, benefit, drawback, prerequisite, item_prerequisite, level_effects, content) are all identical with link markup stripped; JSON structure is the same.

## Generated site
2nd-Level Order Features table (build-new/v2/docs/Browse/class/censor.md:668):
```
<table><thead><tr><th>Order</th><th>Features</th></tr></thead><tbody><tr><td>Exorcist</td><td><a href="../../feature/censor/level-2/saints-vigilance/">Saint&#39;s Vigilance</a>, <a href="../../feature/censor/level-2/a-sense-for-truth/">A Sense for Truth</a></td></tr><tr><td>Oracle</td><td><a href="../../feature/censor/level-2/it-was-foretold/">It Was Foretold</a>, <a href="../../feature/censor/level-2/judge-of-character/">Judge of Character</a></td></tr><tr><td>Paragon</td><td><a href="../../feature/censor/level-2/lead-by-example/">Lead by Example</a>, <a href="../../feature/censor/level-2/stalwart-icon/">Stalwart Icon</a></td></tr></tbody></table>
```
Furious Change effect (build-new/v2/docs/Browse/class/fury.md:228):
```
<div class="sc-ability__section-body"><p>You gain <a href="../../rule/health/temporary-stamina/">temporary Stamina</a> equal to your <a href="../../rule/character/might/">Might</a> score and can enter your <a href="../../feature/fury/stormwight-kits/aspect-benefits-and-animal-form/">animal form</a> or hybrid form.</p></div>
```
Level/XP header (build-new/v2/docs/Read/heroes/making-a-hero.md:224):
```
| Level | [XP](../../Browse/rule/resource/experience.md) for Double Speed | [XP](../../Browse/rule/resource/experience.md) for Half Speed |
```

## Drive-by fixes
None.

## Follow-ups
None.

## Evidence (scratch; may be cleared by a reboot), under /tmp/claude-1000/s/281410877227/scratchpad/sc760-impl-r1/
- sc760_apply.py, sc760_prove_r6.py, sc760-r6-proof.txt
- sc760_diff_outputs.py, sc760-output-diff.txt, sc760-changed-files.txt
- sc760_gates.sh, sc760-gates.out, sc760-go-{build,vet,test}.log
- sc760_build.sh, sc760-build.out, sc760-gen-{old,new}.log, sc760-site-{old,new}.log
- build-old/, build-new/, sc760-book-{base,old,new}.md
