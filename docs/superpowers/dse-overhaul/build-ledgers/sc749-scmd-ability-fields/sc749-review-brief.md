# SC-749 independent review brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc749-scmd-ability-fields/decisions.md (ticket text, facts,
  owner rulings) and sc749-impl-brief.md beside it. The implementer's sc749-impl-report.md is there too: treat its numbers as claims.
- Code: /home/scott/code/steelCompendium/worktrees/sc749-scmd-ability-fields/data-sdk-npm, branch sc749-scmd-ability-fields, base v3 4eb6517.
  Review `git -C <that path> diff 4eb6517..HEAD`.
- You did not write this code. Do not edit the worktree; build the base and any mutants in copies under your scratch folder.
- Never touch the tracker, never push, never publish.

## 2. Task: execute and probe, do not just read
1. Build and run jest at head yourself. Base: 16/16 suites, 466 tests.
2. With your OWN corpus script (not the implementer's), round trip the 527 statblocks and all `type: feature` records in
   /home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only) through sc-md, base against head. Per field: records
   that differ from the source, before and after. Look above all for anything right at base and wrong at head.
3. Writer output byte-identical, base against head, over the same corpus.
4. Probe the title rule: two groups, names that contain parentheses, no group, case variants, titles inside nested features.
5. Probe the ability table: every combination of empty cells, uneven padding, a missing outer pipe, a header with one cell.
6. Probe effects: text after a roll, after tiers with no roll line, after nested features, multi-line text, tiers following text.
7. Probe CRLF in all three readers: with and without frontmatter, nested blockquotes, mixed endings; compare with LF deep-equal.
8. Mutate the new logic (at least one mutant per part a to d) and confirm a test fails for each.
9. Fixture changes: only "Villain Action N" moved from ability_type to cost, nothing else.
10. No regex lookbehind in the build output. Changelog and class comment say what is true, briefly. Commit has no attribution trailer.

## 3. Gates
Node is not on the system PATH. Run: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc749-scmd-ability-fields -- bash <script file>`;
the script does the cd and records exit codes itself (devbox's wrapper eats `$?`).

## 4. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc749-scmd-ability-fields/sc749-review-r1.md, opening with a <=10-line executive summary.
If that write is blocked, return the report inline.
Findings by severity (critical/high/medium/low/info) with file:line, a concrete failure scenario and a prescribed fix. Verdict: LAND or FIX.

## 5. Return contract
Your final text goes to the ticket-owner, not a human: raw facts (verdict, findings, measured numbers), no prose, plus absolute
paths of every artifact.

## Footguns
- Scratch: private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc749-review/ with uniquely named files. The parent dir is shared;
  never key a wait-loop on a scratch filename or its contents.
- Run gates as blocking foreground calls with output redirected to a file; no background jobs or monitors.
- No `cd X && ...` compounds outside script files, no `rm` with variables or globs, no pkill by pattern. Use the Write tool for
  files. Use `git -C <absolute path>` for every git command.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  Any message you do send must start with `SC-749:`.
