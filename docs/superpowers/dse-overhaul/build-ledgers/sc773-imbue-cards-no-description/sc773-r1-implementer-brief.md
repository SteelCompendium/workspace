# SC-773 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc773-imbue-cards-no-description/sc773-decisions.md` (cause, file names, rulings R1 to R3). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc773-imbue-cards-no-description`, branch `sc773-imbue-cards-no-description` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W, including the workspace-level `CHANGELOG.md`; never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (87e1b87 when this was written); same for the superproject (54cd8fe9). If steel-etl main has moved, rebuild the base output yourself before comparing.
- Read `W/steel-etl/AGENTS.md` and the "Downtime project cards" section of `W/steel-etl/docs/site-builder.md`.

## Task

1. R1, in `W/steel-etl/internal/site/`: index cards of type `rule` and `project` are built from the pre-card markdown when the page carries an `sc-src` template, else from the body as now. Put the function that reads the template back beside `appendSourceTemplate` in `export_src.go`, as its inverse. Links on project cards must open the right page from `Browse/project/`; check them in the built HTML.
2. R2, in `project_cards.go`: `hasEnhancementProjects` does not look inside a nested section that has its own SCC code.
3. Tests, each shown to fail on the base code: a rule page and a project page taken through the real page-then-index path give cards with their text (and, for the project, goal, roll, prerequisite and source); the template round trip, with links, quotes, backticks, backslashes and newlines; a rule page whose enhancement projects are inside a coded nested section is not converted, while one that owns them still is.
4. Docs: update "Downtime project cards" in `site-builder.md`, and any comment this makes wrong. `W/CHANGELOG.md`: one bullet at the top of `## Unreleased`, in the style of its neighbors, covering the three Imbue cards, the Crafting Projects card, the 16 project cards, and the Crafting Projects page now showing its projects as cards. Say what a reader sees, not how it works.
5. v2: change and commit nothing there. If you find that a hand-written v2 source has to change, stop and return `STATUS: NEEDS_CONTEXT`.

## Builds and evidence

The owner's base output (steel-etl 87e1b87) is in `/tmp/claude-1000/s/281410877227/scratchpad/sc773-owner/`: `docs-base` (v2/docs), `data-base` (data). Read it, do not write there. Build yours from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then run `mkdocs build` in `W/v2` for your docs and for the base docs (4 to 10 minutes each). Report:

- Data: no file differs from the base.
- Docs: every changed file with the reason. Expected: `Browse/project/index.md`, `Browse/rule/treasure/index.md`, `Browse/rule/downtime/index.md`, `Browse/rule/downtime/crafting-project.md`. Explain any other.
- The full text of all 20 cards (16 projects, 4 rules) before and after, in a table in the report. Point out any that reads badly: cut in a bad place, a goal such as "Varies (see description)", a missing field, stray markup.
- The Crafting Projects page against the base: same words, in the same order; every project is one card, none doubled; each heading id that existed before still exists; every heading level step is sensible; the "Copy as Markdown" control, search exclusion and page contents list behave as on Research Projects. List what differs.
- Built HTML: no link or anchor on the changed pages is broken, and no link elsewhere on the site breaks that worked in the base.
- Screenshots, desktop width, from the built site served locally, base and yours: the treasure rules list, the Projects list, and the top of the Crafting Projects page down to the second project. Also the Projects list at phone width (390 px), yours only. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each one yourself before reporting it.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (compare with the base's list; no file you touched may be on it), `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable` (3,110 codes, unchanged). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok; the last run on main was 98.4%. If something fails, show whether it fails on the base too.

Commit in steel-etl, then the superproject (pointer, CHANGELOG) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run (the base output above is the exception).
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc773-imbue-cards-no-description/sc773-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` (obviously correct, local to a file you touched) and `Follow-ups:` (left alone) lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
