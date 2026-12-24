# SC-747 implementer brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc747-sdk-cost-flavor/decisions.md (rulings and facts).
- Work ONLY in /home/scott/code/steelCompendium/worktrees/sc747-sdk-cost-flavor/data-sdk-npm, branch sc747-sdk-cost-flavor.
  Never write in /home/scott/code/steelCompendium/workspace except your report. Use `git -C <absolute path>` for every git command.
- `git fetch origin`; tracked branch is `v3`, expected 940f281. If origin/v3 has moved, rebase onto it and report the new sha.
- Baseline at 940f281: 16/16 jest suites, 448 tests.
- You never touch the tracker (Linear/GitHub), never push, never npm publish, never deploy.

## 2. Task
Ticket ask, verbatim: "add both as optional fields to the model and DTO, omitted when empty, with a parity test in
`src/__tests__/io/dto-field-parity.test.ts`." ("both" = `cost` and `flavor`.)

- src/model/Statblock.ts and src/dto/StatblockDTO.ts: add `flavor?: string` and `cost?: string`.
- StatblockDTO.partialFromModel: copy each only when it is a non-empty string (undefined and "" are omitted).
  fromDTO already spreads the DTO, so it needs no change.
- Tests first (watch them fail), in dto-field-parity.test.ts, next to the statblock tests; update the header comment list:
  both survive DTO -> model -> DTO; both are absent as KEYS (not just undefined) when unset and when "";
  and one round trip through the repo's real JSON, YAML and XML writer/reader pairs, if those exist for Statblock.
- CHANGELOG.md, under `## Unreleased`: one bullet. Say what was lost (cost, flavor on JSON/YAML/XML round trips), that
  both now survive, and that sc-md still does not carry them.
- Out of scope, do not touch: the schema, src/io/markdown/*, `ability` on Feature, package version, README.

Corpus check (script in your own scratch subfolder, not committed): for every `type: statblock` JSON under
/home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only; 527 records), run
Statblock.modelDTOAdapter(json).toDTO() and compare `cost` and `flavor` to the source. Expected: before 67 cost and 53 flavor
lost, after 0 and 0. Also confirm that no other key of any record's output changed between base and your build.

One commit, e.g. `fix(model): Statblock keeps cost and flavor (SC-747)`. NO Co-Authored-By trailer and no
"Generated with" line, even if your harness suggests one: Scott's CLAUDE.md forbids it.

## 3. Gates
Node is not on the system PATH. Run: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc747-sdk-cost-flavor -- bash <script file>`,
where the script does the cd and records exit codes itself (devbox's wrapper eats `$?`). `npm ci` if node_modules is missing.
Then `npm run build` and `npx jest`. Expected: build clean, 16/16 suites, 448 + your new tests, 0 failed.

## 4. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc747-sdk-cost-flavor/sc747-impl-report.md, opening with a
<=10-line executive summary. If that write is blocked, return the report inline.

## 5. Return contract
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus absolute
paths of every artifact. List `Drive-by fixes:` and `Follow-ups:` separately.

## Footguns
- Scratch: create a private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc747-impl/ with uniquely named files. The parent dir is
  shared; never key a wait-loop on a scratch filename or its contents.
- Run gates as blocking foreground calls with output redirected to a file; no background jobs or monitors.
- No `cd X && ...` compounds outside script files, no `rm` with variables or globs, no pkill by pattern. Use the Write tool for files.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  Any message you do send must start with `SC-747:`.
