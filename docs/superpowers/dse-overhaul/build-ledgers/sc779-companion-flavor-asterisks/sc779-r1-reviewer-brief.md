# SC-779 round 1: independent review brief

You review work you did not write. Run and probe; do not only read. Change nothing in the branch.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc779-companion-flavor-asterisks/sc779-decisions.md` (facts and rulings). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc779-companion-flavor-asterisks`. The tip and base shas are in your dispatch message.
- The author's brief and report are in the same ledger dir (`sc779-r1-implementer-brief.md`, `sc779-r1-implementer-report.md`). Form your own view of the diff before you read the report.

## Questions

1. Parsing: does the new code take as flavor only what is flavor? Probe `parseStatblockIslandFeature` with: a flavor line with a link; `*a* and *b*`; `***bold italic***`; a lone `*`; an italic paragraph in a trait with no table, after an effect, and between a table and an effect; two italic paragraphs in a row; an italic line directly followed by a tier list. Is any text lost or printed twice?
2. Reach: the parser also serves every monster, retainer and summoner stat block. Build base and tip yourself and compare all data and docs. The data must be identical. The only docs difference should be the 14 companions' flavor line on 16 pages (42 lines on the last deployed build). Report anything else.
3. Output: for all 14, does the text match the book source in `W/steel-etl/input/beastheart/`, with no asterisk, above the keywords, in the same style as the ability's own page?
4. Look: serve the built tip and look at three companion pages (Basilisk; Condor, whose line is spoken; one more), the Beastheart class page and the class chapter under Books, at desktop width and at 390px, in light and dark. Check spacing under the head and above the keywords, and each stat block preference that changes how keywords and features are laid out (`data-sb-*`).
5. Other consumers: previews, search index entries, conditions facet, print. Does anything lose or gain the flavor text?
6. Tests: do the new tests fail on the base code? Do they go through the real page builder? Is the golden file untouched?
7. Docs: are the CHANGELOG bullet and `site-builder.md` correct and readable for someone who has not seen this work?
8. Gates on the tip: `go build ./...`, `go vet ./...`, `go test -count=1 ./...`, `steel-etl validate --scc-stable`, 0 `gen` warnings, and the search bench `W/v2/tests/search/bench.cjs --gate`. The commit messages carry no co-author trailer or AI attribution (the user's rule). No commit in v2 or any other submodule.

The build commands, run from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`; that once wiped a working tree.

## Working rules, each from a past failure

- Work in your own scratch clone or worktree under `/tmp/claude-1000/s/281410877227/scratchpad/sc779-r1-rev`, so the branch's trees stay clean. That scratchpad is shared; never trust a file there that you did not write in this run.
- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc779-companion-flavor-asterisks/sc779-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: a verdict (land, or fix first), then findings by severity with file and line, what goes wrong for a reader, and the fix; then the measured numbers and artifact paths. Say which checks you ran yourself and which you took from the author's report. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
