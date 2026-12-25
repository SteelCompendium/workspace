# SC-781 round 1: independent review brief

You review work you did not write. Run and probe; do not only read. Change nothing in the branch.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc781-implement-keyword-raw-link/sc781-decisions.md` (facts and rulings). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc781-implement-keyword-raw-link`. The tip and base shas are in your dispatch message.
- The author's brief and report are in the same ledger dir (`sc781-r1-implementer-brief.md`, `sc781-r1-implementer-report.md`). Form your own view of the diff before you read the report.

## Questions

1. The change: does `tagsBlock` now show plain text for every tag its three callers can pass (class characteristics, treasure keywords, culture fields)? Can `stripMD` remove something that belongs to a tag, for any value in the real corpus? Check every value that reaches it.
2. Output: build base and tip yourself and compare data and docs in full. The data must be identical. The owner expects five tags changed on `Browse/treasure/leveled/implement/index.md` and nothing else.
3. Site: after `mkdocs build` on the tip, look at the implement list page, and at one class, one culture and two other treasure list pages. Then run your own scan, written without looking at the author's, for Markdown link text (`](`) in what a reader sees, in `title`, `alt`, `data-` and `aria-` attributes, and in `search_index.json`. Compare with the author's list and say what differs.
4. Tests: do the new tests fail on the base code? Do they cover the real index path, not only the helper?
5. Is the CHANGELOG bullet correct and readable for someone who has not seen this work? Is the count right?
6. Gates on the tip: `go build ./...`, `go vet ./...`, `go test -count=1 ./...`, `steel-etl validate --scc-stable` (3,110 codes), 0 `gen` warnings, and the search bench `W/v2/tests/search/bench.cjs --gate` (#1 >= 95%). The commit messages carry no co-author trailer or AI attribution (the user's rule). No commit in v2 or any other submodule.

The build commands, run from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`; that once wiped a working tree.

## Working rules, each from a past failure

- Work in your own scratch clone or worktree under `/tmp/claude-1000/s/281410877227/scratchpad/sc781-r1-rev`, so the branch's trees stay clean. That scratchpad is shared; never trust a file there that you did not write in this run.
- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc781-implement-keyword-raw-link/sc781-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: a verdict (land, or fix first), then findings by severity with file and line, what goes wrong for a reader, and the fix; then the measured numbers and artifact paths. Say which checks you ran yourself and which you took from the author's report. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
