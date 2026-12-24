# SC-747 reviewer brief (independent; you did not write this code)

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc747-sdk-cost-flavor/decisions.md (rulings, facts).
- Code: /home/scott/code/steelCompendium/worktrees/sc747-sdk-cost-flavor/data-sdk-npm, branch sc747-sdk-cost-flavor, base efeecb5 (v3).
  Review `git -C <that path> diff efeecb5..HEAD`. Leave the worktree as you found it (no commits, `git status` clean at the end).
- Baseline at base: measure it yourself on a build of efeecb5 (it was 16 suites, 448 tests at the older 940f281).
- Never touch the tracker, never push, publish or deploy. Do not edit source except temporary mutations you revert.

## 2. Task
Ticket ask, verbatim: "add both as optional fields to the model and DTO, omitted when empty, with a parity test in
`src/__tests__/io/dto-field-parity.test.ts`." ("both" = `cost` and `flavor` on Statblock.)
Execute and probe, do not only read:
1. Build and run the whole suite yourself.
2. Write your OWN corpus check over the 527 `type: statblock` JSON records in
   /home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only): cost and flavor survive in
   JSON and YAML round trips (the SDK has no XML reader or writer; confirm); keys absent when unset or ""; no other output key changed against a base build.
3. Mutate: remove each copied line in partialFromModel, and each empty check, and confirm a test fails.
4. Validate a round-tripped record with both fields against statblock.schema.json with the repo's validator.
5. Check the sc-md writer output is byte-identical to base for the corpus (it must be unchanged).
6. Check the changelog bullet is true, the commit has no attribution trailer, and nothing out of scope was changed
   (schema, src/io/markdown, version, README, Feature `ability`).

## 3. Gates
Node is not on PATH: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc747-sdk-cost-flavor -- bash <script file>`; the script does the cd and
records exit codes (devbox eats `$?`). `npm run build`, then `npx jest`.

## 4/5. Report and return contract
Return the report INLINE as your final text, to the ticket-owner, not a human: verdict (LAND / FIX), measured numbers, findings by severity
with file:line, failure scenario and prescribed fix, and absolute paths of any artifact.

## Footguns
- Scratch: private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc747-review/, uniquely named files; build the base version in there
  (e.g. `git -C <path> archive efeecb5` extracted there), never by switching the worktree's branch.
- Blocking foreground calls, output redirected to a file; no background jobs or monitors; never key a wait on a scratch file.
- No `rm` with variables or globs, no pkill by pattern, `git -C <absolute path>` always.
- You cannot SendMessage the ticket-owner. Need input: end with STATUS: NEEDS_CONTEXT. Any message must start with `SC-747:`.
