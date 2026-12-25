# SC-787 round 1: reviewer brief

You are the independent reviewer of a small change you did not write. Decide whether it is ready to land, by running it as well as reading it. Match the effort to the size: a heading attribute written in one place and read in another, tests, and a CHANGELOG bullet.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc787-this-ones-yours-action-label`. Read `L/sc787-decisions.md` first: the goal, the facts and the owner's rulings. It replaces the ticket; workers never call the tracker, to read or to post. `L/sc787-r1-implementer-report.md` is the author's account: treat it as claims to check.
- W is `/home/scott/code/steelCompendium/worktrees/sc787-this-ones-yours-action-label`. Review steel-etl `4731c3a..HEAD` (`W/steel-etl`) and the superproject `e6334c43..HEAD` (`W`). If the ledger's Progress section names newer bases, use those.
- Leave W as you found it: no edits, no commits, and clean trees when you finish. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.

## What to find out

1. Does every card of This One's Yours on the site, nested or not, now say "Free Triggered Action", with the matching accent key and glyph? Is the parent feature's grant phrase right wherever it is shown?
2. Generate data and docs at the tip yourself and compare them with the author's base output in `/tmp/claude-1000/s/281410877227/scratchpad/sc787-r1-impl` (first confirm that it was made from the base). Explain every difference. Rulings R1 and R2 say what is expected.
3. Does anything that reads these headings (steel-etl, the v2 scripts, the data consumers in `W/data-sdk-npm`, `W/draw-steel-elements`, `W/data-gen`) fail on the extra attribute, or on its value with spaces in it?
4. Is any other nested card on the site wrong because a fact in its source annotation does not reach it (action, distance, target, keywords, subtype and so on)? Compare nested cards with the abilities' own pages by script. Such faults are older than this change; list them, do not fail the change for them.
5. Do the new tests fail when each half of the fix is taken out?
6. Are the CHANGELOG bullet, the comments and the docs true and clear?
7. Look at the author's screenshots in L.

If a fault is older than this change, say so and show it at the base. A `mkdocs build` of your own is not needed unless you doubt the author's.

## Builds and gates

From `W/steel-etl`: `steel-etl gen --config pipeline.yaml --all`, then `steel-etl site --config ../v2/site.yaml`. `--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.

Gates: `go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`.

Commit messages must have no co-author trailer and no AI attribution (the user's rule). Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc787-r1-review`. That scratchpad is shared, so apart from the author's base output, never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc787-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline. Your final text goes to the ticket-owner, not to a person: the verdict (land, or fix first), then each finding with severity, file:line, the case where it goes wrong and the fix you would make, then what you ran with its numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
