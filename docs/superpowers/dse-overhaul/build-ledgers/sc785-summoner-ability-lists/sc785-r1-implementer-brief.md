# SC-785 round 1: implementer brief

Goal: the Summoner Level 1 and Level 3 ability list pages show ordinary cards in two columns, with "Summoner's Range" as the distance. Today both pages are scrambled.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc785-summoner-ability-lists/sc785-decisions.md` (L below is that folder). Its facts and rulings are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc785-summoner-ability-lists`, branch `sc785-summoner-ability-lists` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (222024e when this was written); same for the superproject (9b52f071). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md`.

## Task

1. Fix `boldNums` in `W/steel-etl/internal/site/feature_index.go` per R1, and correct its comment. It is a few lines; keep it that size.
2. Tests in `internal/site/feature_index_test.go`, beside the existing ones: `boldNums` on a plain distance ("Ranged 10"), one with an apostrophe and no number ("Summoner's Range"), one with both ("Melee 1 or Summoner's Range"), and one with `&` or `<`; plus the distance on a rendered list card for "Summoner's Range". Show that the apostrophe cases fail without the fix.
3. Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, for a reader of the site.

## Builds and evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.) Then run `mkdocs build` in `W/v2` for both (4 to 10 minutes each). Show:

- The full diff of generated output between base and after. Expected: 10 distances, on the two list pages, and nothing else. The data files should not change, apart from the API files' `generated` timestamp. Name anything else you find.
- In the built HTML of the two pages, at base and after: the number of cards, that each card is a single `<a class="sc-prev …">` holding its own header, flavor, chips and foot, that no card's HTML shows as text, and that every card links to the right ability. This is what proves that the broken entity caused the scrambled layout. If a page is still wrong after the fix, find the second cause and report it.
- The same check by script on every other built page that has `.sc-prev` cards, after the fix: any card whose HTML was split, emptied or escaped. List what you find; do not fix it.
- Screenshots of the built site served locally, in L, full page at 1440 px wide: `sc785-r1-level1-before.png`, `sc785-r1-level1-after.png`, `sc785-r1-level3-before.png`, `sc785-r1-level3-after.png`; and at 390 px, `sc785-r1-level3-after-390.png`. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each image.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal/site` (no output for files you touched), `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-785)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc785-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run. Keep both builds (generated docs and built HTML) there after you finish: the reviewer will use the base one.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc785-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
