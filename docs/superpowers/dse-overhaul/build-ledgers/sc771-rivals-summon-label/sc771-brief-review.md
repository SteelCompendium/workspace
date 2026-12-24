# SC-771 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc771-rivals-summon-label (branch `sc771-rivals-summon-label` everywhere).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc771-rivals-summon-label.

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing. The change
is very small, so keep the review in proportion: the probes below, nothing wider.

## Context
1. LEDGER/sc771-decisions.md (rulings R1 to R6 and the correction to R3 are the spec), then LEDGER/sc771-impl-r1-report.md (treat its claims as
   unproven).
2. Diffs: `git -C W/steel-etl diff origin/main...HEAD` and `git -C W diff origin/main...HEAD`.
3. Never call the tracker (Linear).

## Probe
1. Build the branch yourself (gen --all, then site with v2/site.yaml, from W/steel-etl). With your own script, read every
   statblock page and card in W/v2/docs/Browse and tabulate the label against the SCC type path. Expected: all 32 rivals
   "Monster" on their page and on every card; the 14 Rival Summoner minions, the player Summoner's minions and champions, and
   the Devil Detective's 3 summons "Summon" (they were "Retainer" before, ruling R6); the Devil Detective "Retainer"; companions "Companion"; retainers "Retainer"; no other family changed. Compare
   with the committed v2 docs or a base build to prove nothing else moved.
2. Code: is it the smallest correct change? Are the doc comment and any docs it touches true?
3. Test: do the rival cases fail on the base code? Are the codes in it real ones?
4. CHANGELOG wording is true.
5. Gates: go build, go vet, go test ./... (8 packages ok), gofmt no worse than base, gen 0 WARN. Commit messages carry no
   Co-Authored-By or AI attribution. No v2 commit, no submodule pointer bump.

No mkdocs build is needed unless you doubt the screenshots.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; record exit codes inside the script file. Piping a gate through
  tail hides failures.
- Never run `steel-etl site` with pipeline.yaml. Only v2/site.yaml.
- `git -C <abs path>` for every git command. For a base build use a scratch clone or worktree at an absolute path you
  created. Leave the trees clean: restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
  `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
  `git -C W/steelCompendium.github.io checkout -- docs/api/v1/` followed by
  `git -C W/steelCompendium.github.io clean -fdq docs/api/v1/`.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc771-review-r1/, unique file names; the scratchpad is
  shared and pre-populated. No `rm` with a variable or glob, no pkill by pattern. Gates as blocking foreground calls with
  output redirected to a file, no background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc771-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
