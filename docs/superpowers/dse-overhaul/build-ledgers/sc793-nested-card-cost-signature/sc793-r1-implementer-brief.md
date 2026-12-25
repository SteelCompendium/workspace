# SC-793 round 1: implementer brief

Goal: an ability's card inside a larger page shows the same cost or "Signature" badge as the ability's own page. Today 139 cards lack it.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc793-nested-card-cost-signature/sc793-decisions.md` (L below is that folder). Its facts and rulings are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc793-nested-card-cost-signature`, branch `sc793-nested-card-cost-signature` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (6cc440b when this was written); same for the superproject (55808dbf). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md`.
- The model to follow is the commit before yours, steel-etl `6cc440b` (SC-787): it carries the action type from annotation to card in the same way. Its comparison script and report may save you time: `/tmp/claude-1000/s/281410877227/scratchpad/sc787-r1-impl` (read only) and `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc787-this-ones-yours-action-label/sc787-r1-implementer-report.md`.

## Task

1. Implement R1, R2 and R3. The files are `internal/content/render_subtree.go`, `ability.go`, `feature.go` and `helpers.go`, and `internal/site/trait_cards.go`. Correct the comments that list what the heading carries or where the badge comes from, and any living doc that lists these attributes (dated specs and plans stay as they are).
2. Tests beside the existing ones for `data-cost` and `data-action-type`:
   - The heading: cost from `@cost` alone, `@cost` over the heading text, heading text alone, neither; subtype present and absent.
   - The nested card: the cost badge from an annotated cost; "Signature" from the attribute with no hint in the text above; a cost wins over "Signature"; no badge when there is neither; and, if you remove the guess, no badge when only the text above says "signature".
   - Show that the tests for the fault fail without the fix.
3. Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, for a reader of the site. Cover the Ferocity costs and the two "Signature" badges, and name the pages.

## Builds and evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.) Show:

- The full diff of generated output between base and after, data and site, sorted into kinds, with a count of lines and files for each. Expected in the data: `data-cost` on Beastheart headings and `data-subtype` on headings, in `md-linked` files only, plus the API files' `generated` timestamp. Expected on the site: the 139 badges, whatever else reads a nested card's cost, and the attributes where a heading stays in the page's Markdown. Name every other difference. Any change to a page's text, links, ids or anchors is unexpected.
- By script over all generated site pages, at the base and after: every nested ability card's cost/signature badge, level and action label against the ability's own page, joined by SCC code or link. Report the number compared and every mismatch. SC-787 compared 1,872 cards, with 8 more that have no own page; expect 139 badge mismatches at the base and 0 after. List those 8 cards and their badges before and after. Do the same for nested feature and trait cards that show a cost (such as "1 Point"). Do not fix mismatches with another cause; list them.
- For R3: the site output with and without the guess, compared.
- After one `mkdocs build` in `W/v2` at your tip (3 to 10 minutes): no `data-subtype`, `data-cost` or `{data-` shows as text on any page.
- Screenshots of that built site served locally, in L, each cropped to the cards named:
  - `sc793-r1-class-page.png`, 1440 px wide: the Beastheart class page, the group with Rain of Fire.
  - `sc793-r1-class-page-390.png`: the same at 390 px, including the longest ability name in the class that has a cost.
  - `sc793-r1-feral-strike.png`, 1440 px: the Heart of the Beast page, with Feral Strike.
  - `sc793-r1-shadowmeld.png`, 1440 px: the Polder page, with Shadowmeld.

  `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each image, and say whether the badge overlaps or squeezes anything.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l` on the files you touched (no output), `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-793)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc793-r1-impl`. That scratchpad is shared, so never wait on a file there that you did not write in this run. Keep both builds there after you finish: the reviewer will use the base one.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc793-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
