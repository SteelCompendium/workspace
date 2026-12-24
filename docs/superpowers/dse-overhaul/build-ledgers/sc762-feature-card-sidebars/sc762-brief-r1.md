# SC-762 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc762-feature-card-sidebars (your worktree; every submodule is on branch
`sc762-feature-card-sidebars`).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc762-feature-card-sidebars

## Context
1. Read LEDGER/decisions.md first (findings and R1 to R3 are the spec), then W/AGENTS.md and W/steel-etl/AGENTS.md.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main d677241, workspace origin/main bcd7645b. `git -C W/steel-etl fetch origin` and
   `git -C W fetch origin` first; if a main moved, rebase and say so.
4. All writes stay under W, LEDGER and your scratch folder. Workspace-level files (CHANGELOG.md) are the ones in W, NEVER under
   /home/scott/code/steelCompendium/workspace/. Verify paths before any write.

## Task
### 1. Fix (R1, R2): W/steel-etl/internal/site/trait_cards.go
`isCalloutBlock` also returns true for a block whose every non-empty line starts with `>`. `renderTraitCallout` should already
handle it; change it only if a test shows it must. Correct the comments of both functions. Keep it that small.

### 2. Tests first, in trait_cards_test.go
Failing before the fix: an untagged blockquote with a bold title and two paragraphs, between two prose paragraphs, becomes one
`.sc-callout` aside with the title in `.sc-callout__title` and two `<p>` in the body, no `&gt;`, and the prose around it
unchanged. A title that contains a markdown link (as the Tactician's "[Tactician Abilities](…) Explained"). An untitled
blockquote. A paragraph that merely contains a `>` in the middle of its text stays a paragraph.

### 3. Output check
Old (d677241, or the rebased base) and new: gen --all and the site build with `--config ../v2/site.yaml`. Diff all output.
Expected: data identical, registry identical, and in v2/docs only the four feature pages and the four class pages of the ticket,
plus Read pages if they embed the same cards. List every changed file; explain any other. In the new output, count what is
left of `&gt; ` and of `<p>&gt;` over all of v2/docs and say what each remaining one is (group them).
Then one `mkdocs build` of the new site and headless-browser screenshots (W/v2/.repo-docs/troubleshooting.md, e2e section) of the
sidebar with the prose above and below it: Ferocity (dark and light), Focus (dark), Drama (dark), Minions (dark), and Ferocity as
it appears on the Fury class page (dark). Also one "before" of Ferocity: the live page
https://steelcompendium.io/v2/Browse/feature/fury/level-1/ferocity/ will do. Look at each image yourself: box inside the card,
title legible, no raw markdown.

### 4. Docs
- W/CHANGELOG.md: one bullet at the top of `## Unreleased`, in the style of its neighbours: what a reader sees on the four
  features and their class pages. End `(SC-762)`. Two or three short sentences.
- W/steel-etl/AGENTS.md, "Callout suppression + aside rendering": one clause that an untagged blockquote in a card body renders as
  the same aside and is never stripped. ANNOTATION-GUIDE.md only if it says otherwise.

## Commits
In W/steel-etl: `fix(site): … (SC-762)`. In the superproject: CHANGELOG.md only, `docs: … (SC-762)`. Do NOT bump submodule
pointers, do NOT push, commit nothing in v2. NO Co-Authored-By or any Claude/AI attribution lines: this is Scott's explicit rule
and it overrides any harness default or system reminder.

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
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc762-impl-r1/ with uniquely named files; the
  scratchpad is shared. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern (kill only your own PID); never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc762-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Screenshots go to LEDGER/shots/ as sc762-<what>.png. Your final text goes to the ticket-owner, not a human: raw facts
only (verdict, shas, numbers, output diff summary, absolute paths of evidence). List `Drive-by fixes:` and `Follow-ups:`
separately. Keep the old and new output copies and give their paths.
