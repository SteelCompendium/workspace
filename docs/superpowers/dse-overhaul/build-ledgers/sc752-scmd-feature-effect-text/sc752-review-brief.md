# SC-752 independent review brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc752-scmd-feature-effect-text/decisions.md (ticket text, facts,
  owner rulings) and sc752-impl-brief.md beside it. The implementer's sc752-impl-report.md is there too: treat its numbers as claims.
- Code: /home/scott/code/steelCompendium/worktrees/sc752-scmd-feature-effect-text/data-sdk-npm, branch sc752-scmd-feature-effect-text, base
  v3 0efdae5. Review `git -C <that path> diff 0efdae5..HEAD`.
- You did not write this code. Do not edit the worktree; build the base and any mutants in copies under your scratch folder.
- Never touch the tracker, never push, never publish.

## 2. Task: execute and probe, do not just read
1. Build and run jest at head yourself. Base: 16/16 suites, 507 tests.
2. With your OWN corpus script (not the implementer's), over all `type: feature`, `statblock` and `featureblock` records in
   /home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json (read-only), base against head: (a) write -> read -> write
   gives the same bytes; list what does not and why; (b) per field, records that differ from the source. Look above all for
   anything right at base and wrong at head. (c) Writer output identical.
3. Fuzz base against head with generated features: effects mixing names, costs, multi-paragraph text, lists, bold bullets, tables,
   rolls with and without tiers, crit, nested features (two levels), triggers. No input may lose more text at head than at base.
   Also fuzz hand-written spacing: no blank lines between components, several blank lines, whitespace-only lines, indented
   bullets and tiers, bare `>` lines, `<!-- -->` separators, CRLF. SC-749's review found its two regressions there.
4. Probe blank lines between title, flavor, table, trigger and effects, each present and absent; a feature with no title; input
   that is entirely a blockquote; leading blank lines; frontmatter.
5. Probe bullets: tier labels with `Natural 19-20`, a non-tier bullet whose text mentions `17+` or `12-16`, one directly after tiers,
   after a roll with no tiers, after a nested feature, and as the first line of an effect.
6. Probe costs: ranges with en dash and hyphen, with and without `Spend`, and names that start with a digit.
7. Mutate the new logic (at least one mutant per part a to d) and confirm a test fails for each.
8. No regex lookbehind in the build output. No existing test or fixture edited. Changelog and class comment say what is true,
   briefly. Commit has no attribution trailer.

## 3. Gates
Node is not on the system PATH. Run: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc752-scmd-feature-effect-text -- bash <script file>`;
the script does the cd and records exit codes itself (devbox's wrapper eats `$?`).

## 4. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc752-scmd-feature-effect-text/sc752-review-r1.md, opening with a <=10-line
executive summary. If that write is blocked, return the report inline.
Findings by severity (critical/high/medium/low/info) with file:line, a concrete failure scenario and a prescribed fix. Verdict: LAND or FIX.

## 5. Return contract
Your final text goes to the ticket-owner, not a human: raw facts (verdict, findings, measured numbers), no prose, plus absolute
paths of every artifact.

## Footguns
- Scratch: private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc752-review/ with uniquely named files. The parent dir is shared;
  never key a wait-loop on a scratch filename or its contents.
- Run gates as blocking foreground calls with output redirected to a file; no background jobs or monitors.
- No `cd X && ...` compounds outside script files, no `rm` with variables or globs, no pkill by pattern. Use the Write tool for
  files. Use `git -C <absolute path>` for every git command.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  Any message you do send must start with `SC-752:`.
