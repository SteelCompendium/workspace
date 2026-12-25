# SC-779 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc779-companion-flavor-asterisks/sc779-decisions.md` (cause, facts, rulings R1 to R4). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc779-companion-flavor-asterisks`, branch `sc779-companion-flavor-asterisks` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W, including the workspace-level `CHANGELOG.md`; never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (74bea46 when this was written); same for the superproject (83ad7b1f). Record the base you used.
- Read `W/steel-etl/AGENTS.md` and the `statblock_page.go` section of `W/steel-etl/docs/site-builder.md`.

## Task

The ticket: "On the 14 Beastheart companion pages, the flavor line of the companion's ability shows its Markdown asterisks instead of italics. [...] Expected: the line in italics without asterisks, as on the class ability pages."

1. Implement ruling R1 in `W/steel-etl/internal/site/`: a flavor field on `sbFeature`, filled in `parseStatblockIslandFeature`, printed by `renderStatblockFeature` as `<p class="sc-ability__flavor">` through `richSb`, directly under the head. Reuse `isItalicPara` from `ability_cards.go`. Check that it does not misread a paragraph such as `*a* and *b*`; if it does, handle that in the new code without changing what the ability pages show.
   - Decide what happens to a wholly italic paragraph in a feature that has no keyword table (a trait), and in one that comes after an effect. No content may be lost or printed twice, and output for the current books must not change there. State what you chose.
   - Check every other consumer of `sbFeature` and of the companion cache (`companionStatblockCache`, previews, search, the conditions facet), and say whether the flavor line should reach it.
2. Tests, shown to fail on the base code: a companion section with a flavor line, taken through the real page builder (`buildCompanionStatblockPage`), checking the text, the absence of asterisks, and the position above the keywords; a flavor line that contains a link; the trait and after-an-effect cases. The existing golden test must pass without regenerating its file.
3. Docs: a line in the `statblock_page.go` section of `site-builder.md`, and any code comment this makes wrong. `W/CHANGELOG.md`: one bullet at the top of `## Unreleased` in the style of its neighbors, ending `(SC-779)`. Say what a reader sees and where (the 14 companion pages, the Beastheart class page, the class chapter under Books), including that the line now stands above the keywords.
4. v2: change and commit nothing there. If a hand-written v2 source has to change for the result to look right, stop and return `STATUS: NEEDS_CONTEXT`.

## Builds and evidence

Build base and tip yourself, from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Copy each docs result to your scratch folder. Then run `mkdocs build` in `W/v2` on the tip (4 to 10 minutes), and on the base if you need it for the search comparison or the screenshots. Report:

- Data: no file differs from the base.
- Docs: compare every file. The expected difference is 42 flavor lines in 16 files (14 in `Browse/monster/companion/beastheart/`, `Browse/class/beastheart.md`, and `Read/beastheart/the-beastheart-class.md`). List every change that is not one of these.
- The 14 companions by name, each with its flavor text compared with the book source in `W/steel-etl/input/beastheart/`.
- A scan of all generated docs for literal single asterisks still visible in card HTML, with the regex you used. Allow for links inside the italics.
- Search: whether any index entry changes, and how.
- Screenshots from the built site served locally, base and tip: the Petrify ability on the Basilisk page at desktop width (light and dark on the tip) and at 390px wide on the tip, plus the Petrify ability's own page on the tip for comparison. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each one yourself before reporting it. Save them in the ledger dir with names starting `sc779-r1-`.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (compare with the base's list; no file you touched may be on it), `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable` (code count the same as the base). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok; the last run on main was 98.4%. If something fails, show whether it fails on the base too.

Commit in steel-etl, then the superproject (pointer, CHANGELOG) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc779-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc779-companion-flavor-asterisks/sc779-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` (obviously correct, local to a file you touched) and `Follow-ups:` (left alone) lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
