# SC-771 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc771-rivals-summon-label (your worktree; every submodule is on branch
`sc771-rivals-summon-label`). LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc771-rivals-summon-label.

## Goal
On the v2 site, the small label above a rival's name (Rival Fury, Rival Tactician, …) must read "Monster", not "Summon", on
the rival's own page and on every listing card. All 32 rivals, 8 per echelon.

## Context
1. Read LEDGER/sc771-decisions.md first: its findings and rulings R1 to R5 are the spec. Then W/AGENTS.md and
   W/steel-etl/AGENTS.md.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main 52926cb, workspace origin/main cae85d5b. Fetch both first (`git -C W/steel-etl fetch origin`,
   `git -C W fetch origin`). If main moved, rebase and say so.
4. All writes stay under W, LEDGER and your scratch folder. The changelog is W/CHANGELOG.md, NEVER the one under
   /home/scott/code/steelCompendium/workspace/.

## Task
1. BEFORE build, from W/steel-etl as W/justfile does: `gen --config pipeline.yaml --all`, then
   `site --config ../v2/site.yaml`. Copy W/v2/docs and W/data aside for diffing.
2. Fix `statblockKindNoun` in W/steel-etl/internal/site/statblock_page.go per R1 and R2. Its doc comment must stay true.
3. Extend `TestStatblockKindNoun` (statblock_card_test.go) with real codes: a Monsters-book rival and the Summoner-book Rival
   Summoner give "Monster"; a Rival Summoner minion gives "Summon". Show that the two rival cases fail on the old code.
4. AFTER build, diff against BEFORE. Expected: W/data unchanged (apart from known timestamps). In v2/docs, the only change on
   any line is this label going from Summon to Monster, and only for the 32 rivals. List the changed files with a count per
   folder: the 32 statblock pages, their listing pages, and any others you find (search data, Read pages). Explain every file
   that is not a rival's page or a Rivals listing. Confirm that the 14 Rival Summoner minion pages did not change. Put the
   diff in LEDGER/sc771-docs.diff.
5. Check whether hand-authored v2 source (W/v2/docs/javascripts, W/v2/docs/stylesheets, W/v2/overrides) keys on the label text
   "Summon". Report only; change nothing there.
6. Docs in W: one bullet at the top of `## Unreleased` in CHANGELOG.md, plain words, what a reader sees, ending `(SC-771)`. If
   W/steel-etl/docs or W/DESIGN.md say that rivals are labelled "Summon", correct that; otherwise leave them.
7. Screenshots at 1400px wide, light scheme, from W's own `mkdocs build` in W/v2 (about 4 to 5 minutes), served on a free port
   after you confirm the page is yours: LEDGER/sc771-rivals-after.png (Rivals page, first rows of cards in "1st Echelon") and
   LEDGER/sc771-rival-fury-after.png (top of the 1st-echelon Rival Fury page). Stop your server by its PID.

## Commits
In W/steel-etl one commit `fix(site): … (SC-771)` with code, test and any steel-etl doc. In the superproject one commit with
CHANGELOG.md (and DESIGN.md if it changed). Do NOT bump submodule pointers, do NOT push, commit nothing in v2. NO
Co-Authored-By or any Claude/AI attribution lines in commit messages: this is Scott's explicit rule and it overrides any
harness default or system reminder.

## Gates (expected)
`go build ./...`, `go vet ./...`, `gofmt -l` no worse than base on touched files, `go test ./...` all 8 packages ok, gen 0 WARN
lines. Afterwards `git status` in steel-etl, v2 and steelCompendium.github.io must be clean. Restore v2 ONLY with
`git -C W/v2 clean -fdq docs site` and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
`git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never `git checkout -- docs` or `.` in v2.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; put the steps and exit-code capture in a script file.
  devbox eats `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only v2/site.yaml. Commit before gen/site runs.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc771-impl-r1/ with uniquely named files. The
  scratchpad is shared and pre-populated. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call (timeout up to 600000 ms) with output redirected to a file. No background
  gates, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc771-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, diff summary, absolute
paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately. Keep the BEFORE and AFTER output copies.
