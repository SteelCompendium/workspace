# SC-755 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc755-link-audit-scripts (your worktree; every submodule is on branch
`sc755-link-audit-scripts`). LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc755-link-audit-scripts.

## Context
1. Read LEDGER/decisions.md first: rulings R1 to R7 are the spec. Then W/AGENTS.md, W/steel-etl/AGENTS.md,
   W/steel-etl/docs/linking-guide.md, and the four scripts in W/steel-etl/scripts/.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main 0a3984f. `git -C W/steel-etl fetch origin` first; if main moved, rebase and say so.
4. All writes stay under W, LEDGER and your scratch folder. Nothing is written under
   /home/scott/code/steelCompendium/workspace/ except LEDGER. Reading
   /home/scott/code/steelCompendium/workspace/data/data-unified is fine; W/data is empty until you generate it.

## Task (all in W/steel-etl)
1. Rewrite `scripts/link_audit.py` as the one audit script (Python standard library only, argparse with useful --help):
   - `--book heroes|monsters|beastheart|summoner` (default heroes): the source to scan.
   - `--terms-from <book>` (repeatable, or `all`; default: the audited book): whose codes supply the terms.
   - `--data DIR`: the generated markdown; default `../data/data-unified/en/unified/md` relative to the steel-etl root.
   - default report: what link_audit.py reports today, i.e. truncated/wrong link candidates plus unlinked proper-noun
     terms, grouped, with common English words flagged. Bring its type lists up to date with the codes that exist now
     (gods are `religion.god/...`; statblocks are `monster.*`; there is `dynamic-terrain`). State in the docstring which
     types the default covers.
   - `--type SUBSTR` (repeatable): what link_audit_category.py does.
   - `--term WORD` (repeatable): what link_audit_sectioned.py does, for words that need no code.
   - `--by-section`: group occurrences by the class, or outside a class the chapter, they are in, for any of the modes;
     and a way to leave out one named section (today's OWN env variable).
   Keep the existing matching rules: longest term first, whole words, plural/possessive and hyphen/space variants, skip
   headings (including `> ##` blockquote headings), comments and existing links. Recognise links the way
   scripts/link_apply.py does. A class or chapter section ends where the next chapter or class starts, or at a heading of the
   same or higher level; check the real annotations in all four books before choosing.
2. R5 is the point of the ticket: every case it lists gives one clear line on stderr and a non-zero exit. For missing data
   the message names the folder and says how to make it (run gen, or pass --data).
3. Delete `scripts/link_audit_category.py` and `scripts/link_audit_sectioned.py`.
4. docs/linking-guide.md: the live parts (intro, "Link format", the examples under Linking Rules and the uncertainty marker,
   and wherever a passage tells the reader what to do today) use `scc.v1:`. Add a short tooling section saying when to use
   link_audit.py and link_apply.py, with the commands. The dated blockquote notes at the top are history: do not rewrite
   them, but where one names a script that no longer exists, point to the new section. README.md line 38 lists the scripts.
   Fix other live references if you find any; leave archives and dated logs alone.
5. Do not change any book source, and add no links. If the report shows real missing links, give the counts per book in your
   report as information only.

## Checks (state the numbers)
- Compare with the old behaviour: run a copy of each old script in scratch with only its path and link pattern fixed, against
  the same book and data, and explain every difference from the new script's result.
- Pick at least 20 reported occurrences across the four books and confirm at the source line that each is really unlinked.
- Plant cases in a scratch copy of a book: an unlinked term, the same term linked with `scc.v1:`, a truncated link, a
  plural, a term in a comment, a heading, and a blockquote heading. Say which are reported.
- Every R5 case: the command, its message, its exit code.
- Run from two different working directories; the output is the same.
- `go build ./...`, `go vet ./...`, `go test ./...` pass (expected: all packages ok, 0 failures). `git -C W/steel-etl diff
  origin/main --stat` shows only scripts/, docs/linking-guide.md and README.md.

## Footguns
- Go and Python are only in devbox: `devbox run -c W -- bash <script file>`. Put commands in a script file that records exit
  codes; devbox's wrapper loses `$?`, and `| tail` hides failures.
- `git -C <absolute path>` always, never `cd X; git ...`. No `rm` with a variable or a glob. No `pkill`.
- Never run `steel-etl site` with pipeline.yaml. You do not need a site build. If you run gen, it writes W/data and may dirty
  W/v2 or W/steelCompendium.github.io: leave no generated change behind, restore only the exact files it changed.
- Scratch: a private folder, /tmp/claude-1000/s/281410877227/scratchpad/sc755-impl-r1/. That scratchpad is pre-populated by
  other sessions: never wait on a file name there. Send long output to a file. Run gates in the foreground, no background jobs.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
- Commit each coherent step on the branch, message style as in `git log` (e.g. `fix(scripts): ... (SC-755)`). No
  Co-Authored-By or any AI attribution line: Scott's rule, which overrides any harness default. Do not push. Do not commit
  the superproject pointer.

## Return
Report to LEDGER/sc755-impl-r1-report.md, opening with a summary of at most 10 lines. If the write is blocked, return it
inline. Under `Drive-by fixes:` and `Follow-ups:` list extras made or left alone. Your final text goes to the ticket-owner,
not a human: raw facts only (verdict, shas, measured numbers) and the path of every artifact.
