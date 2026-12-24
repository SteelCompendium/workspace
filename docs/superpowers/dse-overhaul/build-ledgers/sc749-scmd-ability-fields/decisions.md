# SC-749 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc749-scmd-ability-fields (branch sc749-scmd-ability-fields)
Repo touched: data-sdk-npm only. Tracked branch `v3`; base 4eb6517 (= origin/v3 on 2026-12-24).
Baseline at 4eb6517 (SC-747's reported numbers): 16/16 suites, 466 tests.

## Ticket ask (verbatim, SC-749 description, no comments on the ticket)
"1. **Cost becomes ability type (61 statblocks).** The reader treats the `(…)` in a title as a cost only if it starts with a
digit. `cost: "Villain Action 1"` comes back as `ability_type: "Villain Action 1"`. The same happens to `Encounter` and
`With All of Us`. The writer writes cost and ability type the same way, so the fix needs a rule for telling them apart.
`MarkdownFeatureReader.ts:257-261`, `MarkdownFeatureWriter.ts:22-27`."
"2. **Usage becomes a keyword (97 statblocks).** Empty table cells are dropped, so an ability with no keywords comes back with
`keywords: ["Maneuver"]` and no `usage`. Likely fix: strip the outer pipes and keep empty cells. `MarkdownFeatureReader.ts:68-74`."
"3. **Text after a roll attaches to the wrong effect (2 statblocks).** "Throw Fit" (ogre-tantrum) and "No Escape"
(fossil-cryptic). `MarkdownFeatureReader.ts:100-101, 170-177`."
"**Changed structure, text kept** * An effect with both text and a roll is split in two (28 statblocks), and consecutive unnamed
effects are merged (11). The format itself is ambiguous here, so the reader alone can't fix it. * The writer adds an icon when
none is set, and the reader keeps it (14 beastheart companions)."
"**CRLF** A statblock file with Windows line endings and a title line loses its whole table: the title pattern in
`MarkdownStatblockReader` does not match before `\r`."
"**Possible content bug, not verified** time-raider-mind-healer "Laser Lancet" and vampire-rebel "Flashing Fangs" hold their roll
line inside `effect` in the published JSON. That would be a steel-etl fix."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy, never npm publish.

## Facts measured by owner (2026-12-24, data-unified 9638b880c, every object with `effects` in en/unified/json, 4218 incl. nested)
- `ability_type` has 4 values: Signature Ability (475), Signature (130), Triggered (53), Free-strike (2). `cost` is open-ended:
  digit-led, Villain Action 1-3 (156), Encounter (88), With All of Us (4). `Villain Action N` is never an ability_type in published data.
- One record has `cost: "Signature"` (hag-malice "Kick"); 130 others use it as ability_type.
- 25 or more hero abilities have BOTH (e.g. cost "9 Wrath" + ability_type "Triggered"); the writer emits
  `Name (9 Wrath) (Triggered)`, and today the reader leaves "(9 Wrath)" in the name.
- Old fixtures under src/__tests__/data hold "Villain Action N" as ability_type (7 of each number, in dto-json and dto-yaml).
- Fixtures model "text, then roll" as two effects (9 cases); published data models it as one (113 cases, 0 separate). Same sc-md
  text for both, so the ambiguity is real.
- Laser Lancet / Flashing Fangs: the book source is right (`**2d10 + highest characteristic:**`); steel-etl's sbPowerRollRe
  only accepts "Power Roll". Real steel-etl bug, both records.

## Owner rulings (2026-12-24)
- Rule for the title: a trailing `(…)` is an ability type when it is one of Signature, Signature Ability, Heroic, Heroic Ability,
  Triggered, Free-strike (case-insensitive); anything else is a cost. Ability types are the closed set, costs are open-ended.
  Heroic is listed because feature.schema.json names it.
- When the last group is an ability type and another group precedes it, that one is the cost (writer order is cost, type).
- No writer change: output stays byte-identical.
- Fixtures: "Villain Action N" moves from ability_type to cost, matching published data.
- `cost: "Signature"` (Kick) coming back as ability_type: accepted, one odd record.
- Empty keywords cell -> `keywords` stays unset (published data omits the key, never `[]`). Same for usage/distance/target.
- Text following a roll, tiers or nested features starts a new effect.
- CRLF: all three Markdown readers normalize line endings on input.
- "Changed structure" items (split effects, merged unnamed effects, default icon): NOT changed. Fixtures and published data
  disagree on the first; no text is lost. Documented in the MarkdownFeatureReader class comment.
- Changelog bullets under the existing `## Unreleased`. No version bump: publishing is Scott's.
- No attribution trailers in commits: Scott's global CLAUDE.md ("Never include co-authoring trailers or any Claude/AI
  attribution") overrides the harness default.
- SC-750 (cost/flavor on the statblock itself) is out of scope.

## Follow-ups filed
- 2026-12-24: SC-751 (Backlog, Bug): steel-etl publishes the `2d10 + highest characteristic` roll as effect text (2 abilities).
  Out of scope here.

## Round 1 (2026-12-24)
- Implementer (Sonnet) dispatched from base 4eb6517.
- Implementer committed b779cae on 4eb6517. Reported: 16/16 suites, 500 tests (466 + 34); statblocks cost/ability_type 61 -> 0,
  keywords/usage 97 -> 0, CRLF 527 -> 0; effects 40 -> 40 (all structure class or SC-751); writer output identical; nothing newly wrong.
- Owner read the full source diff: in scope, no trailer.
- Drive-by accepted: colons kept inside a power roll line (broke scc.v1: links in `roll`). Tested, in the changelog.
- Iron Banner (war-dog-iron-priest), unnamed effect merged into the preceding NAMED one: accepted, same class as "consecutive
  unnamed effects are merged".
- Reviewer (Opus, different identity) dispatched at b779cae.
- Follow-up rulings: 1-5 (effect text: dropped label bullets, dropped paragraph breaks, wrong field) -> one Backlog ticket, filed.
  6 (gnoll-malice, lizardfolk-malice) -> already SC-748. 7 (Call Forth cost inside name) -> Backlog ticket, filed. All OUT OF SCOPE here.
- 1-5 filed as SC-752; 7 filed as SC-753 (both Backlog).

## Review r1 (2026-12-24, inline return): FIX, one medium
Reviewer reproduced the numbers with an own script: statblocks and features have 0 fields newly wrong; writer output identical (0 of 2241).
Owner rulings:
- M1 (indented tiers split off their roll, regression) -> FIX in r2, with a test.
- L1 (table without a data row consumes the next line as `distance`) -> FIX in r2, with a test.
- I1: `Free Strike` with a space joins the ability-type set, beside Free-strike (same term, two spellings). `Main Action` and
  `Triggered Action` do not: they are usages, not ability types. -> r2.
- I5 (class comment: unnamed after a NAMED effect is merged too) -> r2.
- L2 (odd comment or bare `>` between nested features) -> DROPPED: writer never emits it, wrong before and after.
- I2, I3, I4 -> DROPPED: follows the ruling; harmless; predates this change.
- Fix round r2: 297ba71 on top of b779cae. Reported 506 tests, corpus same as r1. Scoped re-review sent to the r1 reviewer.
- r2 follow-up (indented tiers after effect TEXT are absorbed into it) -> DROPPED: same at base, the writer never emits it.

## Re-review r2 (2026-12-24, inline return): FIX, one medium
- Reviewer confirmed: the 67 statblocks still differing in `cost` are all the statblock's own cost (SC-750); 0 ability costs differ.
- M2 (the M1 fix loses effect text when an indented bold bullet follows a nested feature; hand-written files only) -> FIX in r3:
  it deletes text and is a regression. The reviewer built and fuzzed the exact one-condition fix (11,110 inputs, 0 lose more text than base).
- I6 (indented table header with no title) -> DROPPED: malformed input that threw before.
- r3 check: no third full round if the r3 source is byte-identical to the reviewer's verified copy; otherwise back to the reviewer.
- r3: 0efdae5 on top of 297ba71. All three reader files byte-identical to the reviewer's verified copy (its fuzz: 11,110 inputs, 0 worse
  than base). Owner re-ran the gates: build 0, 16/16 suites, 507 tests.
LAND-READY at data-sdk-npm 0efdae5 (b779cae + 297ba71 + 0efdae5, base v3 4eb6517, fast-forward). Superproject pointer bump left for landing.
