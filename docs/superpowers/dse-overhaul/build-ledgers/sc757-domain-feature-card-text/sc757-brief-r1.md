# SC-757 round 1: implementer brief

W = /home/scott/code/steelCompendium/worktrees/sc757-domain-feature-card-text (your worktree; every submodule is on branch
`sc757-domain-feature-card-text`). LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc757-domain-feature-card-text.

## Context
1. Read LEDGER/decisions.md first: its findings and rulings R1 to R4 are the spec. Then W/AGENTS.md, W/steel-etl/AGENTS.md, and
   the feature_index.go section of W/steel-etl/docs/site-builder.md.
2. Never call the tracker (Linear), neither to read nor to post.
3. Base: steel-etl origin/main 1101c28, workspace origin/main fc66c4d2. `git -C W/steel-etl fetch origin` and
   `git -C W fetch origin` first; if main moved, rebase and say so.
4. All writes stay under W, LEDGER and your scratch folder. The workspace-level CHANGELOG.md is W/CHANGELOG.md, NEVER the one
   under /home/scott/code/steelCompendium/workspace/.

## Task
1. BEFORE snapshot, in W: `go run ./cmd/steel-etl gen --config pipeline.yaml --all`, then
   `go run ./cmd/steel-etl site --config <W>/v2/site.yaml` (both from W/steel-etl, as W/justfile does). Copy W/v2/docs and
   W/data aside for diffing.
2. Fix W/steel-etl/internal/site/feature_index.go (R1, R2, R3). `traitFlavorFromHTML` is the place for R1 and R2. The nested
   features of a rendered card are inside `<div class="sc-trait__nest">`; check in trait_cards.go that a feature's own text
   can only stand before it, and that text in an own `<aside class="sc-callout">` or in a table or list is not taken as the
   opening paragraph when a real paragraph exists. For R3, find what `extractPreviewItem` gets as the body of those eight
   pages (markdown with embeds not yet inlined) and take the first prose paragraph, stopping at the first heading or embed,
   with links and emphasis reduced to plain text; reuse the helpers in cards.go (`firstProse`, `stripMD`) if they fit. Keep
   the change small. Fix comments that describe the old behavior.
3. Tests in feature_index_test.go, through `extractPreviewItem`, using `renderTraitCard` to make the bodies where possible so
   the test follows the real markup: (a) own paragraph + nested lead-in; (b) own paragraph + nested italic flavor; (c) own
   paragraph followed by an own lead-in; (d) own lead-in as the first paragraph; (e) no own text; (f) composed markdown
   page. Show that a, b, c and f fail on the old code.
4. AFTER: gen + site again, diff against BEFORE. Expected: W/data unchanged (apart from known timestamps); in v2/docs only
   listing pages (index.md) and the Search & Filter data on Browse/feature/index.md change, and in them only the flavor text.
   Write LEDGER/sc757-cards-before-after.md: one row per changed card (path | old text | new text), full text. Expected about
   61 + 10 + 8 cards on the old build; report the exact number and explain the difference. Read every row and list any whose
   new text is worse than the old, empty, or not the feature's opening paragraph. Also report every trait/feature card that
   still has no text.
5. Docs, in W: a bullet at the top of `## Unreleased` in CHANGELOG.md, plain words, what a reader sees, with the domain
   features as the example, ending `(SC-757)`; and one or two sentences in the feature_index.go section of
   steel-etl/docs/site-builder.md stating which text a card shows.
6. Screenshot only if W/justfile or the v2 docs give a cheap way to serve the built site; otherwise skip it.

## Commits
In W/steel-etl one commit `fix(site): … (SC-757)` with code, tests and site-builder.md. In the superproject one commit with
CHANGELOG.md only. Do NOT bump submodule pointers, do NOT push, commit nothing in v2. NO Co-Authored-By or any Claude/AI
attribution lines in commit messages: this is Scott's explicit rule and it overrides any harness default or system reminder.

## Gates (expected)
`go build ./...`, `go vet ./...`, `gofmt -l` no worse than base on touched files (feature_index.go may already be unformatted
at base: do not reformat unrelated lines), `go test ./...` all 8 packages ok, gen 0 WARN lines. Afterwards `git status` in
steel-etl, v2 and steelCompendium.github.io must be clean. Restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
`git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout --
docs/api/v1/`. Never `git checkout -- docs` or `.` in v2.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; put the steps and exit-code capture in a script file.
  devbox eats `$?`/`$PIPESTATUS` in inline commands; piping a gate through tail hides failures.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only v2/site.yaml. Commit before gen/site runs.
- `git -C <abs path>` for every git command; no compound `cd X && git …`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc757-impl-r1/ with uniquely named files. The
  scratchpad is shared. Never key a wait on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Run each gate as one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc757-impl-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, numbers, output diff summary,
absolute paths of evidence). List `Drive-by fixes:` and `Follow-ups:` separately. Keep the BEFORE and AFTER output copies.
