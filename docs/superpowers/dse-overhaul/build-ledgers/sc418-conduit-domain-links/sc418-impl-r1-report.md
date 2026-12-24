# SC-418 implementer round 1 report

## Executive summary
- Status: DONE. R1-R7 applied. Not pushed, no submodule pointer bumped, v2 and org site clean.
- steel-etl `5dc830b` (content), `4ddfa19` (test + linking guide); superproject `2b595a9a` (4 docs). Base fe61e56, main had not moved.
- Gates: build 0, vet 0, gofmt clean, `go test ./...` 8/8 packages ok. gen WARN 0, site WARN 0.
- Registry 3,097 -> 3,109, heroes 1,963 -> 1,975. 12 codes added, 0 removed or renamed.
- Output: 180 files added (12 in each of 15 trees), 286 changed, 0 removed.
- R5 test: 30 findings on the old source (36 when old links are checked against the new codes), 0 on the new. R6: PASS.
- Differs from the brief: 7 "free [triggered action]" links (6 lines, 7016 has two), so only 2 other links, not 3.

Scratch below is `S` = /tmp/claude-1000/s/281410877227/scratchpad/sc418-impl-r1

## Content (R1-R4, R7)
- R1: twelve `###### X` -> `<!-- @type: feature | @subclass: d -->` + `##### X`.
- R2: all 32 links re-pointed. R3: 9 unlinked rows linked, the "Improved Hands of the Maker" row, the two "Invocation of the Heart" mentions.
- R4: 7 "free [triggered action]" links -> `rule.combat/triggered-action`; 2 "morning light" links removed.
- R7: 4 Talent links -> Talent codes (psi-boost is level-6).
- Table column padding left as it was (R6), so some source rows are no longer column-aligned.
- Ledger breakdown correction: line 6442 holds two links and the 7th-level table had 9 Censor rows, not 10. Total is still 32.

### The other links to feature.conduit.level-1/triggered-action (unchanged)
- 6216, advancement table "Triggered Action": means the class feature. Correct.
- 6306, Protection domain piety "you or any ally ... uses a triggered action to reduce incoming damage or to impose a bane": means any triggered action (an ally cannot use the Conduit class feature), so the general rule. Listed under Follow-ups.

## R5 test
`steel-etl/internal/content/class_feature_link_lint_test.go` (external package `content_test`, so it can use `pipeline.CollectSCCCodes`). One synthetic case for the matching rules, one corpus gate that also fails if a class section is never scanned.
- New source: PASS (`S/r5-new.log`).
- Old source (fe61e56): FAIL, 30 findings = 26 Conduit + 4 Talent (`S/r5-old.log`). The six 4th-level Censor rows are not among them because the Conduit had no codes for those names then.
- Old source checked against the new code set (one-off, not committed): 36 = 32 Conduit + 4 Talent.

## R6
`S/r6.py`, result `S/r6-result.txt`: with scc links reduced to their text and `<!-- @` lines dropped, 27,416 lines each side; exactly 12 differ, all `###### X` -> `##### X`. 12 annotation lines added, 0 removed.

## Output diff (BEFORE `S/before/`, AFTER `S/after/`; lists `S/ADDED.txt`, `S/CHANGED.txt`, `S/REMOVED.txt`)

Added, 12 each: data books/heroes/{md, md-linked, md-dse, md-dse-linked, json, yaml}; data unified/{same six}; api resolve; v2 Browse; v2 scc.

Changed (286):

| Tree | heroes book | unified |
|---|---:|---:|
| md | 19 | 21 (includes 2 `_index` files) |
| md-linked | 27 | 27 |
| md-dse | 19 | 19 |
| md-dse-linked | 19 | 19 |
| json | 20 | 20 |
| yaml | 20 | 20 |
| clean | 1 | - |

Also: v2 Browse 29, v2 Read 1, api 3, classification.json 1, scc-to-path.json 1.

Kinds of change, one example each:
1. Link re-pointed: class/conduit 1st-level row "Creation": `feature/ability/censor/level-1/hands-of-the-maker.md` -> `feature/ability/conduit/level-1/hands-of-the-maker.md`.
2. Link added: table "Seance" -> `feature/conduit/level-4/seance`; Censor "Gods' Library" -> `feature/censor/level-7/gods-library`.
3. Link removed: censor/level-1/inner-light, "a ray of morning light".
4. Link merged: "[Saint]'s Epiphany" (rule.world/saint) -> "[Saint's Epiphany]" (the feature).
5. 4th-level Domain Feature entry (all data formats): the twelve folded `######` blocks are gone, leaving intro + table, as on the Censor 4th and Conduit 7th pages. Its json/yaml also loses the folded `ability` object for Blessing of Secrets. `feature.ability.conduit.level-4/blessing-of-secrets` is byte-identical.
6. Book-order renders (chapter/classes, class/conduit, md-linked and v2): `###### Blessing of Life` -> `##### Blessing of Life {data-scc=... data-subclass="life"}`; on v2 each gets a subclass eyebrow and the ability card nests under Blessing of Secrets.
7. v2 4th-level Domain Feature page: same structure as Censor's (nested cards); `data-sub` / listing `options` 14 -> 13, equal to Censor's 13.
8. v2 listings: conduit level-4 index gains 12 cards; folder counts 5 -> 17 and 75 -> 87; feature search island 1,593 -> 1,605 entries (only other change is that `options` value).
9. Indexes and API: `_index` totals 876 -> 888 and 3097 -> 3109; api `total_codes`, `generated` stamp, 12 new entries in scc.json and types.json; classification.json and scc-to-path.json gain the 12.

Unexpected: `_index/feature.md` also swaps the order of some same-named entries (e.g. "7-Essence Ability" summoner/elementalist). `internal/output/aggregate.go:85` sorts by name only with the unstable `sort.Slice`. Pre-existing.

## New feature vs Censor counterpart (blessing-of-life)

```
---                                                                      conduit | censor
class: conduit                                                           censor
level: "4"                                                               same
name: Blessing of Life                                                   same
scc: mcdm.heroes.v1/feature.conduit.level-4/blessing-of-life             ...censor.level-4...
subclass: life                                                           same
type: feature                                                            same
---
Your divine presence causes those you deem worthy to recover quickly from a fight. Whenever an ally within [distance](scc.v1:mcdm.heroes.v1/rule.combat/distance) of your [Healing Grace](scc.v1:mcdm.heroes.v1/feature.ability.conduit.level-1/healing-grace) ability regains [Stamina](scc.v1:mcdm.heroes.v1/rule.health/stamina), they regain additional [Stamina](scc.v1:mcdm.heroes.v1/rule.health/stamina) equal to your [Intuition](scc.v1:mcdm.heroes.v1/rule.character/intuition) score.
```
Censor body: same sentence with My Life for Yours and Presence.

```json
{
  "effects": [{"effect": "<the body above>"}],
  "feature_type": "feature",
  "metadata": {
    "action_type": "feature", "class": "conduit", "feature_type": "feature",
    "item_id": "blessing-of-life", "item_name": "Blessing of Life", "level": 4,
    "scc": ["mcdm.heroes.v1/feature.conduit.level-4/blessing-of-life"],
    "subclass": "life", "type": "feature/conduit/level-4"
  },
  "name": "Blessing of Life",
  "type": "feature"
}
```
Field by field against Censor, all 12 (and the domain feature entry): identical key sets; values differ only in `effects`, `metadata.class`, `metadata.scc`, `metadata.type`, and for blessing-of-secrets `ability.metadata.content`. Full files: `S/after/data-unified/en/unified/{md,json}/feature/{conduit,censor}/level-4/`.

## Link targets
Conduit chapter: 1,016 scc links, 197 distinct, 0 missing from the registry, 0 Censor codes. Talent chapter: 878 links, 145 distinct, 0 missing, 0 Null codes.

## Site look
No screenshot: v2 justfile offers only `mkdocs serve`/`build` (full site), no one-page path. The v2 markdown of the Conduit 4th-level Domain Feature page before and after is appended at the end of this report.

## Cleanup note
The brief's org-site restore command leaves 12 new untracked resolve JSONs; removed with `git clean -fdq docs/api/v1/resolve/mcdm.heroes.v1/feature.conduit.level-4`. `W/data/data-unified` (gitignored) holds the AFTER output.

## Drive-by fixes
None.

## Follow-ups
1. Heroes source line 6306: "triggered action" in the Protection domain piety text links the Conduit class feature; it means the general rule `rule.combat/triggered-action`.
2. `internal/output/aggregate.go:85`: `_index` order of same-named entries changes between runs (unstable sort on name only). Fix would be a tiebreak on the SCC code.
3. v2 listing entries for the Conduit and Censor 4th-level Domain Feature show the flavor "You have the following ability." (taken from a nested feature). Present before this change.

## Appendix: v2 4th-level Domain Feature page, BEFORE

````markdown
---
printing: "1.01b"
printing_book: "Draw Steel: Heroes"
class: conduit
level: "4"
name: 4th-Level Domain Feature
scc: mcdm.heroes.v1/feature.conduit.level-4/4th-level-domain-feature
type: feature
---

# 4th-Level Domain Feature

---

<section class="sc-trait sc-trait--crest sc-trait--lead" data-action="trait" data-sub="14">
<header class="sc-head"><div class="sc-head__stack"><span class="sc-crest sc-trait__crest"><span class="sc-trait__glyph">*</span></span>
<div class="sc-head__col sc-head__col--left"><div class="sc-head__slot sc-head__left-eyebrow sc-head__slot--line">Feature</div><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">4th-Level Domain Feature</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>Choose one of your domains. You gain a domain feature for that domain, as shown on the 4th-Level <a href="../../../../class/conduit/">Conduit</a> Domain Features table.</p>
<div class="sc-trait__nest">
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">4th-Level Conduit Domain Features Table</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<table><thead><tr><th>Domain</th><th>Feature</th></tr></thead><tbody><tr><td>Creation</td><td>Improved <a href="../../../ability/conduit/level-1/hands-of-the-maker/">Hands of the Maker</a></td></tr><tr><td>Death</td><td>Seance</td></tr><tr><td>Fate</td><td><a href="../../../censor/level-4/oracular-warning/">Oracular Warning</a></td></tr><tr><td>Knowledge</td><td><a href="../../../../rule/world/saint/">Saint</a>&#39;s Epiphany</td></tr><tr><td>Life</td><td><a href="../../../censor/level-4/blessing-of-life/">Blessing of Life</a></td></tr><tr><td>Love</td><td>Invocation of the Heart</td></tr><tr><td>Nature</td><td><a href="../../../censor/level-4/wode-road/">Wode Road</a></td></tr><tr><td>Protection</td><td><a href="../../../censor/level-4/impervious-touch/">Impervious Touch</a></td></tr><tr><td>Storm</td><td>Windwalk</td></tr><tr><td>Sun</td><td><a href="../../../censor/level-4/light-of-revelation/">Light of Revelation</a></td></tr><tr><td>Trickery</td><td><a href="../../../ability/conduit/level-4/blessing-of-secrets/">Blessing of Secrets</a></td></tr><tr><td>War</td><td><a href="../../../censor/level-4/improved-sanctified-weapon/">Improved Sanctified Weapon</a></td></tr></tbody></table>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Blessing of Life</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>Your divine presence causes those you deem worthy to recover quickly from a fight. Whenever an ally within <a href="../../../../rule/combat/distance/">distance</a> of your <a href="../../../ability/conduit/level-1/healing-grace/">Healing Grace</a> ability regains <a href="../../../../rule/health/stamina/">Stamina</a>, they regain additional <a href="../../../../rule/health/stamina/">Stamina</a> equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Blessing of Secrets</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p class="sc-trait__leadin"><span class="sc-trait__dia"></span>You have the following ability.</p>
</div>
</section>
<article class="sc-ability sc-fil" data-action="maneuver">
<header class="sc-head"><div class="sc-head__stack"><span class="sc-crest sc-ability__crest"><span class="sc-ability__glyph">f</span></span><div class="sc-head__col sc-head__col--left"><div class="sc-head__slot sc-head__left-eyebrow sc-head__slot--line">Ability</div><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Blessing of Secrets</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Trickery</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div><div class="sc-head__slot sc-head__right-deck sc-head__slot--chip">Maneuver</div></div></header>
<p class="sc-ability__flavor">You project an illusory <a href="../../../../rule/combat/aura/">aura</a> that makes you and allies harder to notice.</p>
<div class="sc-ability__kw"><span class="sc-ability__chip">Area</span><span class="sc-ability__chip">Magic</span></div>
<div class="sc-ability__rail">
<div class="sc-ability__cell"><div class="l">Distance</div><div class="v">3 <a href="../../../../rule/combat/aura/">aura</a></div></div>
<div class="sc-ability__cell"><div class="l">Targets</div><div class="v">Self and each ally in the area</div></div>
</div>
<div class="sc-ability__section">
<div class="sc-ability__section-head"><span class="sc-ability__dia"></span><span class="tag">Effect</span></div>
<div class="sc-ability__section-body"><p>Each creature in the area has a double <a href="../../../../rule/dice/edge/">edge</a> on <a href="../../../../rule/test/test/">tests</a> made to <a href="../../../../skill/intrigue/hide/">hide</a> or <a href="../../../../skill/intrigue/sneak/">sneak</a>. The <a href="../../../../rule/combat/aura/">aura</a> lasts until you end it (no action required) or until a target harms or deals damage to a creature or object.</p></div>
</div>
</article>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Impervious Touch</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>As a maneuver, you can touch an object with a <a href="../../../../rule/character/size/">size</a> equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score or smaller and place a protective spell on it. The object has immunity all to untyped damage. You can maintain this spell on a number of objects equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score, and you can end the spell on any object at any time (no action required).</p>
<p>Additionally, you can place this spell on a building or vehicle (or a similar structure with the Director&#39;s approval) that is of a <a href="../../../../rule/character/size/">size</a> larger than your <a href="../../../../rule/character/intuition/">Intuition</a> score. You can place the spell on only one such target at a time, and you can maintain the spell on a larger target and a number of objects equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score simultaneously.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Improved Hands of the Maker</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>When you use your <a href="../../../ability/censor/level-1/hands-of-the-maker/">Hands of the Maker</a> ability, you can create a mundane object that is <a href="../../../../rule/character/size/">size</a> 2 or smaller.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Improved Sanctified Weapon</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>The weapon improved by your <a href="../../../censor/level-1/sanctified-weapon/">Sanctified Weapon</a> feature grants a +3 <a href="../../../../rule/dice/bonuses-and-penalties/">bonus</a> to <a href="../../../../rule/damage/rolled-damage/">rolled damage</a> instead of +1.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Invocation of the Heart</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>As a main action, you forge a bond of love and friendship with a willing creature you touch. While this bond is active, you can telepathically speak with the creature over any <a href="../../../../rule/combat/distance/">distance</a>, including across different worlds. Additionally, while this bond is active, you can attempt to assist the creature with any <a href="../../../../rule/test/test/">test</a> they make regardless of their proximity to you. You can maintain only one bond at a time, and you can end a bond at any time (no action required).</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Light of Revelation</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>As a maneuver, you make your body shine brightly, illuminating your space and each square within 5 squares. This light shines through any darkness. Hidden creatures in the area are automatically revealed, and creatures in the light, including you, can&#39;t hide. While this feature is active, you gain an <a href="../../../../rule/dice/edge/">edge</a> on <a href="../../../../rule/test/test/">tests</a> made to notice hidden objects and entrances and to detect <a href="../../../../rule/general/supernatural/">supernatural</a> illusions.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Oracular Warning</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>Each time you finish a <a href="../../../../rule/resource/respite/">respite</a>, you can share the vague dreams of the future granted to you by the gods with allies who finished the <a href="../../../../rule/resource/respite/">respite</a> with you. These premonitions help you and your allies stay alive, granting each of you <a href="../../../../rule/health/temporary-stamina/">temporary Stamina</a> equal to 10 + your level that lasts until you finish a <a href="../../../../rule/resource/respite/">respite</a>.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Seance</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>You can commune with a network of spirits. As a <a href="../../../../rule/resource/respite/">respite</a> activity, you speak the name of a creature who died and isn&#39;t undead. If the creature&#39;s spirit is free and willing to speak with you, they appear and you can have a conversation with them. During this time, the creature responds to you as they would have in life. If the creature isn&#39;t free or willing to appear, you can speak another name or choose another <a href="../../../../rule/resource/respite/">respite</a> activity.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Saint&#39;s Epiphany</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>At the start of a <a href="../../../../rule/resource/respite/">respite</a>, you can inspire yourself or another creature taking the same <a href="../../../../rule/resource/respite/">respite</a> with divine knowledge. If the target makes a <a href="../../../../rule/downtime/project-roll/">project roll</a> during this <a href="../../../../rule/resource/respite/">respite</a>, they can add 1d10 plus your <a href="../../../../rule/character/intuition/">Intuition</a> score to the roll.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Windwalk</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>While you have 5 or more <a href="../../../../rule/resource/victories/">Victories</a>, you can <a href="../../../../movement/fly/">fly</a>. If you can already <a href="../../../../movement/fly/">fly</a>, you have a +2 <a href="../../../../rule/dice/bonuses-and-penalties/">bonus</a> to <a href="../../../../rule/character/speed/">speed</a> while <a href="../../../../movement/fly/">flying</a> instead.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Wode Road</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<p>As a main action, you touch a living tree and make it part of a divine transportation network. You can maintain a number of trees in your network equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score. Whenever you touch any tree in your network, you can use a main action to <a href="../../../../movement/teleport/">teleport</a> yourself and any willing creatures within 10 squares of you to a tree in your network on the same world. If a tree in your network dies, it is no longer part of the network. You can remove a tree from your network no matter your <a href="../../../../rule/combat/distance/">distance</a> from it, including across different worlds (no action required).</p>
</div>
</section>
</div>
</div>
</section>


<template class="sc-src" data-fmt="md" data-src="Choose one of your domains. You gain a domain feature for that domain, as shown on the 4th-Level &#91;Conduit](../../../class/conduit.md) Domain Features table.&#10;&#10;### 4th-Level Conduit Domain Features Table&#10;&#10;| Domain     | Feature                     |&#10;|------------|-----------------------------|&#10;| Creation   | Improved &#91;Hands of the Maker](../../ability/conduit/level-1/hands-of-the-maker.md) |&#10;| Death      | Seance                      |&#10;| Fate       | &#91;Oracular Warning](../../censor/level-4/oracular-warning.md)            |&#10;| Knowledge  | &#91;Saint](../../../rule/world/saint.md)&#39;s Epiphany            |&#10;| Life       | &#91;Blessing of Life](../../censor/level-4/blessing-of-life.md)            |&#10;| Love       | Invocation of the Heart     |&#10;| Nature     | &#91;Wode Road](../../censor/level-4/wode-road.md)                   |&#10;| Protection | &#91;Impervious Touch](../../censor/level-4/impervious-touch.md)            |&#10;| Storm      | Windwalk                    |&#10;| Sun        | &#91;Light of Revelation](../../censor/level-4/light-of-revelation.md)         |&#10;| Trickery   | &#91;Blessing of Secrets](../../ability/conduit/level-4/blessing-of-secrets.md)         |&#10;| War        | &#91;Improved Sanctified Weapon](../../censor/level-4/improved-sanctified-weapon.md)  |&#10;&#10;### Blessing of Life&#10;&#10;Your divine presence causes those you deem worthy to recover quickly from a fight. Whenever an ally within &#91;distance](../../../rule/combat/distance.md) of your &#91;Healing Grace](../../ability/conduit/level-1/healing-grace.md) ability regains &#91;Stamina](../../../rule/health/stamina.md), they regain additional &#91;Stamina](../../../rule/health/stamina.md) equal to your &#91;Intuition](../../../rule/character/intuition.md) score.&#10;&#10;### Blessing of Secrets&#10;&#10;You have the following ability.&#10;&#10;### Blessing of Secrets {data-scc=&#34;mcdm.heroes.v1/feature.ability.conduit.level-4/blessing-of-secrets&#34; data-subclass=&#34;trickery&#34;}&#10;&#10;&#10;*You project an illusory &#91;aura](../../../rule/combat/aura.md) that makes you and allies harder to notice.*&#10;&#10;| **Area, Magic** |                         **&#91;Maneuver](../../../rule/combat/turn.md)**  |&#10;|-----------------|--------------------------------------:|&#10;| **📏 3 &#91;aura](../../../rule/combat/aura.md)**   | **🎯 Self and each ally in the area** |&#10;&#10;**Effect:** Each creature in the area has a double &#91;edge](../../../rule/dice/edge.md) on &#91;tests](../../../rule/test/test.md) made to &#91;hide](../../../skill/intrigue/hide.md) or &#91;sneak](../../../skill/intrigue/sneak.md). The &#91;aura](../../../rule/combat/aura.md) lasts until you end it (no action required) or until a target harms or deals damage to a creature or object.&#10;&#10;### Impervious Touch&#10;&#10;As a maneuver, you can touch an object with a &#91;size](../../../rule/character/size.md) equal to your &#91;Intuition](../../../rule/character/intuition.md) score or smaller and place a protective spell on it. The object has immunity all to untyped damage. You can maintain this spell on a number of objects equal to your &#91;Intuition](../../../rule/character/intuition.md) score, and you can end the spell on any object at any time (no action required).&#10;&#10;Additionally, you can place this spell on a building or vehicle (or a similar structure with the Director&#39;s approval) that is of a &#91;size](../../../rule/character/size.md) larger than your &#91;Intuition](../../../rule/character/intuition.md) score. You can place the spell on only one such target at a time, and you can maintain the spell on a larger target and a number of objects equal to your &#91;Intuition](../../../rule/character/intuition.md) score simultaneously.&#10;&#10;### Improved Hands of the Maker&#10;&#10;When you use your &#91;Hands of the Maker](../../ability/censor/level-1/hands-of-the-maker.md) ability, you can create a mundane object that is &#91;size](../../../rule/character/size.md) 2 or smaller.&#10;&#10;### Improved Sanctified Weapon&#10;&#10;The weapon improved by your &#91;Sanctified Weapon](../../censor/level-1/sanctified-weapon.md) feature grants a +3 &#91;bonus](../../../rule/dice/bonuses-and-penalties.md) to &#91;rolled damage](../../../rule/damage/rolled-damage.md) instead of +1.&#10;&#10;### Invocation of the Heart&#10;&#10;As a main action, you forge a bond of love and friendship with a willing creature you touch. While this bond is active, you can telepathically speak with the creature over any &#91;distance](../../../rule/combat/distance.md), including across different worlds. Additionally, while this bond is active, you can attempt to assist the creature with any &#91;test](../../../rule/test/test.md) they make regardless of their proximity to you. You can maintain only one bond at a time, and you can end a bond at any time (no action required).&#10;&#10;### Light of Revelation&#10;&#10;As a maneuver, you make your body shine brightly, illuminating your space and each square within 5 squares. This light shines through any darkness. Hidden creatures in the area are automatically revealed, and creatures in the light, including you, can&#39;t hide. While this feature is active, you gain an &#91;edge](../../../rule/dice/edge.md) on &#91;tests](../../../rule/test/test.md) made to notice hidden objects and entrances and to detect &#91;supernatural](../../../rule/general/supernatural.md) illusions.&#10;&#10;### Oracular Warning&#10;&#10;Each time you finish a &#91;respite](../../../rule/resource/respite.md), you can share the vague dreams of the future granted to you by the gods with allies who finished the &#91;respite](../../../rule/resource/respite.md) with you. These premonitions help you and your allies stay alive, granting each of you &#91;temporary Stamina](../../../rule/health/temporary-stamina.md) equal to 10 + your level that lasts until you finish a &#91;respite](../../../rule/resource/respite.md).&#10;&#10;### Seance&#10;&#10;You can commune with a network of spirits. As a &#91;respite](../../../rule/resource/respite.md) activity, you speak the name of a creature who died and isn&#39;t undead. If the creature&#39;s spirit is free and willing to speak with you, they appear and you can have a conversation with them. During this time, the creature responds to you as they would have in life. If the creature isn&#39;t free or willing to appear, you can speak another name or choose another &#91;respite](../../../rule/resource/respite.md) activity.&#10;&#10;### Saint&#39;s Epiphany&#10;&#10;At the start of a &#91;respite](../../../rule/resource/respite.md), you can inspire yourself or another creature taking the same &#91;respite](../../../rule/resource/respite.md) with divine knowledge. If the target makes a &#91;project roll](../../../rule/downtime/project-roll.md) during this &#91;respite](../../../rule/resource/respite.md), they can add 1d10 plus your &#91;Intuition](../../../rule/character/intuition.md) score to the roll.&#10;&#10;### Windwalk&#10;&#10;While you have 5 or more &#91;Victories](../../../rule/resource/victories.md), you can &#91;fly](../../../movement/fly.md). If you can already &#91;fly](../../../movement/fly.md), you have a +2 &#91;bonus](../../../rule/dice/bonuses-and-penalties.md) to &#91;speed](../../../rule/character/speed.md) while &#91;flying](../../../movement/fly.md) instead.&#10;&#10;### Wode Road&#10;&#10;As a main action, you touch a living tree and make it part of a divine transportation network. You can maintain a number of trees in your network equal to your &#91;Intuition](../../../rule/character/intuition.md) score. Whenever you touch any tree in your network, you can use a main action to &#91;teleport](../../../movement/teleport.md) yourself and any willing creatures within 10 squares of you to a tree in your network on the same world. If a tree in your network dies, it is no longer part of the network. You can remove a tree from your network no matter your &#91;distance](../../../rule/combat/distance.md) from it, including across different worlds (no action required)."></template>

````

## Appendix: v2 4th-level Domain Feature page, AFTER

````markdown
---
printing: "1.01b"
printing_book: "Draw Steel: Heroes"
class: conduit
level: "4"
name: 4th-Level Domain Feature
scc: mcdm.heroes.v1/feature.conduit.level-4/4th-level-domain-feature
type: feature
---

# 4th-Level Domain Feature

---

<section class="sc-trait sc-trait--crest sc-trait--lead" data-action="trait" data-sub="13">
<header class="sc-head"><div class="sc-head__stack"><span class="sc-crest sc-trait__crest"><span class="sc-trait__glyph">*</span></span>
<div class="sc-head__col sc-head__col--left"><div class="sc-head__slot sc-head__left-eyebrow sc-head__slot--line">Feature</div><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">4th-Level Domain Feature</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>Choose one of your domains. You gain a domain feature for that domain, as shown on the 4th-Level <a href="../../../../class/conduit/">Conduit</a> Domain Features table.</p>
<div class="sc-trait__nest">
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">4th-Level Conduit Domain Features Table</h3></div></div><div class="sc-head__rail sc-head__col--right"></div></header>
<div class="sc-trait__body">
<table><thead><tr><th>Domain</th><th>Feature</th></tr></thead><tbody><tr><td>Creation</td><td><a href="../improved-hands-of-the-maker/">Improved Hands of the Maker</a></td></tr><tr><td>Death</td><td><a href="../seance/">Seance</a></td></tr><tr><td>Fate</td><td><a href="../oracular-warning/">Oracular Warning</a></td></tr><tr><td>Knowledge</td><td><a href="../saints-epiphany/">Saint&#39;s Epiphany</a></td></tr><tr><td>Life</td><td><a href="../blessing-of-life/">Blessing of Life</a></td></tr><tr><td>Love</td><td><a href="../invocation-of-the-heart/">Invocation of the Heart</a></td></tr><tr><td>Nature</td><td><a href="../wode-road/">Wode Road</a></td></tr><tr><td>Protection</td><td><a href="../impervious-touch/">Impervious Touch</a></td></tr><tr><td>Storm</td><td><a href="../windwalk/">Windwalk</a></td></tr><tr><td>Sun</td><td><a href="../light-of-revelation/">Light of Revelation</a></td></tr><tr><td>Trickery</td><td><a href="../../../ability/conduit/level-4/blessing-of-secrets/">Blessing of Secrets</a></td></tr><tr><td>War</td><td><a href="../improved-sanctified-weapon/">Improved Sanctified Weapon</a></td></tr></tbody></table>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Blessing of Life</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Life</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>Your divine presence causes those you deem worthy to recover quickly from a fight. Whenever an ally within <a href="../../../../rule/combat/distance/">distance</a> of your <a href="../../../ability/conduit/level-1/healing-grace/">Healing Grace</a> ability regains <a href="../../../../rule/health/stamina/">Stamina</a>, they regain additional <a href="../../../../rule/health/stamina/">Stamina</a> equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Blessing of Secrets</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Trickery</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p class="sc-trait__leadin"><span class="sc-trait__dia"></span>You have the following ability.</p>
<div class="sc-trait__nest">
<article class="sc-ability sc-fil" data-action="maneuver">
<header class="sc-head"><div class="sc-head__stack"><span class="sc-crest sc-ability__crest"><span class="sc-ability__glyph">f</span></span><div class="sc-head__col sc-head__col--left"><div class="sc-head__slot sc-head__left-eyebrow sc-head__slot--line">Ability</div><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Blessing of Secrets</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Trickery</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div><div class="sc-head__slot sc-head__right-deck sc-head__slot--chip">Maneuver</div></div></header>
<p class="sc-ability__flavor">You project an illusory <a href="../../../../rule/combat/aura/">aura</a> that makes you and allies harder to notice.</p>
<div class="sc-ability__kw"><span class="sc-ability__chip">Area</span><span class="sc-ability__chip">Magic</span></div>
<div class="sc-ability__rail">
<div class="sc-ability__cell"><div class="l">Distance</div><div class="v">3 <a href="../../../../rule/combat/aura/">aura</a></div></div>
<div class="sc-ability__cell"><div class="l">Targets</div><div class="v">Self and each ally in the area</div></div>
</div>
<div class="sc-ability__section">
<div class="sc-ability__section-head"><span class="sc-ability__dia"></span><span class="tag">Effect</span></div>
<div class="sc-ability__section-body"><p>Each creature in the area has a double <a href="../../../../rule/dice/edge/">edge</a> on <a href="../../../../rule/test/test/">tests</a> made to <a href="../../../../skill/intrigue/hide/">hide</a> or <a href="../../../../skill/intrigue/sneak/">sneak</a>. The <a href="../../../../rule/combat/aura/">aura</a> lasts until you end it (no action required) or until a target harms or deals damage to a creature or object.</p></div>
</div>
</article>
</div>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Impervious Touch</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Protection</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>As a maneuver, you can touch an object with a <a href="../../../../rule/character/size/">size</a> equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score or smaller and place a protective spell on it. The object has immunity all to untyped damage. You can maintain this spell on a number of objects equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score, and you can end the spell on any object at any time (no action required).</p>
<p>Additionally, you can place this spell on a building or vehicle (or a similar structure with the Director&#39;s approval) that is of a <a href="../../../../rule/character/size/">size</a> larger than your <a href="../../../../rule/character/intuition/">Intuition</a> score. You can place the spell on only one such target at a time, and you can maintain the spell on a larger target and a number of objects equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score simultaneously.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Improved Hands of the Maker</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Creation</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>When you use your <a href="../../../ability/conduit/level-1/hands-of-the-maker/">Hands of the Maker</a> ability, you can create a mundane object that is <a href="../../../../rule/character/size/">size</a> 2 or smaller.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Improved Sanctified Weapon</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · War</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>The weapon improved by your <a href="../../level-1/sanctified-weapon/">Sanctified Weapon</a> feature grants a +3 <a href="../../../../rule/dice/bonuses-and-penalties/">bonus</a> to <a href="../../../../rule/damage/rolled-damage/">rolled damage</a> instead of +1.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Invocation of the Heart</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Love</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>As a main action, you forge a bond of love and friendship with a willing creature you touch. While this bond is active, you can telepathically speak with the creature over any <a href="../../../../rule/combat/distance/">distance</a>, including across different worlds. Additionally, while this bond is active, you can attempt to assist the creature with any <a href="../../../../rule/test/test/">test</a> they make regardless of their proximity to you. You can maintain only one bond at a time, and you can end a bond at any time (no action required).</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Light of Revelation</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Sun</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>As a maneuver, you make your body shine brightly, illuminating your space and each square within 5 squares. This light shines through any darkness. Hidden creatures in the area are automatically revealed, and creatures in the light, including you, can&#39;t hide. While this feature is active, you gain an <a href="../../../../rule/dice/edge/">edge</a> on <a href="../../../../rule/test/test/">tests</a> made to notice hidden objects and entrances and to detect <a href="../../../../rule/general/supernatural/">supernatural</a> illusions.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Oracular Warning</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Fate</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>Each time you finish a <a href="../../../../rule/resource/respite/">respite</a>, you can share the vague dreams of the future granted to you by the gods with allies who finished the <a href="../../../../rule/resource/respite/">respite</a> with you. These premonitions help you and your allies stay alive, granting each of you <a href="../../../../rule/health/temporary-stamina/">temporary Stamina</a> equal to 10 + your level that lasts until you finish a <a href="../../../../rule/resource/respite/">respite</a>.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Seance</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Death</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>You can commune with a network of spirits. As a <a href="../../../../rule/resource/respite/">respite</a> activity, you speak the name of a creature who died and isn&#39;t undead. If the creature&#39;s spirit is free and willing to speak with you, they appear and you can have a conversation with them. During this time, the creature responds to you as they would have in life. If the creature isn&#39;t free or willing to appear, you can speak another name or choose another <a href="../../../../rule/resource/respite/">respite</a> activity.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Saint&#39;s Epiphany</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Knowledge</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>At the start of a <a href="../../../../rule/resource/respite/">respite</a>, you can inspire yourself or another creature taking the same <a href="../../../../rule/resource/respite/">respite</a> with divine knowledge. If the target makes a <a href="../../../../rule/downtime/project-roll/">project roll</a> during this <a href="../../../../rule/resource/respite/">respite</a>, they can add 1d10 plus your <a href="../../../../rule/character/intuition/">Intuition</a> score to the roll.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Windwalk</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Storm</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>While you have 5 or more <a href="../../../../rule/resource/victories/">Victories</a>, you can <a href="../../../../movement/fly/">fly</a>. If you can already <a href="../../../../movement/fly/">fly</a>, you have a +2 <a href="../../../../rule/dice/bonuses-and-penalties/">bonus</a> to <a href="../../../../rule/character/speed/">speed</a> while <a href="../../../../movement/fly/">flying</a> instead.</p>
</div>
</section>
<section class="sc-trait" data-action="trait">
<header class="sc-head"><div class="sc-head__stack"><div class="sc-head__col sc-head__col--left"><h3 class="sc-head__slot sc-head__left-primary sc-head__slot--line">Wode Road</h3><div class="sc-head__slot sc-head__left-deck sc-head__slot--line">Conduit · Nature</div></div></div><div class="sc-head__rail sc-head__col--right"><div class="sc-head__slot sc-head__right-eyebrow sc-head__slot--chip">Level 4</div></div></header>
<div class="sc-trait__body">
<p>As a main action, you touch a living tree and make it part of a divine transportation network. You can maintain a number of trees in your network equal to your <a href="../../../../rule/character/intuition/">Intuition</a> score. Whenever you touch any tree in your network, you can use a main action to <a href="../../../../movement/teleport/">teleport</a> yourself and any willing creatures within 10 squares of you to a tree in your network on the same world. If a tree in your network dies, it is no longer part of the network. You can remove a tree from your network no matter your <a href="../../../../rule/combat/distance/">distance</a> from it, including across different worlds (no action required).</p>
</div>
</section>
</div>
</div>
</section>


<template class="sc-src" data-fmt="md" data-src="Choose one of your domains. You gain a domain feature for that domain, as shown on the 4th-Level &#91;Conduit](../../../class/conduit.md) Domain Features table.&#10;&#10;### 4th-Level Conduit Domain Features Table&#10;&#10;| Domain     | Feature                     |&#10;|------------|-----------------------------|&#10;| Creation   | &#91;Improved Hands of the Maker](improved-hands-of-the-maker.md) |&#10;| Death      | &#91;Seance](seance.md)                      |&#10;| Fate       | &#91;Oracular Warning](oracular-warning.md)            |&#10;| Knowledge  | &#91;Saint&#39;s Epiphany](saints-epiphany.md)            |&#10;| Life       | &#91;Blessing of Life](blessing-of-life.md)            |&#10;| Love       | &#91;Invocation of the Heart](invocation-of-the-heart.md)     |&#10;| Nature     | &#91;Wode Road](wode-road.md)                   |&#10;| Protection | &#91;Impervious Touch](impervious-touch.md)            |&#10;| Storm      | &#91;Windwalk](windwalk.md)                    |&#10;| Sun        | &#91;Light of Revelation](light-of-revelation.md)         |&#10;| Trickery   | &#91;Blessing of Secrets](../../ability/conduit/level-4/blessing-of-secrets.md)         |&#10;| War        | &#91;Improved Sanctified Weapon](improved-sanctified-weapon.md)  |&#10;&#10;## Blessing of Life {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/blessing-of-life&#34; data-subclass=&#34;life&#34;}&#10;&#10;Your divine presence causes those you deem worthy to recover quickly from a fight. Whenever an ally within &#91;distance](../../../rule/combat/distance.md) of your &#91;Healing Grace](../../ability/conduit/level-1/healing-grace.md) ability regains &#91;Stamina](../../../rule/health/stamina.md), they regain additional &#91;Stamina](../../../rule/health/stamina.md) equal to your &#91;Intuition](../../../rule/character/intuition.md) score.&#10;&#10;## Blessing of Secrets {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/blessing-of-secrets&#34; data-subclass=&#34;trickery&#34;}&#10;&#10;You have the following ability.&#10;&#10;### Blessing of Secrets {data-scc=&#34;mcdm.heroes.v1/feature.ability.conduit.level-4/blessing-of-secrets&#34; data-subclass=&#34;trickery&#34;}&#10;&#10;&#10;*You project an illusory &#91;aura](../../../rule/combat/aura.md) that makes you and allies harder to notice.*&#10;&#10;| **Area, Magic** |                         **&#91;Maneuver](../../../rule/combat/turn.md)**  |&#10;|-----------------|--------------------------------------:|&#10;| **📏 3 &#91;aura](../../../rule/combat/aura.md)**   | **🎯 Self and each ally in the area** |&#10;&#10;**Effect:** Each creature in the area has a double &#91;edge](../../../rule/dice/edge.md) on &#91;tests](../../../rule/test/test.md) made to &#91;hide](../../../skill/intrigue/hide.md) or &#91;sneak](../../../skill/intrigue/sneak.md). The &#91;aura](../../../rule/combat/aura.md) lasts until you end it (no action required) or until a target harms or deals damage to a creature or object.&#10;&#10;## Impervious Touch {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/impervious-touch&#34; data-subclass=&#34;protection&#34;}&#10;&#10;As a maneuver, you can touch an object with a &#91;size](../../../rule/character/size.md) equal to your &#91;Intuition](../../../rule/character/intuition.md) score or smaller and place a protective spell on it. The object has immunity all to untyped damage. You can maintain this spell on a number of objects equal to your &#91;Intuition](../../../rule/character/intuition.md) score, and you can end the spell on any object at any time (no action required).&#10;&#10;Additionally, you can place this spell on a building or vehicle (or a similar structure with the Director&#39;s approval) that is of a &#91;size](../../../rule/character/size.md) larger than your &#91;Intuition](../../../rule/character/intuition.md) score. You can place the spell on only one such target at a time, and you can maintain the spell on a larger target and a number of objects equal to your &#91;Intuition](../../../rule/character/intuition.md) score simultaneously.&#10;&#10;## Improved Hands of the Maker {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/improved-hands-of-the-maker&#34; data-subclass=&#34;creation&#34;}&#10;&#10;When you use your &#91;Hands of the Maker](../../ability/conduit/level-1/hands-of-the-maker.md) ability, you can create a mundane object that is &#91;size](../../../rule/character/size.md) 2 or smaller.&#10;&#10;## Improved Sanctified Weapon {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/improved-sanctified-weapon&#34; data-subclass=&#34;war&#34;}&#10;&#10;The weapon improved by your &#91;Sanctified Weapon](../level-1/sanctified-weapon.md) feature grants a +3 &#91;bonus](../../../rule/dice/bonuses-and-penalties.md) to &#91;rolled damage](../../../rule/damage/rolled-damage.md) instead of +1.&#10;&#10;## Invocation of the Heart {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/invocation-of-the-heart&#34; data-subclass=&#34;love&#34;}&#10;&#10;As a main action, you forge a bond of love and friendship with a willing creature you touch. While this bond is active, you can telepathically speak with the creature over any &#91;distance](../../../rule/combat/distance.md), including across different worlds. Additionally, while this bond is active, you can attempt to assist the creature with any &#91;test](../../../rule/test/test.md) they make regardless of their proximity to you. You can maintain only one bond at a time, and you can end a bond at any time (no action required).&#10;&#10;## Light of Revelation {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/light-of-revelation&#34; data-subclass=&#34;sun&#34;}&#10;&#10;As a maneuver, you make your body shine brightly, illuminating your space and each square within 5 squares. This light shines through any darkness. Hidden creatures in the area are automatically revealed, and creatures in the light, including you, can&#39;t hide. While this feature is active, you gain an &#91;edge](../../../rule/dice/edge.md) on &#91;tests](../../../rule/test/test.md) made to notice hidden objects and entrances and to detect &#91;supernatural](../../../rule/general/supernatural.md) illusions.&#10;&#10;## Oracular Warning {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/oracular-warning&#34; data-subclass=&#34;fate&#34;}&#10;&#10;Each time you finish a &#91;respite](../../../rule/resource/respite.md), you can share the vague dreams of the future granted to you by the gods with allies who finished the &#91;respite](../../../rule/resource/respite.md) with you. These premonitions help you and your allies stay alive, granting each of you &#91;temporary Stamina](../../../rule/health/temporary-stamina.md) equal to 10 + your level that lasts until you finish a &#91;respite](../../../rule/resource/respite.md).&#10;&#10;## Seance {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/seance&#34; data-subclass=&#34;death&#34;}&#10;&#10;You can commune with a network of spirits. As a &#91;respite](../../../rule/resource/respite.md) activity, you speak the name of a creature who died and isn&#39;t undead. If the creature&#39;s spirit is free and willing to speak with you, they appear and you can have a conversation with them. During this time, the creature responds to you as they would have in life. If the creature isn&#39;t free or willing to appear, you can speak another name or choose another &#91;respite](../../../rule/resource/respite.md) activity.&#10;&#10;## Saint&#39;s Epiphany {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/saints-epiphany&#34; data-subclass=&#34;knowledge&#34;}&#10;&#10;At the start of a &#91;respite](../../../rule/resource/respite.md), you can inspire yourself or another creature taking the same &#91;respite](../../../rule/resource/respite.md) with divine knowledge. If the target makes a &#91;project roll](../../../rule/downtime/project-roll.md) during this &#91;respite](../../../rule/resource/respite.md), they can add 1d10 plus your &#91;Intuition](../../../rule/character/intuition.md) score to the roll.&#10;&#10;## Windwalk {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/windwalk&#34; data-subclass=&#34;storm&#34;}&#10;&#10;While you have 5 or more &#91;Victories](../../../rule/resource/victories.md), you can &#91;fly](../../../movement/fly.md). If you can already &#91;fly](../../../movement/fly.md), you have a +2 &#91;bonus](../../../rule/dice/bonuses-and-penalties.md) to &#91;speed](../../../rule/character/speed.md) while &#91;flying](../../../movement/fly.md) instead.&#10;&#10;## Wode Road {data-scc=&#34;mcdm.heroes.v1/feature.conduit.level-4/wode-road&#34; data-subclass=&#34;nature&#34;}&#10;&#10;As a main action, you touch a living tree and make it part of a divine transportation network. You can maintain a number of trees in your network equal to your &#91;Intuition](../../../rule/character/intuition.md) score. Whenever you touch any tree in your network, you can use a main action to &#91;teleport](../../../movement/teleport.md) yourself and any willing creatures within 10 squares of you to a tree in your network on the same world. If a tree in your network dies, it is no longer part of the network. You can remove a tree from your network no matter your &#91;distance](../../../rule/combat/distance.md) from it, including across different worlds (no action required)."></template>

````

## Addendum (round 1): line 6306 folded
- Heroes source line 6306 "triggered action" now links `rule.combat/triggered-action`. This closes Follow-up 1. The only link left to `feature.conduit.level-1/triggered-action` is line 6216, the advancement table.
- steel-etl `d46833e`, superproject `8e26fbc5` (scc-log and CHANGELOG sentences).
- `go test ./...` 8/8 packages ok, `gen --all` 0 WARN, registry 3,109 (heroes 1,975), R6 PASS. No site build. Org-site API output restored; all trees clean apart from the unbumped steel-etl pointer. Not pushed.
- The output diff counts above were measured before this commit.

## Addendum: rebase
- steel-etl rebased from fe61e56 onto 6ffde40 (= origin/main, SC-751). No conflicts. range-diff: all three "=": 5dc830b -> 66b41e1, 4ddfa19 -> 709daea, d46833e -> 0a3984f.
- Superproject rebased from 7bb67d31 onto effaf52a (= origin/main): 2b595a9a -> 2fbc802f, 8e26fbc5 -> c3584818. CHANGELOG.md conflicted in both commits; both bullets kept (SC-418 above SC-751). range-diff shows "!" for both, from the CHANGELOG hunk. Against origin/main the branch changes only AGENTS.md, CHANGELOG.md, docs/scc-log.md, docs/scc-reference.md; no pointer change. Only steel-etl differs from its pin (the branch).
- Gates: build 0, vet 0, gofmt clean, `go test ./...` 8/8 ok, gen --all 0 WARN, site 0 WARN (branch and plain 6ffde40).
- Output diff, plain 6ffde40 vs branch (both built today): 180 added (same list as round 1), 0 removed, 302 changed. Registry 3,097 -> 3,109, heroes 1,963 -> 1,975, 12 codes added, 0 removed.
- The 302 are round 1's 286 plus 16 Domain Piety and Effects / Piety pages that differ only by the line 6306 link. The same 30 files have non-link changes as in round 1. No SC-751 file in the diff.
- Trees clean apart from the unbumped steel-etl pointer. Not pushed. The plain-6ffde40 clone was removed.
- Evidence in the scratch folder: rebase-base/, rebase-branch/, rebase-{ADDED,CHANGED,REMOVED}.txt, rebase-test.log, rebase-{branch,base}-{gen,site}.log.
