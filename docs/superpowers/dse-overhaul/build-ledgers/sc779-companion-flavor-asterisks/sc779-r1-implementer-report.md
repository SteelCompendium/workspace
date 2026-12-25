# SC-779 round 1: implementer report

**Summary** (updated after round 2; the sections up to "Round 2" describe round 1)
- DONE. steel-etl `88c43e9` (`e29f64e` fix, `88c43e9` tests) on ad20ef7; superproject `11ee7c88` on 165a2c4b. Nothing pushed.
- The companion flavor line is now `<p class="sc-ability__flavor">` under the head, above the keywords (ruling R1).
- Rebuilt on the new bases: data identical; 16 of 7336 docs files differ, only by the 42 flavor lines; 14 search entries change.
- All gates pass on the final tip. Search bench 98.4% at #1 on base and tip; 3110 codes, registry identical.
- Review gaps L1 and L2 closed with four test cases; each fails when its guard is removed. No production change.
- One correction to the ledger: 16 more literal-asterisk lines, `*Draw Steel: Monsters*`, remain on 13 pages (base too; now SC-783).

## What changed
- `steel-etl/internal/site/statblock_page.go`: `sbFeature.Flavor`; `sbFlavorLine` helper (reuses `isItalicPara`); filled in `parseStatblockIslandFeature`.
- `steel-etl/internal/site/statblock_card.go`: `renderStatblockFeature` prints it through `richSb`, directly under the head.
- `steel-etl/internal/site/companion_statblock_test.go`: two new tests; `TestCompanionFeatures_Panther` updated (it asserted the old three-effects quirk).
- `steel-etl/docs/site-builder.md`: "Flavor line" paragraph in the `statblock_page.go` section.
- `CHANGELOG.md`: one bullet at the top of `## Unreleased`.

## Choices
- A flavor line is a wholly italic paragraph in a feature that HAS a keyword table, above that table, with no effect entry before it, and only the first such paragraph.
- Trait (no table): the paragraph stays body prose, printed as before (asterisks included). After an effect, or after plain prose above the table: stays a trailing paragraph, printed as before. Nothing is dropped or printed twice. The current books have no output change from these cases.
- `isItalicPara` does misread `*a* and *b*`, `*a* and **b**` and a `* bullet ... *x*` (it only checks both ends). `sbFlavorLine` also rejects a lone star left inside once bold pairs are removed, and a leading or trailing space inside the stars. `isItalicPara` itself is unchanged, so ability pages are unaffected.

## Other consumers of `sbFeature` and the companion cache
- Companion card, Beastheart class page, Books class chapter: get the flavor line (the last two embed the companion card).
- Preview rows (`renderStatblockFeatureLine`, `companionStatblockCache`, `statblockFeatureCache`, bestiary cards): no. They show name, usage and cost only.
- Malice bands and inline statblocks use the same parser and renderer; no current input has a flavor line there (no output change).
- Search: the page text is the input, so the companion entries pick the line up without stars, in its new place. No code change.
- Conditions facet: reads ability pages' markdown and `data-conditions`, not `sbFeature`. No change.
- Card copy and level scaling JS: neither reads the trailing or flavor paragraph.

## Tests
- On the base code: `TestBuildCompanionStatblockPage_FlavorLine` (plain and linked) FAILS, as does the updated `TestCompanionFeatures_Panther`. `TestParseStatblockIslandFeature_NotAFlavorLine` (6 cases, including trait and after-an-effect) passes on base by design: it pins unchanged behavior.
- On the tip all pass. The golden test passes without regeneration.

## Gates
| Gate | Result |
|---|---|
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | 8 files, list identical to base; none touched |
| `go test -count=1 ./...` | 8 packages ok (`cmd/steel-etl` has no tests) |
| `validate --scc-stable` | passed, base and tip; `classification.json` byte-identical, 3110 codes |
| `bench.cjs --gate` | PASS, #1 98.4% (492/500), all named and absent queries ok; base identical |
| `mkdocs build` | exit 0, base 103 s, tip 102 s |

## Builds (base = binary built from a `git archive` of 74bea46, run in the worktree)
- Data (`data/data-unified`): 37,348 files, no difference. API (`docs/api`): 3114 files; `v1/index.json` and `v1/scc.json` differ only in the `generated` timestamp.
- Docs: 7336 files both sides, 16 differ: `Browse/class/beastheart.md` (14 lines), `Read/beastheart/the-beastheart-class.md` (14), the 14 files in `Browse/monster/companion/beastheart/` (1 each). Total 42. After removing the old paragraph and the new one from each pair, both sides are byte-identical: **no other change**. Every new line sits between `</header></div>` and `<div class="sb__ku">`. `sc-ability__flavor` count site-wide: 2477 to 2519.
- Search index: 9895 entries both, same locations and order; 14 changed (the companion pages), each 2 characters shorter (the stars) with the line moved ahead of "Keywords". Class page and chapter entries unchanged.

## The 14 companions (rendered text equals the book source line, links stripped)
Source: `steel-etl/input/beastheart/Draw Steel Beastheart.md`.

| Companion | Ability | Line | Flavor |
|---|---|---|---|
| basilisk | Petrify | 367 | Transfixed by the basilisk's magical gaze or struck by their poisoned claws, the foe's body begins to calcify. |
| bear | Backhand | 412 | The bear casually swats the pesky foe into next week. |
| boar | Gore | 457 | With an enraged snort, the boar lunges forward to rip open foes with their tusks. |
| condor | Flurry of Wings | 502 | I can't draw a bead on them with that infernal bird flapping in my face! |
| deinonychus | Terrible Claws | 547 | The deinonychus kicks their prey, then slashes them with wicked claws. |
| drake | Drake Breath | 592 | The drake exhales a blast of flesh-melting energy. |
| elemental-spark | Static Shock | 642 | An arc of lightning crackles from the spark. |
| gummy-ball | Absorb | 687 | With a sickening squelch, the ball oozes around their hapless prey. |
| hellhound | Fire Breath | 732 | The hellhound exhales infernal flames. |
| lightbender | Sparking Tail Whip | 777 | The lightbender swings their tail, sending gouts of sparks in their foe's face. |
| panther | Pounce | 822 | The panther bunches up, then uncoils into a deadly leap. |
| spider | Web Shot | 867 | The spider fires a ball of sticky silk. |
| sporeling | Spore Puff | 912 | The sporeling breathes a cloud of disorienting fumes. |
| wolf | Clamping Jaws | 957 | With an unnerving growl, the wolf sinks powerful teeth into their quarry. |

## Asterisk scan of generated docs
Lines of raw HTML (start with `<` or carry an `sc-`/`sb-`/`fb-` class), with `template`/`script`/`style`/`code`/`pre` removed, split at block end tags, all remaining tags stripped (so links inside italics do not split a run), entities unescaped, then:

    (?<![*\\])\*(?![*\s])[^*\n]*?(?<![\s*])\*(?!\*)

- Base: 58 hits in 29 files. Tip: 16 hits in 13 files.
- All 16 are `*Draw Steel: Monsters*` inside `sc-ability__section-body` or tier `res` text: 4 class pages (tactician, talent, censor, elementalist), 4 ability pages (edict-of-perfect-order, muse-of-fire, counterstrategy, doubt), 4 feature pages (censor level-3 7-wrath-ability, tactician level-9 9th-level-doctrine-ability, elementalist level-8 11-essence-ability, talent level-8 11-clarity-ability), and `Read/heroes/classes.md` (4).

## Screenshots (ledger folder; all viewed)
- `sc779-r1-base-basilisk-petrify-desktop-light.png`: stars visible, line below distance/target.
- `sc779-r1-tip-basilisk-petrify-desktop-light.png`, `-dark.png`: italic, no stars, under the name.
- `sc779-r1-tip-basilisk-petrify-390-light.png`: same at 390px, no horizontal overflow. The sticky mini header and site header are hidden for this shot, because they covered the top of the ability.
- `sc779-r1-tip-petrify-ability-page-desktop-light.png`: the ability's own page; the companion card now matches its order and type.

## End state
All trees clean (superproject and every submodule). Generated v2 and API files restored; `data/data-unified` and `classification.json` moved to scratch (they did not exist before this run). Ignored `v2/site` and `.venv` remain in the worktree. v2: nothing changed. Commits carry no AI attribution (user's rule).

## Drive-by fixes:
None.

## Follow-ups:
1. `(see *Draw Steel: Monsters*)` shows its asterisks in card effect and tier text: 16 occurrences on 13 pages, present on base. `richInline` renders no single-asterisk italics. Listed above.
2. At 390px the "Spend 1 Ferocity" text on the companion card wraps in a very narrow column (seen in the tip screenshot; this change does not touch that CSS or markup). Not checked against other cards.

## Round 2

### Rebase
- steel-etl: clean onto ad20ef7 (SC-781). The fix commit is now `e29f64e`, unchanged in content.
- Superproject: conflicts in `CHANGELOG.md` (kept both bullets, SC-779 on top) and the `steel-etl` pointer (set to the rebased commit, then the test commit). One commit, `11ee7c88`, on 165a2c4b.
- No production change was needed. Both bases were still current at the final fetch.

### Test cases (commit `88c43e9`, tests only)
Each guard was removed alone, the flavor tests run, and `statblock_page.go` restored from HEAD. With the guards in place the package passes.

| Guard removed | Case that fails |
|---|---|
| `f.Flavor == ""` | `FlavorLineEdges` / second italic paragraph |
| `!tableSeen` | `NotAFlavorLine` / between the table and an effect |
| bold-pair `ReplaceAll` | `FlavorLineEdges` / bold inside |
| inner-space check | `NotAFlavorLine` / space inside the stars |

`TestParseStatblockIslandFeature_FlavorLineEdges` is new, because its two cases expect a flavor line. The keyword table moved to a `flavorTestTable` const so both tests use it.

### Comparison, rebuilt (base = binary from `git archive ad20ef7`; tip = 88c43e9)
- Data: 37,348 files both sides, no difference.
- API: 3114 files; `v1/index.json` and `v1/scc.json` differ only in `generated`.
- Docs: 7336 files both sides, 16 differ, 42 flavor lines (14 + 14 + 14 x 1), everything else byte-identical. All 14 companion texts match the book source.
- Asterisk scan: base 58 hits in 29 files, tip 16 in 13, all `Draw Steel: Monsters`.
- Search: 9895 entries both, same locations and order; the 14 companion entries change.
- Against the round 1 tip docs, one file differs: `Browse/treasure/leveled/implement/index.md` (SC-781). No page in the screenshots changed, so none were retaken.

### Gates on 88c43e9
`go build`, `go vet` exit 0; `gofmt -l internal cmd` lists the same 8 files as ad20ef7; `go test -count=1 ./...` 8 packages ok; `validate --scc-stable` passed, registry byte-identical to base, 3110 codes; `mkdocs build` exit 0 (tip 100 s, base 101 s); `bench.cjs --gate` PASS, #1 98.4% (492/500), 14 of 14 named and absent checks ok, result listing identical to base.

### End state
All trees clean; v2 unchanged. `data/data-unified` and `classification.json` moved to scratch.

Drive-by fixes: none. Follow-ups: none new (the two from round 1 are SC-783 and SC-784).
