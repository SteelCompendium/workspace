# SC-369 round 1: reviewer brief

You are the independent reviewer of a very small change you did not write: the label on a single rule's tile becomes singular for three groups. Decide whether it is ready to land. Keep the review in proportion; items 1 to 5 are the whole scope.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc369-rule-tiles-plural-group-names`. Read `L/sc369-decisions.md` first: the goal, the facts and the owner's ruling. It replaces the ticket; workers never call the tracker, to read or to post. `L/sc369-r1-implementer-report.md` is the author's account: treat it as claims to check.
- W is `/home/scott/code/steelCompendium/worktrees/sc369-rule-tiles-plural-group-names`. Review steel-etl `7142049..HEAD` (`W/steel-etl`) and the superproject `23ce40b1..HEAD` (`W`). If the ledger's Progress section names newer bases, use those.
- Leave W as you found it: no edits, no commits, and clean trees when you finish. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.

## What to find out

1. Build the site at the tip yourself and compare `v2/docs` with the author's base copy in `/tmp/claude-1000/s/281410877227/scratchpad/sc369-r1-impl/docs-base-r2` (first confirm that it was made from the base). Are the only differences the group labels on rule tiles, for Monster, Treasure and Negotiation?
2. Is a plural group name left on any single rule, anywhere on the site: tiles, the rule's own page, Search & Filter, the chapters under Books? And did any page title, folder card or nav title lose its plural?
3. Does the new test fail when the fix is taken out?
4. Are the CHANGELOG bullet, the code comment and any doc change true and clear?
5. Gates: `go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok).

If a fault is older than this change, say so and show it at the base.

To build, from `W/steel-etl`: `steel-etl gen --config pipeline.yaml --all`, then `steel-etl site --config ../v2/site.yaml`. `--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.

Commit messages must have no co-author trailer and no AI attribution (the user's rule). Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc369-r1-review`. That scratchpad is shared, so apart from the author's base copy, never wait on or trust a file there that you did not write in this run. To test with the fix removed, use a copy of the repo there, not W.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc369-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline. Your final text goes to the ticket-owner, not to a person: the verdict (land, or fix first), then each finding with severity, file:line, the case where it goes wrong and the fix you would make, then what you ran with its numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
