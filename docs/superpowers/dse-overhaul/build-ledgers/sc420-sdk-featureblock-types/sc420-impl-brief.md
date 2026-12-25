# SC-420 implementer brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc420-sdk-featureblock-types/decisions.md (rulings and facts).
- Work ONLY in /home/scott/code/steelCompendium/worktrees/sc420-sdk-featureblock-types/data-sdk-npm, branch sc420-sdk-featureblock-types.
  Never write in /home/scott/code/steelCompendium/workspace except your report. Use `git -C <absolute path>` for every git command.
- `git fetch origin`; tracked branch is `v3`, expected 8b14cf1. If origin/v3 has moved, rebase onto it and report the new sha.
- Baseline at 8b14cf1: 16/16 jest suites, 548 tests.
- You never touch the tracker (Linear/GitHub), never push, never npm publish, never deploy.

## 2. Task
Ticket ask, verbatim: "add a proper typed model for these fields (a `RichFeature` model, or optional fields on `Feature`)". The fields:
`power_roll`, `sections`, `enhancements`, `intro`, `body`, `trailing`, `level`. The ledger rules: optional fields on `Feature`.

- src/model/Feature.ts: export interfaces `FeaturePowerRoll`, `FeatureSection`, `FeatureEnhancement` (shapes in the ledger; they must match
  `$defs.richFeature` in src/schema/featureblock.schema.json) and add the seven optional fields. `level` is a number. A short comment: only
  featureblock features carry these; `effects` is the authoritative ordered body and the others are flat copies of it, except `level`
  (see the schema's own description of `effects`).
- src/dto/FeatureDTO.ts: the same seven fields; partialFromModel copies each when `!== undefined`.
  Feature.fromDTO already spreads the DTO, so it needs no change.
- Make sure the interfaces are importable from the package root (check src/index.ts and src/model/index.ts).
- Tests first (watch them fail). In src/__tests__/io/dto-field-parity.test.ts, next to the others, and update its header list:
  all seven survive DTO -> model -> DTO on a Feature; none appears as a KEY when unset; and a Featureblock holding such a feature
  keeps them through the real JSON and YAML writer/reader pairs. Use typed literals with no `as any` for these fields, so that ts-jest
  proves the types. In YamlFeatureblockReader.corpus.spec.ts add one test over the corpus fixtures: read, write with
  YamlWriter, parse, and every one of the seven fields on every feature equals the source.
- CHANGELOG.md, under `## Unreleased`: one bullet in the style of its neighbours. Say what is now typed, what used to be lost on
  write (all seven, on JSON and YAML), that featureblock output therefore grows by these keys, and that sc-md does not carry them
  as fields.
- Out of scope, do not touch: the schemas, src/io/markdown/*, Featureblock.ts / FeatureblockDTO.ts, `ability` on Feature, package version.

Corpus check (script in your own scratch subfolder, not committed), over every JSON record under
/home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only) whose `type` is `featureblock`, `dynamic-terrain`, `feature` or `statblock`:
run the matching modelDTOAdapter(json).toDTO() on a base build and on your build. Expected at base: all seven lost. Expected after:
body 292, sections 169, power_roll 167, level 151, intro 61, trailing 9, enhancements 0 feature entries kept, each deep-equal to the source,
and no other key of any record's output changed. Build the base in your scratch subfolder from `git archive 8b14cf1`, not by switching branch.

One commit, e.g. `feat(model): Feature types and keeps the featureblock fields (SC-420)`. NO Co-Authored-By trailer and no
"Generated with" line, even if your harness suggests one: Scott's CLAUDE.md forbids it.

## 3. Gates
Node is not on the system PATH. Run: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc420-sdk-featureblock-types -- bash <script file>`,
where the script does the cd and records exit codes itself (devbox's wrapper eats `$?`). `npm ci` if node_modules is missing.
Then `npm run build` and `npx jest`. Expected: build clean, 16/16 suites, 548 + your new tests, 0 failed.

## 4. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc420-sdk-featureblock-types/sc420-impl-report.md, opening with a <=10-line
executive summary. If that write is blocked by your harness, return the report inline.

## 5. Return contract
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus absolute
paths of every artifact. List `Drive-by fixes:` and `Follow-ups:` separately.

## Footguns
- Scratch: create a private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc420-impl/ with uniquely named files. The parent dir is
  shared; never key a wait-loop on a scratch filename or its contents.
- Run gates as blocking foreground calls with output redirected to a file; no background jobs or monitors.
- No `cd X && ...` compounds outside script files, no `rm` with variables or globs, no pkill by pattern. Use the Write tool for files.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  Any message you do send must start with `SC-420:`.
