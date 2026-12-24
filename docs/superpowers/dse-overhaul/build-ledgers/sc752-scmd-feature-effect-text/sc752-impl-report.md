# SC-752 implementer report, round 1

## Executive summary
- Status: DONE. Three commits on 0efdae5 (origin/v3 unmoved), not pushed: `d6dede37321942ab69dfd0c15aff5712b31ef26a` (fix), `543602f7ca6606c9526b2aeffdc0ac9e9747346c` (test, r1b), `8b14cf117e12d29c03332ca2669d1e805d6ec0a0` (review fixes L1-L4, r2).
- Rulings a-f implemented, plus one drive-by (markdown link split into name and cost). Owner accepted the r1 concerns and the drive-by.
- Gates (r2, inside the worktree): build clean; jest 16/16 suites, 548/548 (507 + 41), 0 failed. Corpus log identical to r1.
- The 86 path-dependent failures of r1 (Concerns 1) are fixed in r1b.
- Corpus: md1 != md2 goes feature 227 -> 6, statblock 2 -> 0, featureblock 3 -> 2; writer output differences 0; fields right-then-wrong 0.
- 2 remaining malice records lose text on write -> read, identically on base (defective source data).

## Changes
Files: `src/io/markdown/MarkdownFeatureReader.ts`, `src/__tests__/io/markdown/MarkdownFeatureReader.test.ts`, `CHANGELOG.md`.
Statblock and featureblock readers hand the feature reader its lines unchanged (read the code; corpus CRLF and byte results agree). Not changed.

- The blank-line filter is gone. `skipBlankLines` skips blanks between components, keeping the one right before a `>` line, which reproduces the old view for title, flavor and table (including blanks inside a table, as before).
- `tierField` replaces `peekToCheckForTiers`: a tier needs a tier name in the bold label and a `:` in the line. `parseTiers` stops at a non-tier line instead of dropping it.
- Comment-only lines are dropped from effect text along with the blank that would double up. Standing between components they are now skipped; before, they became `{effect: ""}`, which wrote back as a double blank line.
- Trigger ends at the first blank line **after its text has started** (a blank between `**Trigger:**` and its text does not empty it). This is my reading of ruling d.
- `16/16` existing tests and fixtures unedited. No lookbehind; tsconfig target es2016.

Tests: 28 new. 18 of the first batch failed on base; the link test and the between-components comment test were each seen failing before their fix. The rest of the batch passes on base too (guards against losing the blank-line filter).

## Drive-by fixes
- A title or effect name ending in a markdown link was split: `**[Stamina](scc...):**` became name `[Stamina]`, cost `scc...`, and was written back as `[Stamina] (scc...)`. Corpus: 3 effect labels in `summoner/level-1/minions.json`, 1 callout title in `troubadour/level-1/drama.json`. Named in the commit message and CHANGELOG.

## Corpus (data-unified 9638b880c; 1593 feature, 527 statblock, 121 featureblock)
| | feature | statblock | featureblock |
|---|---|---|---|
| md1 != md2, base -> mine | 227 -> 6 | 2 -> 0 | 3 -> 2 |
| bytes matched on base, differ on mine | 0 | 0 | 0 |
| writer output differs between builds | 0 | 0 | 0 |
| field right before, wrong after | 0 | 0 | 0 |
| read errors / CRLF differs from LF | 0 / 0 | 0 / 0 | 0 / 0 |

Records still differing (all 8):
- Callout gains an icon, and its bare `>` blank lines are rewritten as `> `: `feature/fury/level-1/ferocity.json`, `feature/summoner/level-1/minions.json`, `feature/tactician/level-1/focus.json`, `feature/troubadour/level-1/drama.json`.
- Same two, plus the HTML comment line is dropped: `feature/summoner/level-1/essence.json`, `feature/summoner/level-1/leader-formation.json`.
- Not an allowed cause: `monster/gnoll/gnoll-malice.json`, `monster/lizardfolk/lizardfolk-malice.json` (Concerns 3).

Fields differing from source, base -> mine (only those that are effect or trigger related changed):
- feature: effects 281 -> 108, trigger 1 -> 0; unchanged: ability 67, cost 1, feature_type 876, name 1.
- statblock: unchanged: effects 40, feature_type 15, icon 14, statblock.cost 67, statblock.flavor 53, statblock.metadata 527.
- featureblock: unchanged: effects 22, trigger 10, cost 1, name 1, ability_type 1, and the non-sc-md fields (body, sections, power_roll, ...).

The 108 feature records whose effects still differ:
- 45 text + roll in one source effect read as two.
- 44 consecutive unnamed effects merged, or unnamed into the preceding one.
- 19 others: 9 with `**Label:**` paragraphs, 5 with blockquote callouts, 1 with both (minions), 3 with tier bullets in text (fairy-whispers, studied-commander, hear-ye), and 1 effect named `1 Essence` read as a cost (`ability/summoner/level-1/minion-bridge.json`).
- Word check: the only words absent after comment removal are the tier labels in those 3 tier-bullet records.

The statblock and featureblock effects differences were not re-classified; their counts equal base.

## Concerns
1. `src/__tests__/io/SteelCompendiumIdentifier.test.ts` picks the expected model from the absolute path, so it fails 86 tests in any checkout whose path contains "feature", including this worktree. Base 0efdae5 copied to a clean path: 16/16, 507. My gate numbers come from such a copy.
2. The ledger's "Known exceptions" do not mention the `>` -> `> ` rewrite inside callouts (whitespace only; it follows from the blank line now being kept).
3. The two malice records: source JSON has an ability table collapsed onto one line inside effect text. The reader takes it as the table and consumes the next line (`**Effect:** ...`) as the separator, so that text is lost. Identical on base.

## Follow-ups
- Make the Identifier test judge by the path relative to its data dir.
- Fix the collapsed ability table in the gnoll and lizardfolk malice source data; the reader could also check that the line it skips after a table header is a separator.
- En-dash tier labels (`12–16`) are not recognized as tiers, while `Effect.fromDTO` accepts that key. Such a bullet is now kept as effect text; before it was dropped.

## Artifacts
- Corpus script and log: `/tmp/claude-1000/s/281410877227/scratchpad/sc752-impl/sc752-corpus.js`, `.../sc752-impl/logs/sc752-corpus.log`
- Gate logs: `.../sc752-impl/logs/sc752-final-jest.log`, `sc752-build.log`, `sc752-inplace-jest.log`, `sc752-baseclean-jest.log`
- Base build used for comparison: `.../sc752-impl/sc752-dist-base/`
- In the worktree, gitignored: `node_modules/`, `dist/`, `package-lock.json` (copied from the workspace checkout).

## r1b
- Commit `543602f7ca6606c9526b2aeffdc0ac9e9747346c`, `test: identify fixtures by their path inside the data directory (SC-752)`. One file, `src/__tests__/io/SteelCompendiumIdentifier.test.ts` (+4 -2). No changelog entry.
- Expected format and model are now judged by the path relative to `dataDir`. Resolves Concerns 1 and the first follow-up.
- Inside the worktree: build exit 0; jest exit 0, 16/16 suites, 535 passed, 0 failed.
- Generated tests: the worktree run and a neutral-path run of `d6dede3` both give 535, with identical sorted file + test names.
- The other two follow-ups are dropped by the owner.
- Logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc752-impl/logs/sc752-r1b-{build,jest,neutral}.log`, `sc752-r1b-names.txt`, `sc752-r1b-exit.txt`.

## r2 (review findings L1-L4)
- Commit `8b14cf117e12d29c03332ca2669d1e805d6ec0a0`, `fix(sc-md): repeated tiers, en-dash tier labels and effect names keep their text (SC-752)`.
- `MarkdownFeatureReader.ts`: the reviewer's `prescribed.diff` applied as written; `cmp` with the reviewer's `fixed/` copy: identical.
- L1: a tier the effect already holds starts a new effect. L2: `12–16`, `19–20` accepted. L3: a digits-only range is a name. L4: an effect name's cost is only a `(…)` at its end.
- Tests: 13 new. 10 failed before the patch (L1 two, L2 one, L3 three, L4 four); the three missing covers (`Natural 19-20`, `- **Fire** 17+: b`, `**Trigger:**` + blank + text) passed already.
- CHANGELOG: the bold-bullet SC-752 bullet now says an en dash works in tier labels and a repeated tier starts a new effect. No new bullet.
- Gates inside the worktree: build exit 0; jest exit 0, 16/16 suites, 548 passed, 0 failed.
- Corpus: `diff` of the r1 and r2 logs is empty (no line moved).
- Resolves the r1 follow-up on en-dash tier labels.
- Logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc752-impl/logs/sc752-r2-{build,jest,red-jest}.log`, `sc752-r2-exit.txt`, `sc752-r1-corpus.log`, `sc752-corpus.log` (r2).
