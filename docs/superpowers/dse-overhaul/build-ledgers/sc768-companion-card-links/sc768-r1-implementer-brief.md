# SC-768 round 1: implementer brief

W = `/home/scott/code/steelCompendium/worktrees/sc768-companion-card-links` (branch `sc768-companion-card-links` in the superproject and every submodule).
LEDGER = `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc768-companion-card-links`.

## Context

- Read `LEDGER/sc768-decisions.md` first: the cause and rulings R1 to R4 are the spec. Then `W/steel-etl/AGENTS.md`. Workers never call the tracker, to read or to post.
- Every edit is under W, including the workspace-level `W/CHANGELOG.md`. Never edit under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions; you write only LEDGER there.
- Fetch first (`git -C W/steel-etl fetch origin`, `git -C W fetch origin`) and rebase if main moved past steel-etl ec86f60 or workspace 2bb00c85. Say so if it did.

## Task

1. In `W/steel-etl/internal/site/statblock_preview.go`, make `renderStatblockPreviewCard` output no anchor except the whole-card `.sb-prev__link`. `richSb` always writes `<a class="sb-term" href="…">text</a>`, so removing those tags from the finished head, defenses, meta and characteristics HTML, and keeping their text, covers every field in one place. If you find something simpler that covers them all, use it. The full card (`renderStatblockCard`) must keep its links. Correct any comment that is no longer true.
2. Tests, shown to fail on the old code: a preview card whose Skills and Immunity carry links has exactly one `<a`, the whole-card one, and still shows the text; and the companion's full card still has both links.
3. Build before and after your change, from `W/steel-etl`: `gen --config pipeline.yaml --all`, then `site --config ../v2/site.yaml`. Diff `W/data` and `W/v2/docs`. Expected: data unchanged, and in `v2/docs` only `Browse/monster/companion/beastheart/index.md`, on 14 lines, losing 15 anchors and no text. Explain anything else. Save the docs diff as `LEDGER/sc768-docs.diff`.
4. On the after build, list any `.sb-prev` card anywhere in `v2/docs` that still holds an anchor other than `.sb-prev__link` (expected 0), and check that the 15 links on the companions' own pages open pages that exist.
5. Run `mkdocs build` in `W/v2` on the after build (about 5 minutes), serve it on a free port, confirm the page is yours, and take a screenshot of the Beastheart companion page at 1400px wide in the light scheme, showing the first few cards with the detail zone that holds Skills turned on (it is off by default; use the page's own toggle bar). Save it as `LEDGER/sc768-after.png`. In the same browser, swap one card's old anchor back in and report whether a mouse click on it hits the anchor or the whole-card link (`document.elementFromPoint` at its center): the ledger's claim about this comes from reading the CSS. Stop your server by its PID.
6. Docs: the `statblock_preview.go` section of `W/steel-etl/docs/site-builder.md` says links are stripped only for the feature lines; make it say the whole card holds no inner links, and why. Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`: what a reader sees, in plain words, ending `(SC-768)`.

## Commits and gates

- steel-etl: one commit, `fix(site): … (SC-768)`, with code, tests and `site-builder.md`. Superproject: one commit with `CHANGELOG.md` only, no pointer bump. Nothing in v2. Do not push, land or deploy.
- The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default. Check with `git log -1 --format=%B`.
- `go build ./...`, `go vet ./...` and `go test -count=1 ./...` (8 packages ok) all pass, `gofmt -l internal cmd` lists no file you touched, and `gen` prints 0 WARN lines.
- Finish with all trees clean. Restore generated files only with `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md` and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Never pass `pipeline.yaml` to `steel-etl site`: it once wiped a working tree. Commit before running `gen` or `site`.
- Use `git -C <absolute path>`, never `cd X; git …`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc768-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run. Keep the before and after copies there for the reviewer.
- Run each gate in the foreground, output redirected to a file, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Never delete anything under `.superpowers/`.

## Return

Write the report to `LEDGER/sc768-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If the write is blocked, return it inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
