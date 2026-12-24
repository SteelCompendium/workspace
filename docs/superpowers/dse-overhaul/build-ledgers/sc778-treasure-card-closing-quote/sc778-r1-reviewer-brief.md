# SC-778 round 1: independent review brief

You review work you did not write. Run and probe; do not only read. Change nothing in the branch.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc778-treasure-card-closing-quote/sc778-decisions.md` (facts and rulings). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc778-treasure-card-closing-quote`. The tip and base shas are in your dispatch message.
- The author's brief and report are in the same ledger dir (`sc778-r1-implementer-brief.md`, `sc778-r1-implementer-report.md`). Form your own view of the diff before you read the report.

## Questions

1. Decoding: is every quoted value read as YAML reads it? Write a check that parses the frontmatter of every page of a full site build with a YAML library and compares each top-level string, and each list the code reads, with what the new helpers return. Try odd input too: an empty quoted string, one quote mark alone, a value with a colon or `#`, a quoted `[link](x)`, an inline list with commas inside items, a value that fails to decode.
2. Callers: does any caller depend on the old trimming? Look at comparisons, lookups, sorting, map keys, number parsing, and values written into HTML attributes, JSON, YAML or the search index. Is an `unquote()` left that strips marks belonging to the text, or one removed that was needed?
3. Names: do the five quoted ability names show exactly as on the base in headings, page titles, menus, cards, tables, search titles and `data-` attributes? Does any reader of `name` bypass the helper?
4. Output: build base and tip yourself and compare data and docs in full. The data must be identical. Does each changed docs line show text closer to the book source in `W/steel-etl/input/`? Report any that does not, and any quoted text that is still shown wrongly.
5. Site: after `mkdocs build` on both, does any link, anchor or search entry that worked on the base break, disappear or change title? Look at the Color Cloak cards and at three ability pages with a spoken flavor line in the built site.
6. Tests: do the new tests fail on the base code? Do they cover the real index path, not only the helper?
7. Docs: are the CHANGELOG bullet and `site-builder.md` correct and readable for someone who has not seen this work? Are the counts right?
8. Gates on the tip: `go build ./...`, `go vet ./...`, `go test -count=1 ./...`, `steel-etl validate --scc-stable`, 0 `gen` warnings, and the search bench `W/v2/tests/search/bench.cjs --gate`. The commit messages carry no co-author trailer or AI attribution (the user's rule). No commit in v2 or any other submodule.

The build commands, run from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`; that once wiped a working tree.

## Working rules, each from a past failure

- Work in your own scratch clone or worktree under `/tmp/claude-1000/s/281410877227/scratchpad/sc778-r1-rev`, so the branch's trees stay clean. That scratchpad is shared; never trust a file there that you did not write in this run.
- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc778-treasure-card-closing-quote/sc778-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: a verdict (land, or fix first), then findings by severity with file and line, what goes wrong for a reader, and the fix; then the measured numbers and artifact paths. Say which checks you ran yourself and which you took from the author's report. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
