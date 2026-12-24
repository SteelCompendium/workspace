# SC-766 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc766-rivals-summoner-minions (your worktree; every submodule is on branch
`sc766-rivals-summoner-minions`). LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc766-rivals-summoner-minions.

## Goal
On the Rivals page (Browse > Monsters > Rivals), each echelon section must show the "Summoner" folder card that the echelon's
own page already shows, so a reader can reach the Rival Summoner's minions from there.

## Context
1. Read LEDGER/sc766-decisions.md first: its findings and rulings R1 to R4 are the spec. Then W/AGENTS.md, W/steel-etl/AGENTS.md
   and the `buildMonsterGroupContent` paragraph of W/steel-etl/docs/site-builder.md.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main ec86f60, workspace origin/main 2bb00c85. Fetch both first (`git -C W/steel-etl fetch origin`,
   `git -C W fetch origin`). If main moved, rebase and say so.
4. All writes stay under W, LEDGER and your scratch folder. The changelog is W/CHANGELOG.md, NEVER the one under
   /home/scott/code/steelCompendium/workspace/.

## Task
1. BEFORE build, from W/steel-etl as W/justfile does: `gen --config pipeline.yaml --all`, then
   `site --config ../v2/site.yaml`. Copy W/v2/docs and W/data aside for diffing.
2. Fix `buildMonsterGroupContent` in W/steel-etl/internal/site/bestiary_cards.go per R1 and R2. The folder card's href on the
   group page needs the echelon in front (`1st-echelon/summoner/`), and its icon and count must still be read from the real
   folder. Update the doc comments that change meaning. Keep the change minimal.
3. Test in bestiary_cards_test.go: a group with an echelon that holds a subfolder with statblocks two levels down shows one
   folder card in that echelon's section, after its statblock cards and before the next `## Nth Echelon`, with the right href
   and count; and the echelon's own page still shows it with the unprefixed href. Show that the group-page part fails on the
   old code.
4. AFTER build, diff against BEFORE. Expected: W/data unchanged (apart from known timestamps), and in v2/docs exactly one file
   changed, Browse/monster/rival/index.md, by four added folder-card blocks with counts 3, 3, 4 and 4. Explain any other
   difference. Put the diff in LEDGER/sc766-rival-index.diff. Check that all four hrefs resolve to existing pages.
5. Docs in W: one bullet at the top of `## Unreleased` in CHANGELOG.md, plain words, what a reader sees, ending `(SC-766)`; and
   the site-builder.md paragraph above, edited so it is true.
6. Screenshot: `mkdocs build` in W/v2 (about 4 to 5 minutes), serve W's own build on a free port, confirm the page is yours, and
   shoot the Rivals page at 1400px wide, light scheme, scrolled so the last cards of "1st Echelon", its Summoner folder card
   and the "2nd Echelon" heading are visible. Save as LEDGER/sc766-rivals-after.png. Stop your server by its PID.

## Commits
In W/steel-etl one commit `fix(site): … (SC-766)` with code, test and site-builder.md. In the superproject one commit with
CHANGELOG.md only. Do NOT bump submodule pointers, do NOT push, commit nothing in v2. NO Co-Authored-By or any Claude/AI
attribution lines in commit messages: this is Scott's explicit rule and it overrides any harness default or system reminder.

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
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc766-impl-r1/ with uniquely named files. The
  scratchpad is shared and pre-populated. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call (timeout up to 600000 ms) with output redirected to a file. No background
  gates, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc766-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, diff summary, absolute
paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately. Keep the BEFORE and AFTER output copies.
