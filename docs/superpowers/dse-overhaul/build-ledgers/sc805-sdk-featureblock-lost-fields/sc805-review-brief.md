# SC-805 reviewer brief (independent; you did not write this code)

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc805-sdk-featureblock-lost-fields/decisions.md (rulings, facts).
- Code: /home/scott/code/steelCompendium/worktrees/sc805-sdk-featureblock-lost-fields/data-sdk-npm, branch sc805-sdk-featureblock-lost-fields, base 59343cb (v3).
  Review `git -C <that path> diff 59343cb..HEAD`. Leave the worktree as you found it (no commits, `git status` clean at the end).
- Baseline at base: 16 suites, 555 tests; confirm on your own build of 59343cb.
- Never touch the tracker, never push, publish or deploy. Do not edit source except temporary mutations you revert.

## 2. Task
Ticket ask, verbatim: "add the three as optional fields on the model and DTO, as SC-747 did for statblock `cost` and `flavor`, and make written
featureblocks pass the schema." The three: `kind`, `role`, `terrain_type`. Two design rulings are in the ledger; challenge them if a probe breaks one.
Execute and probe, do not only read:
1. Build and run the whole suite yourself.
2. Your OWN corpus check over /home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only), all featureblock, dynamic-terrain, feature
   and statblock records, base against head: how many of the 156 featureblocks deep-equal their source and pass featureblock.schema.json after JSON and after
   YAML round trips (expected 156 pass, 0 at base; name every difference from source); feature and statblock output unchanged; a second round
   trip equals the first; sc-md writer output byte-identical to base.
3. Construction paths: `new Featureblock({...})` with and without type, copying a Featureblock, fromDTO, the adapter, `new FeatureblockDTO`, `FeatureblockDTO.fromModel`, type missing /
   null / unknown / `dynamic-terrain`, a source object with an explicit `type: undefined`. None may write an invalid or missing type. Input objects are not mutated.
4. Claim to test: dropping `type`/`feature_type` from a block's features loses nothing. Try features authored with an explicit `feature_type` of trait, ability
   and subtrait that disagree with their shape: is the re-read model the same as at base? Features nested in an effect too.
5. Identifier: `dynamic-terrain` JSON and YAML; every other published type still identifies as at base; sc-convert on a dynamic-terrain file, json -> yaml -> json.
6. Types: a strict consumer .ts against the built dist: the new fields need no cast; the plugin's current forms
   `(fb as Featureblock & { kind?: unknown }).kind` and code building `new Featureblock({...})` still compile. Then type-check the plugin's source
   (/home/scott/code/steelCompendium/worktrees/sc805-sdk-featureblock-lost-fields/draw-steel-elements, tsc --noEmit in a COPY in your scratch) against head.
   Also list plugin code that would behave differently with this SDK: anything keyed on a featureblock DTO's `type === 'featureblock'` or on a block feature's
   `type`/`feature_type` (src/authoring/compendiumInsert.ts trimSnapshotDTO is one). Report only; the plugin is not changed here.
7. Schema: a featureblock read from sc-md (tests' fixtures) and written as JSON: which schema errors remain, base against head? Report the list and counts;
   the ledger does not promise these pass.
8. Mutate: remove each copied line, the type memory, the key stripping, the identifier case; a test must fail for each.
9. The changelog bullet and comments are true, the commit has no attribution trailer, nothing out of scope was changed.

## 3. Gates
Node is not on PATH: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc805-sdk-featureblock-lost-fields -- bash <script file>`; the script does the cd and
records exit codes (devbox eats `$?`). `npm run build`, then `npx jest`.

## 4/5. Report and return contract
Return the report INLINE as your final text, to the ticket-owner, not a human: a <=10-line summary first, verdict (LAND / FIX), measured numbers,
findings by severity with file:line, failure scenario and prescribed fix, and absolute paths of any artifact.

## Footguns
- Scratch: private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc805-review/, uniquely named files; build the base version in there
  (`git -C <path> archive 59343cb` extracted there), never by switching the worktree's branch.
- Blocking foreground calls, output redirected to a file; no background jobs or monitors; never key a wait on a scratch file.
- No `rm` with variables or globs, no pkill by pattern, `git -C <absolute path>` always.
- You cannot SendMessage the ticket-owner. Need input: end with STATUS: NEEDS_CONTEXT. Any message must start with `SC-805:`.

## Addendum: head is e8bf236
- The implementer edited test fixtures: 6 `dto-json` files (dropped `type`/`feature_type` from block features) and refreshed `corpus-yaml/goblin-malice.yaml` and
  `dart-trap.yaml` from data-unified. Check: the refreshed two equal the published records; the edits only removed those two keys; no coverage was lost (is
  reading a block whose features DO carry `type`/`feature_type`, i.e. files written by today's released SDK, still tested? If not, say so).
- Implementer's report: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc805-sdk-featureblock-lost-fields/sc805-impl-report.md. Verify its claims, do not trust them.
