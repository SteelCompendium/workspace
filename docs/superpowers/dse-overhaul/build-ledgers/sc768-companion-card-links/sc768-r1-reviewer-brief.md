# SC-768 round 1: independent review brief

W = `/home/scott/code/steelCompendium/worktrees/sc768-companion-card-links` (branch `sc768-companion-card-links`).
LEDGER = `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc768-companion-card-links`.

You did not write this change. Run and probe it; do not only read it. Change no tracked file, commit nothing, do not push, land or deploy. Never call the tracker.

## Context

- `LEDGER/sc768-decisions.md`: the cause and rulings R1 to R4 are the spec. `LEDGER/sc768-r1-implementer-report.md`: treat its claims as unproven.
- Diffs: `git -C W/steel-etl diff origin/main...HEAD` and `git -C W diff origin/main...HEAD`.

## Probe

1. Build the base and the branch yourself (from the `steel-etl` folder: `gen --config pipeline.yaml --all`, then `site --config ../v2/site.yaml`) and diff `data` and `v2/docs`. Expected: only `Browse/monster/companion/beastheart/index.md` changes, on 14 lines, losing 15 anchors and no visible text.
2. With your own script, on the branch build: every `.sb-prev` card on every page holds exactly one anchor, `.sb-prev__link`, and that link's page exists. The full cards on the 14 companion pages keep their 15 links, and those resolve. Look for the same fault, an inner link one `../` off, in the other card types on index and landing pages, and report any you find.
3. Code: can a field get a link past the removal (name, eyebrow, EV, stamina, defenses, characteristics, nested bold)? Can it damage a value that holds no link? Is it the smallest change that does the job, and do the comments and `site-builder.md` tell the truth?
4. Tests: do they fail on the base code, and do they fail if the removal skips one zone?
5. The CHANGELOG bullet is true and plain. Commit messages carry no co-author trailer or AI attribution. Nothing is committed in v2, no submodule pointer is bumped, and both branches sit on the current origin/main.
6. Gates: `go build ./...`, `go vet ./...`, `go test -count=1 ./...` (8 packages ok), `gofmt -l internal cmd` lists no touched file, `gen` prints 0 WARN lines.

No `mkdocs build` is needed unless you doubt the screenshot or the click result in the report.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Never pass `pipeline.yaml` to `steel-etl site`: it once wiped a working tree.
- Use `git -C <absolute path>`, never `cd X; git …`. Make the base build in a scratch clone or worktree at an absolute path you created.
- Leave the trees clean. Restore generated files only with `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md` and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc768-r1-review`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run each gate in the foreground, output redirected to a file, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path, no `pkill` by pattern. Never delete anything under `.superpowers/`.

## Return

Write the report to `LEDGER/sc768-r1-review-report.md`, opening with a summary of 10 lines or fewer; if the write is blocked, return it inline. Give findings by severity, each with file:line, a failure scenario and a prescribed fix. End with LAND or FIX FIRST.

Your final text goes to the ticket-owner, not to a person: verdict, findings, measured numbers, absolute paths of evidence. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
