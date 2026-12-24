# SC-755 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc755-link-audit-scripts (branch sc755-link-audit-scripts).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc755-link-audit-scripts.
You did not write this code. Do not edit or commit anything in W. Never call the tracker.

## Read
LEDGER/decisions.md (rulings R1 to R7 are the spec), LEDGER/sc755-brief-r1.md (task, checks, footguns; the footguns apply to
you), and the diff `git -C W/steel-etl diff origin/main...HEAD`. Read LEDGER/sc755-impl-r1-report.md only after you have
formed your own view.

## Execute and probe, do not just read
Generated data to read: /home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/md (pass it with --data).
1. False "nothing to link" is the bug being fixed. Try to make the script exit 0 with an empty or misleading report while it is
   broken: missing, empty or half-generated data; data without scc frontmatter; unknown book, type or section; a term that
   matches no name; a future link format (`scc.v2:`) or a book whose links it cannot read; an empty source file.
2. Missed terms: with your own independent scan, take a sample of names per type in each book and compare the unlinked
   occurrences with the script's. Look at names with apostrophes (straight and curly), hyphens, accents, digits,
   parentheses, a leading "The", and names under 4 letters; terms next to emphasis, in tables, blockquotes and statblocks.
3. False reports: text already inside a link, a link whose text has nested brackets or emphasis, comments (also over several
   lines), headings, code spans.
4. Sections: check --by-section at every class and chapter boundary in the four books, including text after the last class and
   before the first chapter.
5. Cross-book terms (heroes book, terms from monsters): is the output usable for SC-219, or mostly noise? State the numbers.
6. Did merging three scripts lose anything the old ones reported? Compare against the old scripts with only their paths and
   link pattern fixed (copies in your scratch folder).
7. Gates: `go build ./...`, `go vet ./...`, `go test ./...`; W is clean; only scripts/, docs/linking-guide.md and README.md
   changed; commit messages carry no AI attribution.
8. Docs: follow the guide's new tooling section literally, running each command. Is anything in the live text still wrong
   (`scc:` links, deleted scripts)? Were dated history notes left alone?

Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc755-review-r1/.

## Return
Findings by severity (critical/high/medium/low) with file:line, a failure scenario and a prescribed fix, then a verdict:
LAND or FIX FIRST. Write to LEDGER/sc755-review-r1-report.md, opening with a summary of at most 10 lines; if the write is
blocked, return it inline. Your final text goes to the ticket-owner, not a human: raw facts only. You cannot message me; if you
need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Update (2026-12-24, after round 1)
- Review steel-etl def08a2 (2977e15, 564c39e, def08a2) on base origin/main 941f3e9, which replaces the older base in the brief.
- scripts/test_link_audit.py is an accepted extra file: run it (`python3 -m unittest discover -s scripts`) and judge whether
  the tests would fail if the script broke (mutate the script in a scratch copy).
- The follow-ups in decisions.md are already ruled on; do not re-raise them.
- Run everything in the foreground. Do not end your turn waiting for a background job.
