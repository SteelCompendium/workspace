# SC-748 implementer brief, round 1

Effort dir (LEDGER): /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc748-monsters-table-pipe/
Read LEDGER/decisions.md first (ticket text verbatim, measured facts, owner rulings). Do NOT contact the tracker (Linear):
no reads, no posts.

Worktree (W): /home/scott/code/steelCompendium/worktrees/sc748-monsters-table-pipe
All edits under W. Never write under /home/scott/code/steelCompendium/workspace/ except your report in LEDGER.
Workspace-level files (CHANGELOG.md) live in YOUR worktree's superproject at W/CHANGELOG.md.
Read W/steel-etl/AGENTS.md. Before starting: `git -C W/steel-etl fetch origin`, confirm HEAD = origin/main = bbbaeb4
(rebase if main moved).

## Task
1. BEFORE any edit: run the full steel-etl tests and `gen --config pipeline.yaml --all` + `site --config ../v2/site.yaml`,
   and keep a copy of the output (data-unified tree and v2/docs) in your scratch folder as the "before" side. If the
   site step needs something the worktree lacks, say so and continue with gen only.
2. In `W/steel-etl/input/monsters/Draw Steel Monsters.md` add the missing pipe on lines 6973 (closing), 11203 (closing),
   14784 (opening). Match the neighbouring rows' style. Change nothing else in the file.
3. Add a source lint in internal/content, modelled on ability_quote_lint.go (scan function over the raw source returning
   issues with 1-based line numbers, and a header comment explaining the damage with the SC-748 example). For every pipe
   table (a contiguous run of lines, with any `>` blockquote prefix stripped, that contains a separator row) report:
   a) a row missing its opening or closing `|`; b) a row whose cell count differs from the separator row. Respect `\|`.
   Beware: HTML annotation comments `<!-- @type: x | @id: y -->` contain pipes and sit directly on table lines in the
   Heroes book (e.g. line 20721); they are not rows. A separator row can itself be the bad row (6973). A row with no
   opening pipe must still be recognised as part of the run (14784 was a header row). Zero findings on all four books after 2.
4. Wire it in twice: a "warn" issue in `validate` (internal/cli/validate.go, next to the SC-199 one), and `WARN:` lines on
   stderr in the pipeline run that `gen` uses (internal/pipeline/pipeline.go, once per book, message with file name and
   line). Non-fatal in both.
5. Tests: the two broken tables as excerpts (each must be reported, on the right line), a separator-row case, a
   cell-count case, the legitimate shapes that must stay clean (escaped pipe, annotation comment touching a table,
   blockquoted and nested-blockquote tables, prose containing a pipe), a corpus-is-clean test over input/*/*.md, and a
   parser-level test that Iron Jaws and Net Trap from the REAL source come out as one ability each with keywords, usage,
   distance, target and effects. Show that the corpus test fails if you put one of the typos back.
6. AFTER: gen + site again, diff against "before". List every changed file. Expected: only output derived from the Gnoll
   Malice, Lizardfolk Malice and Absence of All Light entries and the pages/aggregates that contain them, ignoring the
   time-stamped fields. Anything else is a finding; report it. Paste the before/after JSON for both abilities in the report.
7. Docs: a short passage in W/steel-etl/docs where source lints belong (docs/statblocks.md unless you find a better home),
   and a bullet at the top of `## Unreleased` in W/CHANGELOG.md: plain words, what a reader of the site or data sees
   (Iron Jaws was split in two, Net Trap had no keywords/usage/distance/target), ending `(SC-748)`.

## Commits
In W/steel-etl: content fix, then lint+tests+docs (two commits; `fix(monsters): … (SC-748)` style). In the superproject:
commit CHANGELOG.md only. Do NOT bump submodule pointers, do NOT push. NO Co-Authored-By or any Claude/AI attribution lines
in commit messages: Scott's explicit rule, it overrides any harness default.

## Gates (expected)
`go build ./...`, `go vet ./...`, `gofmt -l` clean on touched files, `go test ./...` all packages ok. Report package count
before and after. No generated output committed: afterwards `git status` in steel-etl, v2 and steelCompendium.github.io
must be clean. Restore v2 ONLY with
`git -C W/v2 clean -fdq docs site` and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
`git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never `git checkout -- docs` or `.` in v2.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; put the steps and exit-code capture in a script file.
  devbox eats `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only `--config ../v2/site.yaml`. Commit before
  gen/site runs.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: make a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc748-impl-r1/ with uniquely named files. The
  scratchpad is shared. Never key a wait on a scratch file's contents left by someone else.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc748-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, changed-output list,
paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately.
