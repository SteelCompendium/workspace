# SC-765 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc765-rival-malice-card (branch `sc765-rival-malice-card` everywhere).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc765-rival-malice-card.

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing.

## Context
1. LEDGER/sc765-decisions.md (rulings R1 to R4 are the spec), then LEDGER/sc765-impl-r1-report.md (treat its claims as
   unproven).
2. Diffs: `git -C W/steel-etl diff origin/main...HEAD` and `git -C W diff origin/main...HEAD`.
3. Never call the tracker (Linear). Out of scope: the Rival Summoner's minions missing from the echelon sections (SC-766).

## Probe
1. Build base and branch yourself (gen --all, then site with v2/site.yaml) and diff data and docs. Expected: only
   Browse/monster/rival/index.md changes, by one card block.
2. With your own script: for every bestiary group folder on the branch build, list the leaf pages in the group's own folder and
   check that the group's landing links each one exactly once and that every link resolves. Report any page still missing.
3. Code: does the function behave the same for groups without echelons, for echelon pages, and for a type root such as
   `retainer/`? Is the change the smallest one that does the job, and do the comments and site-builder.md tell the truth?
4. SC-345 has landed and is in the base (steel-etl 0c6b329). On the branch build the Rivals page reads group text, Malice card,
   `## 1st Echelon`, its prose, its cards. No prose lost or moved on any of the four echelon groups (demon, rival, undead,
   war-dog). Confirm the branch sits on the current origin/main of both repos.
5. Test: does it fail on the base code? Does it check order and hrefs?
6. CHANGELOG wording is true.
7. Gates: go build, go vet, go test ./... (8 packages ok), gofmt no worse than base, gen 0 WARN. Commit messages carry no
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
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc765-review-r1/, unique file names; the scratchpad is
  shared and pre-populated. No `rm` with a variable or glob, no pkill by pattern. Gates as blocking foreground calls with
  output redirected to a file, no background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc765-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
