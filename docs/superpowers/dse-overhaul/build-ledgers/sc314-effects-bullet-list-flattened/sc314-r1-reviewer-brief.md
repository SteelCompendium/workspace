# SC-314 round 1: reviewer brief

You are the independent reviewer of a small change you did not write. Decide whether it is ready to land, by running it as well as reading it. The change alters strings in the published data, so the point is to be sure that only bullet lists changed, and changed correctly.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc314-effects-bullet-list-flattened`. Read `L/sc314-decisions.md` first: the goal, the facts and the owner's rulings. It replaces the ticket; workers never call the tracker, to read or to post. `L/sc314-r1-implementer-report.md` is the author's account: treat it as claims to check.
- W is `/home/scott/code/steelCompendium/worktrees/sc314-effects-bullet-list-flattened`. Review steel-etl `58a0654..HEAD` (`W/steel-etl`) and the superproject `f29263fd..HEAD` (`W`). If the ledger's Progress section names newer bases, use those.
- Leave W as you found it: no edits, no commits, and clean trees when you finish. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.

## What to find out

1. Generate data and docs at the tip yourself and compare them with the author's base output in `/tmp/claude-1000/s/281410877227/scratchpad/sc314-r1-impl` (first confirm that it was made from the base). Explain every difference, in all formats and in the site docs. Check each changed list against the book source: same items, same order, same text, none merged, split or lost.
2. Is any flattened list left, in the data or on a site page, including lists in fields other than `effects[]`? Is any text now broken over lines that is not a list?
3. Edge cases for the three data parsers and the two card renderers: a list directly under prose with no blank line; prose directly after a list; blank lines between items; an indented sub-list; a wrapped item; a list next to a tier list or in a dice-in-title feature; a list after a bold label. Judge by whether a book contains the case or plausibly could.
4. Do the data's readers handle the new strings? Check with real files (Judgment, War Dog Iron Priest, Throne of Aan): the YAML and the `ds-feature` / statblock code blocks in md-dse parse back to the same string; the SDK (`W/data-sdk-npm`) reads the JSON and YAML, and its markdown writer and reader keep the list; the plugin (`W/draw-steel-elements`, `src/elements/feature/renderFeature.ts`) passes the text to its markdown renderer. Those repos are not part of this change: a fault there is a follow-up, unless the new strings make something worse than it is today.
5. Do the new tests fail when each part of the fix is taken out?
6. Is the generated HTML valid (no `<ul>` inside a `<p>`), and do the author's screenshots in L show proper lists?
7. Are the CHANGELOG bullet and the note in `docs/statblocks.md` true and clear?

If a fault is older than this change, say so and show it at the base.

## Builds and gates

From `W/steel-etl`: `steel-etl gen --config pipeline.yaml --all`, then `steel-etl site --config ../v2/site.yaml`. `--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree. A `mkdocs build` is only needed if you doubt the screenshots.

Gates: `go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`.

Commit messages must have no co-author trailer and no AI attribution (the user's rule). Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc314-r1-review`. That scratchpad is shared, so apart from the author's base output, never wait on or trust a file there that you did not write in this run. To test with parts of the fix removed, or to install node packages, use a copy of the repo there, not W.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc314-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline. Your final text goes to the ticket-owner, not to a person: the verdict (land, or fix first), then each finding with severity, file:line, the case where it goes wrong and the fix you would make, then what you ran with its numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
