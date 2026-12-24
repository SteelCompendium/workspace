# SC-765 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc765-rival-malice-card (your worktree; every submodule is on branch
`sc765-rival-malice-card`). LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc765-rival-malice-card.

## Goal
The Rivals page (Browse > Monsters > Rivals) must show a card for "Rival Malice (Level 1+ Malice Features)". Today that page's
listing drops every file that sits directly in the group's own folder, because the group has echelon folders.

## Context
1. Read LEDGER/sc765-decisions.md first: its findings and rulings R1 to R4 are the spec. Then W/AGENTS.md, W/steel-etl/AGENTS.md
   and the `buildMonsterGroupContent` paragraph of W/steel-etl/docs/site-builder.md.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main d677241, workspace origin/main bcd7645b. Fetch both first (`git -C W/steel-etl fetch origin`,
   `git -C W fetch origin`). If main moved, rebase and say so. Another branch, sc345-search-echelon-lore, changes the same
   function and may land while you work; its worktree is /home/scott/code/steelCompendium/worktrees/sc345-search-echelon-lore
   (read only, change nothing there).
4. All writes stay under W, LEDGER and your scratch folder. The changelog is W/CHANGELOG.md, NEVER the one under
   /home/scott/code/steelCompendium/workspace/.
5. Out of scope: the Rival Summoner's minions missing from the echelon sections (SC-766).

## Task
1. BEFORE build, from W/steel-etl as W/justfile does: `gen --config pipeline.yaml --all`, then
   `site --config ../v2/site.yaml`. Copy W/v2/docs and W/data aside for diffing.
2. Fix `buildMonsterGroupContent` in W/steel-etl/internal/site/bestiary_cards.go per R1 and R2. Update its doc comment if it
   no longer tells the truth. Keep the change minimal.
3. Test in bestiary_cards_test.go: a group with echelon folders plus its own Malice featureblock, statblock and non-echelon
   subfolder shows each of them once, with the right href, before the first `## Nth Echelon`. Show that it fails on the old code.
4. AFTER build, diff against BEFORE. Expected: W/data unchanged (apart from known timestamps), and in v2/docs exactly one file
   changed, Browse/monster/rival/index.md, by one added card block. Explain any other difference. Put the diff in
   LEDGER/sc765-rival-index.diff. Check that the card's href resolves to an existing page.
5. Compatibility: in a scratch clone or scratch worktree you create, merge or rebase your steel-etl commit onto the current
   tip of sc345-search-echelon-lore, run `go test ./...`, build the site and check the Rivals page: group text, then the
   Malice card, then `## 1st Echelon`, its prose, its cards. Report any conflict and its resolution.
6. Docs in W: one bullet at the top of `## Unreleased` in CHANGELOG.md, plain words, what a reader sees, ending `(SC-765)`; and
   a sentence in the site-builder.md paragraph above.
7. Screenshot: `mkdocs build` in W/v2 (about 4 to 5 minutes), serve W's own build on a free port, confirm the page is yours, and
   shoot the Rivals page at 1400px wide, light scheme, scrolled so the Malice card and the start of "1st Echelon" are both
   visible. Save as LEDGER/sc765-rivals-after.png. Stop your server by its PID.

## Commits
In W/steel-etl one commit `fix(site): … (SC-765)` with code, test and site-builder.md. In the superproject one commit with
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
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc765-impl-r1/ with uniquely named files. The
  scratchpad is shared and pre-populated. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call (timeout up to 600000 ms) with output redirected to a file. No background
  gates, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc765-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, diff summary, absolute
paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately. Keep the BEFORE and AFTER output copies.
