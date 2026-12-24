# SC-775 round 1: independent review brief

You review work you did not write. Run and probe; do not only read. Change nothing in the branch.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc775-beastheart-summoner-links/sc775-decisions.md` (facts and rulings). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc775-beastheart-summoner-links`. The tip and base shas are in your dispatch message.
- The author's brief and report are in the same ledger dir (`sc775-r1-implementer-brief.md`, `sc775-r1-implementer-report.md`). Form your own view of the diff before you read the report.
- The linking rules: `W/steel-etl/docs/linking-guide.md`, "Linking Rules".

## Questions

1. Text: with links stripped, are both changed book sources identical to the base? Write your own check.
2. Targets: does every added link open the page that explains the words it is on? Compare the label links with the Heroes source.
3. Completeness: what do R1 to R5 cover that is still plain? Search both books yourself for the labels, for names of other books and their chapters or sections, and for Heroes class and ability names. The rest of the Beastheart text is out of scope (SC-776), and so is splitting line 2476 (SC-342).
4. Output: build base and tip yourself and compare the data in every format, and the docs. Does any difference go beyond the added links? Check the project fields of the treasures, Precious Collar (Beastheart 2476) in particular, and the treasure cards on the site.
5. Site: after `mkdocs build` on the tip, do the added links open existing pages with the right titles, in Browse and in Books? The Perks and Kits links must open the Heroes chapters.
6. Docs: are the scc-log entry and the CHANGELOG bullet correct and readable for someone who has not seen this work? Are their counts right?
7. Gates on the tip: `go build ./...`, `go vet ./...`, `go test -count=1 ./...`, `steel-etl validate --scc-stable`, 0 `gen` warnings, registry unchanged. The commit messages carry no co-author trailer or AI attribution (the user's rule). No commit in v2 or any other submodule.

The build commands, run from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`; that once wiped a working tree.

## Working rules, each from a past failure

- Work in your own scratch clone or worktree under `/tmp/claude-1000/s/281410877227/scratchpad/sc775-r1-rev`, so the branch's trees stay clean. That scratchpad is shared; never trust a file there that you did not write in this run.
- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc775-beastheart-summoner-links/sc775-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: a verdict (land, or fix first), then findings by severity with file and line, what goes wrong for a reader, and the fix; then the measured numbers and artifact paths. Say which checks you ran yourself and which you took from the author's report. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
