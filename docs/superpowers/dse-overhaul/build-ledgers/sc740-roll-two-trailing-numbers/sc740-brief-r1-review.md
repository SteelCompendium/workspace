# SC-740 round 1: independent review brief

## 1. Context
- Read decisions.md (rulings R1-R8) in the ledger folder below. sc740-r1-impl-report.md may not exist yet: the implementer is still
  running lifecycle and e2e. Do not wait for it.
  Ledger: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc740-roll-two-trailing-numbers/ .
- Code: /home/scott/code/steelCompendium/worktrees/sc740-roll-two-trailing-numbers/draw-steel-elements, branch sc740-roll-two-trailing-numbers.
  Review 480d0381..f929f76c. You did not write it.
- That worktree is READ ONLY for you: lifecycle and e2e runs are using it right now. Make your own clone:
  `git clone <that path> /tmp/claude-1000/s/281410877227/scratchpad/sc740-r1-review/clone`, then `git -C <clone> checkout --detach f929f76c`, then `npm ci`
  there. All mutations, builds and gates happen in the clone. Do not push from it.
- You never call the tracker, never push.

## 2. Task
Execute and probe, do not only read.
1. Differential probe: run the base parser and the new parser over (a) every distinct `roll:` value and bold roll line in
   steel-etl/input, data/data-unified (main checkout, read only), the plugin's demo-vault, docs, visual-harness and e2e fixtures, and (b) your own
   hand-written lines. For (a) no result may differ. For (b) check R1-R5, plus odd input: ranges such as "test 12-16", "level-1", dates,
   em dash, very long strings (regex cost), empty string, tabs, non-breaking spaces. Report anything a real user could plausibly write that now
   gives a worse result than before, and say how plausible it is.
2. Trace every consumer of `flatBonus` and of the flat-roll bonus, in ds-roll and in ability cards: total, tier, breakdown text, history,
   shown expression. Look for places that print or assume a positive number.
3. Mutate the fix (undo each part) and confirm that a test fails for each.
4. Read docs/rolling.md and the CHANGELOG entry against the actual behaviour.
5. Run tsc, lint, lint:review and jest at the head, in the clone. Expected on the base 480d0381: tsc clean, lint 0 errors / 1 warning, lint:review 0 errors /
   42 warnings, jest 15886 passed / 2 skipped plus the new tests. A test that reads workspace-level docs may fail in a clone outside the
   workspace: confirm the cause before reporting it. Do NOT run lifecycle or e2e; the owner checks those logs.

## 3. Mechanics
- `devbox run -c <abs plugin dir> -- bash <script file>`; script and logs in your own new folder
  /tmp/claude-1000/s/281410877227/scratchpad/sc740-r1-review/ ; exit codes written by the script itself. One blocking foreground call per gate.
- `git -C <absolute path>` for every git command. No `rm` with a variable or glob. Never pkill by pattern.
- Never key a wait-loop on a scratch file you did not create in this run. Redirect long output to files (600 s stream watchdog).
- You cannot SendMessage the ticket-owner. If you need input, end with STATUS: NEEDS_CONTEXT and the question.
- If the report-file write is blocked by your harness, return the report inline.

## 4. Report
sc740-r1-review-report.md in the ledger folder above, opening with an executive summary of 10 lines or fewer: verdict (APPROVE / FIX), findings by severity
with file:line, a failure scenario and a prescribed fix each. Final text: raw facts for the ticket-owner, plus absolute log paths.
