# SC-412 round 1 review

## Executive summary
- Verdict: **LAND**. 0 blocker, 0 major, 1 minor (wording), 1 note. steel-etl `8a4df30`, superproject `30328d75`.
- Own gen in own clones: 372 data files differ, only `movement: —` lines, 31 Summoner statblocks x 6 formats x 2 trees.
- Ajv 2019-09: 1054 checked, 1054 passed, 0 failed (same at base). 0 json files with a null.
- Site: 31 of 7310 files differ, one frontmatter line each; all 31 cards still show Movement as "—".
- Mutations: all 5 labels are caught by a test, and so are 3 over-matching mutants.
- Consumers: none needs the key or compares it with an em-dash.
- Minor: CHANGELOG and scc-log say "the book" prints "EV -" right after naming the Summoner book. It has none; all 29 are in Monsters (28) and Heroes (1).
- $W is unchanged (status before and after identical).

## Findings

### Minor 1: "the book prints EV -" points at the wrong book
- `CHANGELOG.md:11` and `docs/scc-log.md:869` (superproject `30328d75`).
- Both entries name only the Summoner book, then say `ev: "-"` stays because "the book prints "EV -"". Measured: the `ev: "-"` statblocks are 28 in Monsters (21 retainers, 6 of Xorannox's eyes, Noncombatant) and 1 in Heroes (Source of Earth). Summoner has 0.
- Failure scenario: a data consumer looks for `"ev": "-"` in the Summoner files, finds none, and doubts the entry or special-cases the wrong book.
- Fix, CHANGELOG last sentence: `"ev": "-"` is unchanged on the 29 Monsters and Heroes statblocks that have it, since those books print "EV -".
- Fix, scc-log: `ev: "-"` (29 statblocks: 28 Monsters, 1 Heroes) stays on purpose: those books print "EV -", ...
- Docs only; does not need another review round.

### Note 1: Stamina and Size are called optional, but the schema requires them
- `steel-etl/internal/content/statblock_parse.go:213-214` ("every other optional stat cell") and `steel-etl/docs/statblocks.md:372` ("any optional stat cell").
- `statblock.schema.json` lists `stamina` and `size` as required; a statblock without either is rejected (tested). If a future source prints an em-dash there, the record now fails the schema, where the string "—" used to pass. An ASCII "-" already behaved that way.
- No source file has a dash in a Stamina or Size cell, so nothing is affected today, and R1 rules the behaviour in. Optional fix: drop the word "optional" in both places.

## Evidence

1. **Gen, base `cb2f05c` vs head `8a4df30`**, each clone with its own `data`, `v2` (`86f1b889`) and `steelCompendium.github.io` (`e7101b1a`).
   - 37174 files each, 0 added, 0 removed, 372 changed: json, yaml, md, md-linked, md-dse, md-dse-linked, 31 each in `books/summoner` and in `unified`. The same 31 items in all 12 groups. `clean` unchanged.
   - Distinct changed lines: `-movement: —` x434, `-  "movement": "—",` x62.
   - SCC API: only the `generated` timestamp, in `index.json` and `scc.json`. `steel-etl/output` identical.
   - Registry 3097 and 3097, no difference in the code sets.
   - Unified statblocks with a real movement value: 223, unchanged.
   - Lone dashes left in top-level statblock fields: only `ev` (29 per tree).
2. **Schema**: 6191 json files, 1054 statblocks (beastheart 14, heroes 1, monsters 437, summoner 75, unified 527), 1054 passed at base and head. No distinct errors. Controls: null `immunities` and null `features[].keywords` are rejected; a missing `movement` is valid.
3. **Site**: 7310 files each; 31 changed (18 minion, 3 retainer, 10 rival). On all 31 the page body is byte-identical and holds `<b>Movement</b>—`.
4. **Tests**: build, vet, test exit 0; 1197 PASS, 0 FAIL, 0 SKIP. Mutants, one label at a time:
   - Stamina, Size, With Captain, Free Strike Damage Type: `TestParseStatblockFields_DashStringCells` fails.
   - Movement: that test and `TestStatblockParser_CompanionGrids_AllSpecies` fail, so removing the companion clean-up is covered too.
   - "Any value containing a dash is dropped" (loop, With Captain, Free Strike Damage Type): fails on "Half-size".
5. **Consumers with a missing `movement`**
   - v2 js: never reads the field. `settings-panel.js:338,422,432` only mentions it in help text. The card is built by steel-etl, `internal/site/statblock_page.go:316`, `orDash` gives "—".
   - data-sdk-npm: executed npm `steel-compendium-sdk` 3.1.1 on all 31. `StatblockDTO.ts:51` skips the key, `MarkdownStatblockWriter.ts:84` writes "-", the reader drops it again. No error.
   - draw-steel-elements (read, not run): one use, `src/elements/statblock/view.ts:242`, `sb.movement ?? '-'`; the sticky header reuses it. This is F1, already ruled.
   - statblock-adapter-gl-pages (read, not run): no use in its own source; its bundled SDK 0.0.42 writes `movement||"-"`.
   - 546 of the 1054 statblock files already had no `movement` at base (608 now), so every consumer already meets this case.
6. **Docs facts checked and correct**: 31 statblocks, all Summoner; 3,097 codes; 29 `ev: "-"`; the site shows "EV -" on all 29; `ev` is required; steel-etl#21 dated 2026-12-12; the bestiary search handles "-" (`bestiary_search.go:26`, `steel-bestiary-browser.js:168`). Commit messages carry no AI attribution.

## Artifacts
In `/tmp/claude-1000/s/281410877227/scratchpad/sc412-r1-review/`: `exits.log`, `go-test.log`, `cmp.log`, `changed-data.txt`, `changed-site.txt`, `validate.log`, `mutate.log`, `facts.log`, `status-before.txt`, `status-after.txt`, `scripts/`, and the build trees `base/` and `head/`.
