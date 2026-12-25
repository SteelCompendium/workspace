# GH360 r2 - independent review (orchestration:reviewer)

Ledger: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh360/gh360-decisions.md (read first).
Implementer report: same dir, gh360-r1-implement.md. Under review: branch `gh360` in
/home/scott/code/steelCompendium/worktrees/gh360/draw-steel-elements, one commit on origin/develop. READ-ONLY there: the owner is
running lifecycle and e2e in that tree. Never write, build or run jest in it, and never in /home/scott/code/steelCompendium/workspace/.
Do your runs in your own copy: `git clone` that repo dir to /tmp/claude-1000/s/281410877227/scratchpad/gh360-r2-review/dse, check out the
reviewed sha, symlink the worktree's node_modules. (token-coverage tests skip outside a worktree: 2 more skipped is expected.)

Execute, do not just read:
1. Behaviour sweep: extract EVERY `*.statblock/*` code from
   /home/scott/code/steelCompendium/workspace/steel-etl/classification.json (read-only; gitignored build output), run old and new label logic over all of them (through
   `statblockHeaderParts`), list every code whose label changed. Expected: rivals (not their summoner minions), gorrre, razor, violent,
   source-of-earth, and nothing else. Check parity with the site's Go function `statblockKindNoun` in steel-etl
   (commit c5b4cd08, `git -C /home/scott/code/steelCompendium/workspace/steel-etl show c5b4cd08`) on the same set.
2. Other surfaces that show or derive this label or hardcode the old rule (sticky header, ds-scc by reference, collapsed summary,
   compendium search / snapshot insert, docs, .repo-docs): any still wrong?
3. Tests: do the changed cases fail on the old function? Mutants: restore the rival test; put retainer before summoner; drop
   `monster.summon.`; each must be killed.
4. Premise check: no fixture rendered by `npm run shots` or parity has an scc whose label changes (so shots / freeze / parity need no
   local run). Grep the fixtures actually used by visual-harness and src/elements/*/example*.yaml.
5. CHANGELOG wording true and plain; comments true; commit message has no AI attribution or Co-Authored-By.
6. tsc, lint, the statblock test files, then full jest in your copy.

Rules: devbox (`devbox run -c <your copy> -- bash <script file>`), gate exit codes via script files, no pipes on gates, foreground only,
no `rm` with variables/globs, no pkill, `git -C <abs path>`. No tracker, no push, no edits to the branch. If something needs input, end with
STATUS: NEEDS_CONTEXT and the question.
Report: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh360/gh360-r2-review.md (inline if blocked), opening with a summary
of at most 10 lines: verdict LAND / FIX, findings by severity with file:line, failure scenario and prescribed fix.
Final text goes to the ticket-owner: raw facts and paths.
