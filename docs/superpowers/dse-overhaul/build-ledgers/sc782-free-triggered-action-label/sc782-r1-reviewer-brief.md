# SC-782 round 1: reviewer brief

You are the independent reviewer of a small change you did not write. Decide whether it is ready to land, by running it as well as reading it.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc782-free-triggered-action-label`. Read `L/sc782-decisions.md` first: the goal, the facts and the owner's rulings R1 to R5. It replaces the ticket; workers never call the tracker, to read or to post. `L/sc782-r1-implementer-report.md` is the author's account: treat it as claims to check. Its output comparison and screenshots were made on the earlier base ad20ef7 (R7), so your own builds are the only comparison on the final base.
- W is `/home/scott/code/steelCompendium/worktrees/sc782-free-triggered-action-label`. Review steel-etl `88c43e9..HEAD` (`W/steel-etl`), the superproject `100b0db4..HEAD` (`W`), and `L/sc782-v2.patch` against `W/v2`. If the ledger's Progress section names newer bases, use those.
- Leave W as you found it: no edits, no commits, and clean trees when you finish. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.

## What to find out

1. Does every ability's list card now name the same action type as the ability's own page? Build the site yourself at the base and at the tip, and compare by script over all abilities. Compare both with the action type in the book source, which is the authority.
2. Did anything else change? Diff the two builds, data files and site pages, and explain every difference. The filter group, accent color and glyph must not move (R1).
3. Does the Search & Filter script do the right thing in all four combinations of old and new JSON with old and new script (R3)? Does the Action filter still select what it selected before (R4)? Is the label escaped?
4. Is there another place on the site that shows an ability's action type and still loses "free"? The owner believes stat blocks print the book's own text and are fine; check that, along with search results, kit and treasure cards, the Books pages and trait cards that grant an ability.
5. Do the tests fail when the fix is taken out? Is any of them unable to fail?
6. Is the CHANGELOG bullet true for a reader of the site while the v2 patch is not applied (R5)? Are the comments and docs right?
7. Look at the author's screenshots in L. Does the longer label fit, on desktop and at 390 px?

Report anything else you find wrong. If a fault is older than this change, say so and show it at the base.

## Builds and gates

From `W/steel-etl`: `steel-etl gen --config pipeline.yaml --all`, then `steel-etl site --config ../v2/site.yaml`. `--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree. For the base, use your own clone or git worktree at an absolute path in your scratch folder. `mkdocs build` is needed only if a finding depends on built HTML.

Gates: `go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`, and `W/v2/tests/*.test.js` with the patch applied.

Commit messages must have no co-author trailer and no AI attribution (the user's rule). Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. If you applied the patch in W, reverse it with `git apply -R`. Never check out all of `v2/docs`.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc782-r1-review`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc782-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline. Your final text goes to the ticket-owner, not to a person: the verdict (land, or fix first), then each finding with severity, file:line, the case where it goes wrong and the fix you would make, then what you ran with its numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
