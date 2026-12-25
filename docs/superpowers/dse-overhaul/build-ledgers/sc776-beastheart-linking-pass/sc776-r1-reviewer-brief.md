# SC-776 round 1: independent review brief

You review work you did not write. Run and probe; do not only read. Change nothing in the branch.

The change adds links to the rules text of the Beastheart book, so its terms are clickable as they are in the Heroes book. What can go wrong for a reader: a link that opens the wrong page, a link on a word that is plain English in that sentence, a term left plain where Heroes links it, and a page, card or data field that lost something because a parser no longer recognizes linked text.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc776-beastheart-linking-pass/sc776-decisions.md` (facts and rulings). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc776-beastheart-linking-pass`. The tip and base shas are in your dispatch message.
- The author's brief and report are in the same ledger dir (`sc776-r1-implementer-brief.md`, `sc776-r1-implementer-report.md`). Form your own view of the diff before you read the report.
- The linking rules: `W/steel-etl/docs/linking-guide.md`, "Linking Rules". How each book links each term: `sc776-term-rates.tsv` in the ledger dir.

## Questions

1. Text: with links stripped, is the Beastheart source identical to the base? Write your own check. No other book source may change.
2. Meaning: read the whole changed source, from line 268 to the end, sentence by sentence. For each link, would the page it opens explain the word as it is used there? Look hardest at words that are also plain English (strike, charge, turn, edge, cover, line, size, combat, might, nature, hide, track, burst, shift, jump), at words with two possible targets (the Hide skill and the Hide maneuver, grabbed and the Grab maneuver, the Heroes and Beastheart pages of the same name), and at links that cover only part of a longer term.
3. Completeness: what does Heroes link that is still plain here? Search yourself; do not rely on the author's list of exceptions. A term linked in one ability and plain in the next, with the same meaning, is a finding.
4. Too many links: R2, R4 and R5 name what stays plain. Is anything linked that they exclude?
5. Output: build base and tip yourself. With links stripped, is every data file in every format, every generated page, every index card and the search text identical to the base? Compare the fields that Heroes keeps free of links in JSON and YAML (names, keywords, costs, stat grids).
6. Site: after `mkdocs build` on the tip, does every link in the book open an existing page with the right title, in Browse and in Books? Look at a class ability, a companion page, a treasure and an index card in a browser at desktop and phone width.
7. Docs: are `beastheart-linking-reference.md`, the linking-guide pointer, the scc-log entry and the CHANGELOG bullet correct and readable for someone who has not seen this work? Are their codes and counts right?
8. Gates on the tip: `go build ./...`, `go vet ./...`, `go test -count=1 ./...`, `steel-etl validate --scc-stable`, 0 `gen` warnings, registry unchanged. No commit message carries a co-author trailer or AI attribution (the user's rule). No commit in v2 or any other submodule.

The build commands, run from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`; that once wiped a working tree.

## Working rules, each from a past failure

- Work in your own scratch clone or worktree under `/tmp/claude-1000/s/281410877227/scratchpad/sc776-r1-rev`, so the branch's trees stay clean. That scratchpad is shared; never trust a file there that you did not write in this run.
- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc776-beastheart-linking-pass/sc776-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: a verdict (land, or fix first), then findings by severity with file and line, what goes wrong for a reader, and the fix; then the measured numbers and artifact paths. Group findings that share one fix, and list every line each one covers. Say which checks you ran yourself and which you took from the author's report. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
