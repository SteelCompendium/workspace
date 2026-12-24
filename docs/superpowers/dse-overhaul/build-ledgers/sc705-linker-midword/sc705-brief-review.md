# SC-705 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc705-linker-midword (branch sc705-linker-midword).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc705-linker-midword.
You did not write this code. Do not edit or commit anything in W. Never call the tracker.

## Read
LEDGER/decisions.md (rulings R1 to R8 are the spec), LEDGER/sc705-brief-r1.md (task, gates, footguns; the footguns apply
to you), the diff `git -C W/steel-etl diff origin/main...HEAD` and `git -C W diff origin/main...HEAD`. Read
LEDGER/sc705-impl-r1-report.md only after you have formed your own view of the diff.

## Execute and probe, do not just read
1. Content: with your own script (not the implementer's), strip links from the old and new book sources and show the text
   is byte-identical. List every link removed, retargeted or re-bounded, and read each in its sentence. Is every kept link
   a game-term use and every removed one ordinary English (R3, R5)? Did any target code change? It should not.
2. Own scan of all four books for links that start or end mid-word, including non-ASCII letters, digits, link text with
   nested emphasis or brackets, links in tables and blockquotes. Compare with what the lint reports.
3. Lint: try to break it. False negatives (each bad shape; several on one line; bad link beside a good one) and false
   positives (possessives, hyphens, dashes, emphasis, adjacent links, footnote-like brackets, comments, code spans, images).
   Check the line numbers. Revert one content fix and confirm gen and validate warn and still exit as before.
4. Output: do your own gen + site at origin/main and at HEAD (git worktree or clone at an absolute path in your scratch
   folder) and diff. Anything other than a re-bounded or removed link is a finding. Check that power roll tiers and
   potency fields still parse the same for abilities that had `WEAK[, prone]`, in json, yaml and md-dse.
5. scripts/link_apply.py: run it on a COPY of the book (never on W) with patterns that would hit mid-word, e.g. `(ranged)`
   on "arranged" and on text already inside an `scc.v1:` link.
6. Gates: `go build`, `go vet`, `gofmt -l`, `go test ./...`. Commit messages carry no AI attribution. W is clean.
7. Docs: is the linking-guide rule clear and consistent with the rest of the guide? Is the CHANGELOG bullet true and
   plain? Is the scc-log entry accurate (check its counts)?

Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc705-review-r1/.

## Return
Findings by severity (critical/high/medium/low) with file:line, a failure scenario and a prescribed fix, then a verdict:
LAND or FIX FIRST. Write to LEDGER/sc705-review-r1-report.md, opening with a summary of at most 10 lines; if the write is
blocked, return it inline. Your final text goes to the ticket-owner, not a human: raw facts only.
