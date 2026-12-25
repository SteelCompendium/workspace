# SC-805 implementer brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc805-sdk-featureblock-lost-fields/decisions.md (rulings and facts).
- Work ONLY in /home/scott/code/steelCompendium/worktrees/sc805-sdk-featureblock-lost-fields/data-sdk-npm, branch sc805-sdk-featureblock-lost-fields.
  Never write in /home/scott/code/steelCompendium/workspace except your report. Use `git -C <absolute path>` for every git command.
- `git fetch origin`; tracked branch is `v3`, expected 59343cb. If origin/v3 has moved, rebase onto it and report the new sha.
- Baseline at 59343cb: 16/16 jest suites, 555 tests.
- You never touch the tracker (Linear/GitHub), never push, never npm publish, never deploy.

## 2. Task
Ticket ask, verbatim: "add the three as optional fields on the model and DTO, as SC-747 did for statblock `cost` and `flavor`, and make written
featureblocks pass the schema." The three: `kind`, `role`, `terrain_type`. The two open decisions are ruled in the ledger; follow it exactly.

- src/model/Featureblock.ts: `kind?`, `role?`, `terrain_type?` (strings); a constant for `dynamic-terrain` next to FEATUREBLOCK_TYPE; a declared `type`
  field per ruling 1. `modelType()` unchanged. Every way of building a Featureblock (constructor, fromDTO, adapter) must leave a valid `type`.
- src/dto/FeatureblockDTO.ts: same three fields; `partialFromModel` copies each when `!== undefined` and writes the model's `type`. The constructor keeps
  `dynamic-terrain` and normalizes anything else to `featureblock`. Watch out: the `type = …` field initializer runs AFTER super(), so it overwrites
  whatever super() assigned. fromModel(...) must keep the type too.
- Same file: the block's features are written without `type` and `feature_type` (ruling 2). Only here: Feature.toDTO() is unchanged, and so are features
  nested in an effect (`effects[].features`). A short comment says why.
- src/io/SteelCompendiumIdentifier.ts: identifying structured data with `type: dynamic-terrain` gives Featureblock, JSON and YAML.
- Tests first (watch them fail), typed literals, no `as any` for the new fields:
  - dto-field-parity.test.ts (update its header list): the three fields survive DTO -> model -> DTO and the JSON and YAML writer/reader pairs; none appears as a KEY
    when unset; `dynamic-terrain` survives; a missing or unknown type is written as `featureblock`; a block feature is written without the two keys,
    is still a trait/ability after a re-read, and a standalone Feature and a Statblock's features still have both keys.
  - YamlFeatureblockReader.corpus.spec.ts: for each corpus fixture, the block written as YAML and as JSON deep-equals the source and passes
    featureblock.schema.json (use the package's validator).
  - an identifier test for `dynamic-terrain`, JSON and YAML.
  Fix existing tests only where they assert the old output; list each one you changed.
- CHANGELOG.md, top of `## Unreleased`, in the style of its neighbours: the three fields and the type are kept (what was lost before); a featureblock's
  features no longer carry `type`/`feature_type` in the output, and why that is safe (the reader derives it); published featureblocks now
  pass the schema after a round trip; the identifier knows `dynamic-terrain`. Say that sc-md carries none of the three nor the dynamic-terrain type.
  If the README states anything this makes false, fix it.
- Out of scope, do not touch: the schemas (both copies), src/io/markdown/*, Feature.ts / FeatureDTO.ts, package version.

Corpus check (script in your own scratch subfolder, not committed), over every JSON record under
/home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only) whose `type` is `featureblock`, `dynamic-terrain`, `feature` or `statblock`,
base build against your build. Build the base in your scratch subfolder from `git archive 59343cb`, not by switching branch. Report:
- how many of the 156 featureblocks deep-equal their source after JSON and after YAML round trips (expected: all, except one that gains an empty `effects`
  on a feature with none; name any other difference);
- how many pass the schema when written: expected 0 at base, 156 now;
- feature and statblock output: expected 0 changed records.

One commit, e.g. `fix(model): Featureblock keeps kind, role, terrain_type and its type (SC-805)`. NO Co-Authored-By trailer and no "Generated with"
line, even if your harness suggests one: Scott's CLAUDE.md forbids it.

## 3. Gates
Node is not on the system PATH. Run: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc805-sdk-featureblock-lost-fields -- bash <script file>`,
where the script does the cd and records exit codes itself (devbox's wrapper eats `$?`). There is no lockfile: `npm install --no-audit --no-fund`, not `npm ci`.
Then `npm run build` and `npx jest`. Expected: build clean, 16/16 suites, 555 + your new tests, 0 failed.

## 4. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc805-sdk-featureblock-lost-fields/sc805-impl-report.md, opening with a <=10-line
executive summary. If that write is blocked by your harness, return the report inline.

## 5. Return contract
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus absolute
paths of every artifact. List `Drive-by fixes:` and `Follow-ups:` separately.

## Footguns
- Scratch: create a private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc805-impl/ with uniquely named files. The parent dir is
  shared; never key a wait-loop on a scratch filename or its contents.
- Run gates as blocking foreground calls with output redirected to a file; no background jobs or monitors.
- No `cd X && ...` compounds outside script files, no `rm` with variables or globs, no pkill by pattern. Use the Write tool for files.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  Any message you do send must start with `SC-805:`.
