# SC-766 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc766-rivals-summoner-minions (branch `sc766-rivals-summoner-minions` everywhere).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc766-rivals-summoner-minions.

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing.

## Context
1. LEDGER/sc766-decisions.md (rulings R1 to R4 are the spec), then LEDGER/sc766-impl-r1-report.md (treat its claims as
   unproven).
2. Diffs: `git -C W/steel-etl diff origin/main...HEAD` and `git -C W diff origin/main...HEAD`.
3. Never call the tracker (Linear).

## Probe
1. Build base and branch yourself (gen --all, then site with v2/site.yaml) and diff data and docs. Expected: only
   Browse/monster/rival/index.md changes, by four folder-card blocks (counts 3, 3, 4, 4).
2. With your own script, on the branch build: for each of the four echelon groups (demon, rival, undead, war-dog), the set of
   cards in the group page's `## Nth Echelon` section equals the set on that echelon's own page, in the same order, with hrefs
   that resolve to the same pages. Nothing appears twice, and no echelon prose is lost or moved.
3. Code: same behaviour for groups without echelons, for echelon pages, and for a type root such as `retainer/`? Is the change
   the smallest one that does the job? Do the comments and site-builder.md tell the truth?
4. Test: does the group-page part fail on the base code? Does it check order, href and count?
5. CHANGELOG wording is true.
6. Gates: go build, go vet, go test ./... (8 packages ok), gofmt no worse than base, gen 0 WARN. Commit messages carry no
   Co-Authored-By or AI attribution. No v2 commit, no submodule pointer bump.

No mkdocs build is needed unless you doubt the screenshot.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; record exit codes inside the script file. Piping a gate through
  tail hides failures.
- Never run `steel-etl site` with pipeline.yaml. Only v2/site.yaml.
- `git -C <abs path>` for every git command. For the base build use a scratch clone or worktree at an absolute path you
  created. Leave the trees clean: restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
  `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
  `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc766-review-r1/, unique file names; the scratchpad is
  shared and pre-populated. No `rm` with a variable or glob, no pkill by pattern. Gates as blocking foreground calls with
  output redirected to a file, no background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc766-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
