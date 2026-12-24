# SC-394 round 1 brief: independent reviewer

## Context
- Ledger (read first): /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc394-companion-table-parse/decisions.md
- Implementer brief and report: sc394-r1-brief.md and sc394-r1-report.md in the same dir. Treat the report as claims to check.
- Worktree W = /home/scott/code/steelCompendium/worktrees/sc394-companion-table-parse. Review `git -C W/steel-etl diff origin/main..HEAD`
  and the superproject commit(s) on the branch.
- You are read-only on W's tracked files: probe in your own copy (`git clone W/steel-etl <your scratch>/etl`, never re-pointed), and leave W clean.
- Never touch the tracker (Linear).

## Ask (verbatim from the ticket)
> Ask: drop the table parser in favour of the frontmatter-driven island, with a before/after site diff proving `Browse/monster/companion/beastheart/**` is unchanged.

## Execute and probe, do not only read
1. Rebuild the proof yourself: site output from origin/main, from commit 1, and from commit 2, all against the same generated data
   (W/data, or run gen yourself). Do not reuse the implementer's trees. Expected: base vs commit 1 = zero differing files across ALL of
   v2/docs; commit 1 vs commit 2 = mini-header text only. Check that the comparison is not vacuous: companion pages exist in the output (14 species),
   and the output really was rebuilt each time. Point the config's docs_dir at your scratch, or restore W/v2 afterwards as in the implementer brief.
2. Is the table parse really gone? Change a stat in one md-linked companion page's body table and rebuild: the card must not change. Change it in the
   frontmatter: the card must. Look for any remaining dependence on table structure.
3. Attack the link helper: overlapping link texts, link text with regex metacharacters, the same text twice, a value already containing a link, a
   skill whose name is part of another word, a body with no links, no skills, several skills. Which can happen with the real 14 species, and which
   could happen if a book adds a companion?
4. Mutation-test the new tests: break each new behaviour and confirm a test goes red.
5. Mini header: check the fix does not change any other statblock family (monsters, retainers, summoner), and that no raw `](` is left there.
6. `go vet`, `go test ./...` (0 failures), gofmt on touched files. Docs and comments true after the change; no dead code left; commit messages
   have no AI attribution; no generated output committed; no v2 source change.

Site config is ONLY v2/site.yaml (never `site` with pipeline.yaml: it can wipe the tree).

## Footguns
- go/just are not on PATH: `devbox run -c W -- bash <script file>`; devbox eats exit codes, so record them inside the script. Do not pipe a gate into tail.
- `git -C <absolute path>` for every git command, never `cd X; git ...`.
- Private scratch only: /tmp/claude-1000/s/281410877227/scratchpad/sc394-review-r1/ with uniquely named files.
- No `rm` with a variable or glob; never pkill/killall by pattern.
- Every gate is one blocking foreground call, output redirected to a file. No background jobs, no Monitor, no wait-loop on a scratch file.
- Never push, never `just deploy*` / `wt-finish` / `wt-rm`.
- If the report-file write is blocked, return the report inline.
- You cannot SendMessage me; `to: "main"` reaches the dispatcher. For input, end with STATUS: NEEDS_CONTEXT. Any stray message starts with `SC-394:`.

## Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc394-companion-table-parse/sc394-r1-review.md, opening with an executive summary of at most
10 lines: verdict (LAND / FIX), counts by severity. Findings by severity with file:line, failure scenario, prescribed fix.
Your final text goes to the ticket-owner, not a human: raw facts plus the path of every evidence file.
