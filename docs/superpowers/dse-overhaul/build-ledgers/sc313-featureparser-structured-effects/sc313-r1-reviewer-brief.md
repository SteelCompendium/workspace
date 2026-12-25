# SC-313: independent review brief

Goal: decide whether the SC-313 branch can land. It gives plain features and traits a real `effects` list in the data files. The two failures that would hurt most are text lost or reordered in any of the roughly 970 features, and any change to output that was not meant to change (abilities, statblocks, featureblocks, site page bodies).

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc313-featureparser-structured-effects`. The spec is `L/sc313-decisions.md` (facts, and calls C1 to C10). The implementer's brief and report are there too: `sc313-r1-implementer-brief.md`, `sc313-r1-implementer-report.md`. Check the report's claims; do not rely on them. Workers never call the tracker, to read or to post.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc313-featureparser-structured-effects`. Review `W/steel-etl` from `origin/main` to the branch tip, and the superproject commit (pointer, CHANGELOG).
- Do not change the branch. For builds and probes use your own copy, made with `git clone` into your scratch folder, or a build folder outside W; if you must build in W, leave every tree clean.

## What to do

Run things; do not only read.

1. Build before and after output yourself for the tip. The implementer's base output may be reused once you have confirmed which commit it came from. Commands, from a `steel-etl` folder with `v2` beside it: `steel-etl gen --config pipeline.yaml --all`, then `steel-etl site --config ../v2/site.yaml`. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.
2. Write your own no-text-lost check, without looking at the implementer's: for every plain feature and trait, compare the entries, put back together in order, with `metadata.content` and with the base output's single entry. Check order as well as words, links included.
3. Diff base against tip over every format, the site pages and the API files. Sort the differences into kinds, count them, and explain any that C1 to C9 do not call for.
4. Validate the generated JSON of all plain features and traits against `W/data-sdk-npm/src/schema/feature.schema.json`.
5. Try to break the parser with inputs the books do not have today but could: a tier list with no paragraph before it, or straight after a heading; two tier lists in a row; a heading at the very end; a table straight under prose with no blank line; a nested bullet list; a numbered list; a wrapped label paragraph; bold text at the start of a sentence that is not a label; a label with nothing after it; a code fence; a multi-line HTML comment. Lost text is a finding. Merely odd grouping is LOW.
6. Look for readers of the old shape that now get less than the full text: anything in the workspace's repos that reads a feature's first `effects` entry, or that assumes one entry. That includes `W/draw-steel-elements`, `W/data-sdk-npm`, the site code and the API writer.
7. Check that each test fails when the behavior it covers is broken, by reverting pieces of the change in your copy.
8. Look at the before and after pictures in L (`sc313-r1-*-before.png`, `-after.png`) and give your own opinion on whether the plugin's cards got easier or harder to read. Say so plainly if they got worse.
9. Read the docs note and the CHANGELOG bullet as a user of the data files would: is every sentence true, and is anything missing?

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l` on the touched files, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. Commit messages end in `(SC-313)` and carry no co-author trailer or AI attribution (the user's rule); check with `git log --format=%B`.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc313-r1-review`. That scratchpad is shared, so never wait on or trust a file there that you did not write, except the implementer's base output.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern.

## Return

Write the full report to `L/sc313-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Findings by severity (HIGH, MED, LOW, INFO), each with file:line, the input that shows it, what goes wrong and the fix you suggest. Include the ones you are unsure of, marked as such. Your final text goes to the ticket-owner, not to a person: verdict (land, fix first, or stop), counts, findings, artifact paths. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
