# SC-420 reviewer brief (independent; you did not write this code)

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc420-sdk-featureblock-types/decisions.md (rulings, facts).
- Code: /home/scott/code/steelCompendium/worktrees/sc420-sdk-featureblock-types/data-sdk-npm, branch sc420-sdk-featureblock-types, base 8b14cf1 (v3).
  Review `git -C <that path> diff 8b14cf1..HEAD`. Leave the worktree as you found it (no commits, `git status` clean at the end).
- Baseline at base: 16 suites, 548 tests; confirm on your own build of 8b14cf1.
- Never touch the tracker, never push, publish or deploy. Do not edit source except temporary mutations you revert.

## 2. Task
Ticket ask, verbatim: "add a proper typed model for these fields (a `RichFeature` model, or optional fields on `Feature`)". The fields:
`power_roll`, `sections`, `enhancements`, `intro`, `body`, `trailing`, `level`. The ledger rules optional fields on `Feature`, written by toDTO.
Execute and probe, do not only read:
1. Build and run the whole suite yourself.
2. Your OWN corpus check over /home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only), all featureblock,
   dynamic-terrain, feature and statblock records: every one of the seven fields deep-equals its source after JSON and after YAML round trips; no other
   output key changed against a base build. Expected feature entries kept: body 292, sections 169, power_roll 167, level 151, intro 61, trailing 9.
   Also: a second round trip equals the first, and features nested in an effect (`effects[].features`) behave the same.
3. Types: write a small consumer .ts compiled with `strict` against the built dist/index.d.ts AND the `./model` entry: the three interfaces import, `feature.level`
   and `feature.power_roll?.tiers.low` need no cast, wrong shapes are rejected. Also that code of the form
   `(feature as Feature & { level?: unknown }).level` (what the plugin has today) still compiles.
4. Compare the interfaces field by field with `$defs.richFeature` in src/schema/featureblock.schema.json, required vs optional included.
5. Mutate: remove each copied line in partialFromModel; a test must fail for each. Remove one type; the build or tests must fail.
6. The sc-md writer output for the corpus featureblocks is byte-identical to base.
7. Does anything in the SDK (writers, the validator, sc-convert, the identifier) treat output with these keys differently? Compare the
   validation errors of round-tripped featureblocks, base vs head: none may be new.
8. The changelog bullet and code comments are true, the commit has no attribution trailer, nothing out of scope was changed.

## 3. Gates
Node is not on PATH: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc420-sdk-featureblock-types -- bash <script file>`; the script does the cd and
records exit codes (devbox eats `$?`). `npm run build`, then `npx jest`.

## 4/5. Report and return contract
Return the report INLINE as your final text, to the ticket-owner, not a human: a <=10-line summary first, verdict (LAND / FIX), measured numbers,
findings by severity with file:line, failure scenario and prescribed fix, and absolute paths of any artifact.

## Footguns
- Scratch: private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc420-review/, uniquely named files; build the base version in there
  (`git -C <path> archive 8b14cf1` extracted there), never by switching the worktree's branch.
- Blocking foreground calls, output redirected to a file; no background jobs or monitors; never key a wait on a scratch file.
- No `rm` with variables or globs, no pkill by pattern, `git -C <absolute path>` always.
- You cannot SendMessage the ticket-owner. Need input: end with STATUS: NEEDS_CONTEXT. Any message must start with `SC-420:`.
