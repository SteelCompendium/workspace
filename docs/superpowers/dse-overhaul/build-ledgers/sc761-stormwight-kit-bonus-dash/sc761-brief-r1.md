# SC-761 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc761-stormwight-kit-bonus-dash (your worktree; every submodule is on branch
`sc761-stormwight-kit-bonus-dash`).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc761-stormwight-kit-bonus-dash.

## Context
1. Read LEDGER/decisions.md first (findings and R1 to R7 are the spec), then W/AGENTS.md and W/steel-etl/AGENTS.md.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main 01c7be5, workspace origin/main 76e1d315. `git -C W/steel-etl fetch origin` and
   `git -C W fetch origin` first; if a main moved, rebase and say so.
4. All writes stay under W, LEDGER and your scratch folder. Workspace-level files (CHANGELOG.md, DESIGN.md) are the ones in W,
   NEVER under /home/scott/code/steelCompendium/workspace/. Verify paths before any write.

## Task
### 1. Parser (R2, R3, R4): W/steel-etl/internal/content/kit.go
- Bonus fields: also read the kit's direct child whose heading is "Kit Bonuses" when it is annotated.
- Equipment: own body, then own annotated "Equipment" child, then, if `section.Parent` is a `feature-group`, the "Equipment"
  feature under one of the group's shared (non-kit) children. Check that Parent is really set on the pipeline's sections.
- result.Body does not change.
- `equipment_text` of the shared feature contains a link (`[strikes](scc…)`). See how the other kits' equipment_text and the
  flavor field carry links in frontmatter, JSON and YAML and on the site, and follow the convention for equipment_text. No raw
  `scc.v1:` text or dead link may show on the site page or tile.

Expected values: Boren +9 per echelon Stamina, +2 Stability, +0/+0/+4 melee damage. Corven and Raden +3 per echelon, +3 Speed,
+2/+2/+2 melee, +1 Disengage. Vuken +9 per echelon, +2 Speed, +2/+2/+2 melee, +1 Disengage. Everything else stays absent.

### 2. Site (R5, R6): W/steel-etl/internal/site/kit_page.go
- kitSignatureMarker picks the heading whose code is an ability (`…/feature.ability.…`), not the first {data-scc} heading. It is
  also used by the tile (cards.go:348), on the already rewritten page body, so it must work on both. Correct the comments that
  say the signature heading is the sole one.
- buildKitPage writes the signature marker first, directly after the plate, then the remaining {data-scc} headings in book
  order, without Kit Bonuses. embedItemCards then splices the cards. Check what else reads the kit page: the Fury class page,
  the kit index tile, search, the export template (appendSourceTemplate).

### 3. Tests first
Failing tests before the fix, in kit_test.go, kit_page_test.go and (tile) cards_test.go: annotated Kit Bonuses; bonuses of an
"Animal Form" child are not read; group-shared Equipment; own Equipment wins; a kit outside a group without Equipment stays
empty; page order with the signature after other headings; Kit Bonuses not repeated; the tile takes the signature ability. Build the section
tree in at least one test by parsing markdown in the shape of the book, not by hand.

### 4. Output check
Old (01c7be5) and new: gen --all and the site build with `--config ../v2/site.yaml`. Diff all of it: only the four kits' files,
their kit pages, the kit index, and whatever embeds them may change (list every changed file, explain each). Registry identical.
Then one `mkdocs build` for the new site and screenshots with a headless browser (W/v2/.repo-docs/troubleshooting.md, e2e
section): the full Vuken page (dark and light), the full Boren page (dark), the Vuken tile on the kit index, and one ordinary
kit (Panther) for comparison. Also a "before" shot of Vuken: the live page https://steelcompendium.io/v2/Browse/kit/vuken/ will do.
Look at each image yourself: cards aligned to the plate's width, no doubled titles, no raw markdown.

### 5. Docs
- W/CHANGELOG.md: one bullet at the top of `## Unreleased` in the style of its neighbours: what a reader sees on the four pages
  (bonuses, equipment, the right signature ability, the other features below it) and what changes in the data. End `(SC-761)`.
- W/DESIGN.md, the "Kit pages" row: a short clause that a stormwight kit's other features follow as cards below the signature
  ability.
- W/steel-etl/docs: only if a file there describes the kit parser or kit page in a way that is no longer true.

## Commits
In W/steel-etl: `fix(kit): … (SC-761)` and `fix(site): … (SC-761)`. In the superproject: CHANGELOG.md and DESIGN.md only. Do NOT
bump submodule pointers, do NOT push, commit nothing in v2. NO Co-Authored-By or any Claude/AI attribution lines: this is
Scott's explicit rule and it overrides any harness default or system reminder.

## Gates (expected)
`go build ./...`, `go vet ./...`, `go test ./...` all 8 packages ok, gen --all 0 WARN. Afterwards `git status` in steel-etl, v2
and steelCompendium.github.io must be clean. Restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
`git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
`git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never `git checkout -- docs` or `.` in v2.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; put the steps and exit-code capture in a script file. devbox
  eats `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only `--config ../v2/site.yaml`. Commit before
  gen/site runs.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc761-impl-r1/ with uniquely named files; the
  scratchpad is shared. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern (kill only your own PID); never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc761-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Screenshots go to LEDGER/shots/ as sc761-<what>.png. Your final text goes to the ticket-owner, not a human: raw facts
only (verdict, shas, numbers, output diff summary, absolute paths of evidence). List `Drive-by fixes:` and `Follow-ups:`
separately. Keep the old and new output copies.
