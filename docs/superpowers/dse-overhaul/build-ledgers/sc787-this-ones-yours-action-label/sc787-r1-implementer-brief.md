# SC-787 round 1: implementer brief

Goal: wherever the card of the Beastheart ability This One's Yours sits inside a larger page, it says "Free Triggered Action". Today it says "Main Action" there.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc787-this-ones-yours-action-label/sc787-decisions.md` (L below is that folder). Its facts and rulings are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc787-this-ones-yours-action-label`, branch `sc787-this-ones-yours-action-label` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (4731c3a when this was written); same for the superproject (e6334c43). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md`.

## Task

1. Implement R1 in `W/steel-etl/internal/content/render_subtree.go` and `W/steel-etl/internal/site/trait_cards.go`, in the way `subclass` is already carried from annotation to card. It is a few lines in each. Correct the comments that list what the heading carries or where the action type comes from (`RenderSubtree`, `synthAbilityFM`, `singleGrantPhrase`), and any doc that lists these heading attributes.
2. Tests beside the existing ones for `data-subclass` and `data-cost`: the attribute is written for a child with `@action` and not for one without; a nested ability with the attribute and no table shows "Free Triggered Action" and its parent's `data-grant` says "free triggered action"; with both attribute and table, the attribute wins; with a table only, nothing changes. Show that the tests for the fault fail without the fix.
3. Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, for a reader of the site. Name the pages where the label was wrong.

## Builds and evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.) Show:

- The full diff of generated output between base and after, data and site. Expected in the data: the new attribute on the headings of the three abilities in `md-linked` files, and nothing else apart from the API files' `generated` timestamp. Expected on the site: the label, `data-action` and glyph of This One's Yours on the three pages in the ledger; the grant phrase of its parent feature wherever that appears, including the features JSON; and the attribute on any of the three headings that stays in the page's Markdown. Name every other difference.
- By script over all generated site pages after the fix: every nested ability card's action label against the label on that ability's own page, joined by SCC code or link. Report the number compared and every mismatch. Do not fix mismatches with another cause; list them.
- After one `mkdocs build` in `W/v2` at your tip (4 to 10 minutes): in the built HTML the attribute is a real attribute, and no `data-action-type` or `{data-` shows as text on any page.
- Screenshots of that built site served locally, 1440 px wide, in L: `sc787-r1-feature-page.png` (the page of the level 2 feature This One's Yours, with the nested card), and `sc787-r1-class-page.png` (the same card on the Beastheart class page, cropped to the feature). Also the feature page at 390 px, `sc787-r1-feature-page-390.png`. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each image.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l` on the files you touched (no output), `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-787)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc787-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run. Keep both builds there after you finish: the reviewer will use the base one.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc787-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
