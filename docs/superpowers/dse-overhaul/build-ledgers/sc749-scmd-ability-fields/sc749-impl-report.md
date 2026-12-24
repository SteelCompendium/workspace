# SC-749 implementer report

**Executive summary**
- DONE_WITH_CONCERNS. Commit `b779caecf6443d3e311fe1279ab05583e3f81785` on `sc749-scmd-ability-fields`; base 4eb6517 = origin/v3 (not moved). Not pushed.
- Build clean; jest 16/16 suites, 500 passed, 0 failed (baseline 466, +34 new).
- Statblocks (527): cost and ability_type 61 -> 0, keywords and usage 97 -> 0. Fields right before and wrong after: 0.
- Concern 1: not every remaining effects difference falls under the listed classes (list below).
- Concern 2: one drive-by fix (colons stripped from roll lines, broke scc.v1 links).
- Concern 3: pre-existing effect-text loss remains: `- **Label:**` bullets are dropped (18 feature records).
- r2 and r3 (review fixes): head is the r3 commit, 507 passed; see the sections at the end. The body above describes r1.

## Change
- `MarkdownFeatureReader.ts`: title rule, empty table cells, new effect for text after roll/tiers/features, CRLF, class comment.
- `MarkdownStatblockReader.ts`, `MarkdownFeatureblockReader.ts`: CRLF.
- 14 statblock fixtures (7 dto-json, 7 dto-yaml), 42 lines: `Villain Action N` moved from ability_type to cost. No other fixture changed. No `.ts` expectation held it.
- CHANGELOG `## Unreleased`: 5 bullets (a, b, c, d, drive-by).
- Writers, models, DTOs, schemas, version untouched. No lookbehind. Writer output differing between builds: 0.

## Gates
- Baseline at 4eb6517: build 0, 16/16 suites, 466 passed.
- After: build 0, 16/16 suites, 500 passed. `git status --short` clean.
- Tests first: 22 new tests failed before the change. The featureblock CRLF tests passed on base (that reader already tolerated CRLF); they are regression guards. The drive-by test failed before its fix.
- `npm ci` could not run as is: `package-lock.json` is gitignored. Copied the main checkout's lockfile into the worktree (ignored, left in place), then `npm ci`.

## Corpus (data-unified 9638b880c; records differing from source, base -> mine)
| field | statblock 527 | feature 1593 | featureblock 121 (extra) |
|---|---|---|---|
| cost | 61 -> 0 | 25 -> 1 | 34 -> 1 |
| ability_type | 61 -> 0 | 1 -> 0 | 34 -> 1 |
| keywords | 97 -> 0 | 21 -> 0 | 15 -> 2 |
| usage | 97 -> 0 | 21 -> 0 | 15 -> 2 |
| distance | 0 -> 0 | 1 -> 0 | 2 -> 2 |
| target | 0 -> 0 | 1 -> 0 | 2 -> 0 |
| name | 0 -> 0 | 25 -> 1 | 2 -> 1 |
| effects | 40 -> 40 | 547 -> 281 | 22 -> 22 |
| read errors | 0 -> 0 | 1 -> 0 | 2 -> 0 |
| CRLF read differs from LF | 527 -> 0 | 873 -> 0 | 0 -> 0 |

- Right before, wrong after: 0 in all three. Source effect lines lost by the new build but not by base: 0.
- Throw Fit and No Escape: the text now has its own effect. They still differ from source only by the split, so statblock effects stays 40.

### Remaining statblock effects differences (40 records)
- Split text + roll: 28 records. Merged consecutive unnamed effects: 10. Laser Lancet and Flashing Fangs: 2 (the steel-etl bug).
- **Not strictly listed:** `war-dog-iron-priest` [Iron Banner]: an unnamed effect after a named `Effect` is merged into it (same format ambiguity).

### Remaining non-effects differences
- feature `summoner/level-1/call-forth`: source name is `Call Forth (1+ Essence)` with no cost (data quirk); reads as name + cost. Wrong on base too.
- featureblock `hag-malice` [Kick]: `cost: "Signature"` reads as ability_type (accepted ruling).
- featureblock `gnoll-malice`, `lizardfolk-malice` [Net Trap]: published JSON holds an ability table and tiers inside effect text (steel-etl data bug). Base threw on both; they now read, unlike the source.

### Remaining feature effects differences (281 records): all present on base, not all listed classes
- Split: 45. Unnamed merged into preceding named effect: 42.
- "Merged" bucket: 157. 156 records differ only in blank lines inside effects: the reader drops paragraph breaks (not a listed class).
- Other: 37 records:
  - `- **` bullet in effect text (19 records; bullets dropped or parsed as tiers): feral-strike, companion-rules, censor-order, judgment-order-benefit, domain-piety-and-effects, elemental-specialization, fury boren/corven/raden/vuken kit-bonuses, primordial-aspect, null-tradition, fairy-whispers, flash-powder, studied-commander, tactical-doctrine, talent-tradition, troubadour-class-act, hear-ye-hear-ye.
  - `**Label:**` paragraph read as a separate named effect (10): wild-nature, censor and conduit blessing-of-fortunate-weather, summoner-circle, melee-superiority, bait-and-ambush, pincer-movement, see-your-enemies-driven-before-you, runic-carving, summoner minions.
  - Blockquote callout in effect text read as a nested feature (5): fury ferocity, essence, leader-formation, focus, drama.
  - heart-of-the-beast: cost `Spend 1–5 Ferocity` (en dash) reads as an effect name.
  - this-ones-yours: unnamed effect after `**Trigger:**` is absorbed into `trigger` (base threw on this record).
  - minion-bridge: unnamed effect merged into a named effect, plus other format differences.

### Remaining featureblock effects differences (22 records)
- Split: 8. Merged unnamed: 3. Unnamed into named: 1.
- Source stores `Trigger` as an effect, the reader maps `**Trigger:**` to `feature.trigger`: angulotl-hopper, gnoll-gnasher (2 features), human-warrior, kobold-shieldbearer, minotaur-gorer, troll-mercenary, undead-servitor, artillery, defender, kingfissure-worm [Aftershock].
- gnoll-malice, lizardfolk-malice: the data bug above.

## Drive-by fixes:
- `MarkdownFeatureReader` removed every `:` from a power roll line, so `scc.v1:mcdm...` links in `roll` came back broken (266 feature records' effects now match the source). One line, one test, one CHANGELOG bullet, named in the commit message.

## Follow-ups:
1. `- **Label:**` bullets in effect text are dropped by the feature reader (`parseTiers` consumes non-tier bullets). Data loss; 18 feature records.
2. The reader drops blank lines inside effect text (about 156 feature records).
3. `**Label:**` paragraphs, blockquote callouts and tier-style bullets in effect text are read structurally (format ambiguity).
4. `parseNameAndCost` does not read `Spend 1–5 Ferocity` (en dash) as a cost.
5. A `Trigger` effect (published shape) reads back as `feature.trigger`; unnamed text after `**Trigger:**` joins it.
6. steel-etl: `gnoll-malice` and `lizardfolk-malice` publish an ability table inside effect text; gnoll-malice has a broken feature name.
7. `summoner/level-1/call-forth` publishes its cost inside `name`.

## Artifacts
- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc749-scmd-ability-fields/sc749-impl-report.md`
- Scratch `/tmp/claude-1000/s/281410877227/scratchpad/sc749-impl/`: `sc749-corpus.js`, `sc749-corpus.log`, `sc749-loss.js`, `sc749-loss.log`, `sc749-jest.log`, `sc749-build.log`, `sc749-base-jest.log`, `sc749-dist-base/`

## r2 (review fixes)
Commit `297ba71071b63817315679086f198cf39d5a25c5` on top of b779cae; origin/v3 still 4eb6517. Not pushed.

- M1: indented tiers (1 or 2 spaces, tab) stay on their roll.
- L1: a table without a data row no longer takes the next line as `distance`; a separator as the last line no longer throws.
- `free strike` joined the ability types; class comment and changelog bullet updated to match.
- Class comment: an unnamed effect right after effect text, named or not, reads as part of it.

Gates: 6 new tests failed first; then build 0, 16/16 suites, 506 passed, 0 failed. `git status --short` clean.

Corpus (same data, 9638b880c): statblock and feature sections identical to r1. Right before and wrong after: 0; writer differences: 0; loss log identical to r1.
Only change: featureblock `distance` 2 -> 2 is now 2 -> 0 (`gnoll-malice`, `lizardfolk-malice`, the SC-748 data bug: their tier 1 line, which r1 read as `distance` in place of a missing data row, is now read as tier1).

Drive-by fixes: none.

Follow-ups:
- Indented tiers after effect text (not after a roll) are still absorbed into that text: `lineStartsNewEffectComponent` does not trim. Same as base; the writer never emits indented tiers.

Artifacts: `sc749-corpus.log`, `sc749-loss.log` (r2), `sc749-corpus-r1.log`, `sc749-loss-r1.log` in the scratch folder.

## r3 (review fix M2)
Commit `0efdae5b2e457c929742049f87b2a68851e5d559` on top of 297ba71; origin/v3 still 4eb6517. Not pushed.

- M2: an indented bold bullet after a nested feature no longer replaces the effect text before the feature. One condition changed in `src/io`, as given; one test. No changelog change.

Gates: the new test failed first; then build 0, 16/16 suites, 507 passed, 0 failed. `git status --short` clean.

Corpus and loss logs: identical to r2 (9638b880c). Copies: `sc749-corpus-r2.log`, `sc749-loss-r2.log`.
