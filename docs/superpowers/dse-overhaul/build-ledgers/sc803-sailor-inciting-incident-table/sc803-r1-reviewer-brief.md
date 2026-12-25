# SC-803 round 1: independent review

You did not write this change. Check it by running things, not only by reading. It is a six-line source edit plus a changelog bullet, so keep the review in proportion.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc803-sailor-inciting-incident-table`. Read `L/sc803-decisions.md` (facts, rulings R1 to R3: this is the spec), then `L/sc803-r1-implementer-brief.md` (the task, build commands, restore commands and working rules, which bind you too), then the summary of `L/sc803-r1-implementer-report.md`. Workers never call the tracker, to read or to post.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc803-sailor-inciting-incident-table`, branch `sc803-sailor-inciting-incident-table`. Review the superproject and `steel-etl` commits on top of `origin/main`. Edit no source file. Never write under `/home/scott/code/steelCompendium/workspace/`, except your report in L.
- Your scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc803-r1-review`.

## Check

1. The diff: only the six rows and the CHANGELOG bullet changed, plus the steel-etl pointer. Compare the row text with the base character by character, links included. Each row has two cells and the numbers run 1 to 6 in order.
2. Your own `gen --all` and `site` at the tip, compared with the base output in `/tmp/claude-1000/s/281410877227/scratchpad/sc803-r1-impl` (first confirm that the base output really came from the base sha). Which files differ, and is every difference explained by the six rows? Which Sailor data fields change?
3. Rendered HTML of both places the table shows on the site (Browse > Careers > Sailor, and the Heroes "Background" chapter under Read): six rows, two cells each, links in the rows still work. Convert just those pages with the site's own markdown extensions if you want to avoid a full `mkdocs build`.
4. Whether the CHANGELOG bullet is true, clear to a site reader, and in the style of its neighbors.
5. Commit messages: subjects end in `(SC-803)`, the superproject subject names the right steel-etl sha, and there is no co-author trailer or AI attribution.
6. Gates at the tip: `go build ./...`, `go vet ./...`, `go test -count=1 ./...`, `steel-etl validate --scc-stable`.

Leave all trees clean, using the restore commands in the implementer brief. Do not push, land or deploy.

## Return

Write `L/sc803-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If the write is blocked, return the report inline. Give findings by severity with file:line, the failure each one causes, and the fix. Say so plainly if there are none.

Your final text goes to the ticket-owner, not to a person: verdict (pass, or fix needed), findings, gate results, shas reviewed, artifact paths. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
