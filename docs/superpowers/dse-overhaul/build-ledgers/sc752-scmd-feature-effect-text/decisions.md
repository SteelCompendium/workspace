# SC-752 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc752-scmd-feature-effect-text (branch sc752-scmd-feature-effect-text)
Repo touched: data-sdk-npm only. Tracked branch `v3`; base 0efdae5 (SC-749). Baseline: 16/16 suites, 507 tests.

## Ticket ask (verbatim, SC-752 description, no comments on the ticket)
"`MarkdownFeatureReader` changes effect text when a feature is written to sc-md and read back. Counts are from the 1593
`type: feature` records in `data-unified` 9638b880c, and all of it predates SC-749."
"**Text lost (18 records).** A bullet like `- **Label:** text` inside an effect disappears. `parseTiers` treats every `- **` line
as a power roll tier and skips the ones that are not a tier."
"**Paragraph breaks lost (about 156 records).** The reader removes blank lines before it parses, so a multi-paragraph effect comes
back as one block."
"**Text kept, wrong field** * A `**Label:**` paragraph or a blockquote inside effect text is read as a separate effect or a nested
feature. * `Spend 1–5 Ferocity` (with an en dash) is read as the effect's name, not its cost. `parseNameAndCost` only accepts a
single number. * An effect named `Trigger` comes back as the feature's own `trigger`, and unnamed text after it joins it."
"The first two are reader fixes. Some of the third group may be a limit of the format."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy, never npm publish.

## Facts measured by owner (2026-12-24, data-unified 9638b880c, every object with `effects`, 4218 incl. nested)
- Paragraph breaks in effect text are always exactly one blank line. 113 effects also hold single newlines (lists, tables).
- 4 effects hold tier-shaped bullets (`- **≤11:**`) inside their text (Fairy Whispers, Studied Commander twice, Hear Ye).
- 30 features have an effect named `Trigger`, always first in the list, never together with a feature `trigger`. In sc-md it is
  byte-identical to a feature trigger (246 features have one).
- No feature trigger spans paragraphs. 1 feature (This One's Yours, 2 records) has a trigger followed by an unnamed effect.
- 1 effect cost is a range (`Spend 1–5 Ferocity`, en dash).
- 6 features have a blockquote callout in effect text; about 10 have `**Label:**` paragraphs after a blank line.
- 42 dynamic-terrain upgrade effects start with `**Name (+1 EV)** text`, no colon; the reader takes that as name and cost.

## Owner rulings (2026-12-24)
- Bullets: a `- **…` line is a tier only when its bold label names a tier (≤11, 12-16, 17+, 19-20, as recognized today). Any other
  is effect text, wherever text can appear; after a roll, tiers or nested features it starts a new effect, like other text (SC-749).
- Paragraph breaks: blank lines inside effect text are kept as they are. Blank lines around a component are not part of its text.
  A single newline stays a single newline (today an unnamed effect gets an extra one after its first line).
- Cost ranges: `1–5 X` and `Spend 1–5 X`, en dash or hyphen, are costs.
- Trigger: its text ends at a blank line, so unnamed text after it is an effect. A second `**Trigger:**` in one feature is an effect
  named Trigger, so it no longer overwrites the first. The first one stays the feature's `trigger`: the format cannot tell.
- Format limits, NOT changed, listed in the class comment: a `**Label:**` paragraph in effect text reads as its own effect; tier
  bullets in effect text read as tiers; a blockquote in effect text reads as a nested feature; an effect named Trigger reads as the
  feature's trigger. A rule for callouts (no icon, no table) was considered: it would change how hand-written nested features
  read, for 6 records.
- The no-colon `**Name (+1 EV)** text` form stays read as name and cost.
- No writer change: output stays byte-identical.
- Main check: write -> read -> write must give back the same bytes, since every format limit above leaves the bytes alone. Known
  exceptions: callouts gain an icon, no-colon names gain a colon, HTML comment lines are dropped.
- Changelog bullets under the existing `## Unreleased`. No version bump: publishing is Scott's.
- No attribution trailers in commits: Scott's global CLAUDE.md overrides the harness default.

## Round 1 (2026-12-24)
- Implementer (Sonnet) dispatched from base 0efdae5.
- Implementer committed d6dede3 on 0efdae5. Reported: 535 tests (507 + 28), existing tests unedited; write -> read -> write byte
  differences: features 227 -> 6 (all callouts), statblocks 2 -> 0, featureblocks 3 -> 2 (gnoll-malice, lizardfolk-malice, the
  published table SC-748 fixed); writer output identical; nothing newly wrong. Owner read the full source diff: in scope, no trailer.
- Drive-by accepted: a link ending a title or effect name is no longer split into name and cost. Tested, in the changelog.
- Trigger reading accepted: a blank line right after `**Trigger:**` does not end it before any text.
- Follow-up rulings: SteelCompendiumIdentifier.test.ts reads the expected model from the ABSOLUTE path, so 86 tests fail in any
  worktree whose name contains "feature", this one included -> FOLD IN now, as its own commit (one line; the landing gates need it).
  Collapsed table in the two malice records -> DROPPED: fixed at the source by SC-748. En-dash tier labels -> DROPPED: not
  written by the writer, and no longer lost.
- Minion Bridge publishing "1 Essence" as an effect name: passed to the dispatcher for SC-753's owner.
- r1b: 543602f on top of d6dede3 (test path fix). Gates inside the worktree: build 0, 16/16 suites, 535 tests.
- Reviewer (Opus, different identity) dispatched at 543602f.

## Review r1 (2026-12-24, inline return): FIX (small), five low
Reviewer reproduced the corpus numbers with an own script; nothing newly wrong; 0 of 16,299 reads of the published markdown keep
fewer words; writer output identical. Its scratch patch for L1-L4 (prescribed.diff) passes 535/535, same corpus, fuzz losses 481 -> 0.
Owner rulings:
- L1 (a repeated tier overwrites the first) -> FIX in r2: a tier the effect already holds starts a new effect.
- L2 (en-dash tier label breaks up its roll) -> FIX in r2: accept en dash in 12-16 and 19-20. Supersedes ~~En-dash tier labels ->
  DROPPED~~ above: it does have a side effect, and `Effect.fromDTO` already accepts them.
- L3 (`1-10` with no unit read as a cost) -> FIX in r2. `1-2 Punch` as a cost: accepted, follows the range ruling.
- L4 (effect name pattern not anchored) -> FIX in r2: same pattern as the title.
- L5 (tests) -> r2: one per fix, plus crit, `- **Fire** 17+: b`, and `**Trigger:**` followed by a blank line. The rest DROPPED.
- I1, I2, I3, I4 -> DROPPED: same as base, or harmless with no text lost.
- I5 (Feral Strike's bullets run together in the published JSON) -> steel-etl bug, Backlog ticket. Out of scope here.
- I5 correction: already covered by SC-314 (Backlog). No new ticket.
- Fix round r2 sent to the implementer: apply the reviewer's patch for L1-L4 exactly, plus the tests.
- r2: 8b14cf1 on top of 543602f. Reader byte-identical to the reviewer's verified copy, so no third review round. Owner re-ran the
  gates inside the worktree: build 0, 16/16 suites, 548 tests.
- The 5 features the reviewer counted as losing words: 2 HTML comment lines, 3 tier labels that moved into tier fields. No rules text.
LAND-READY at data-sdk-npm 8b14cf1 (d6dede3 + 543602f + 8b14cf1, base v3 0efdae5, fast-forward). Superproject pointer bump left for landing.
