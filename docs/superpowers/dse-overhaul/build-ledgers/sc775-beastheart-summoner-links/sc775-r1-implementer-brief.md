# SC-775 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc775-beastheart-summoner-links/sc775-decisions.md` (facts and rulings R1 to R7). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc775-beastheart-summoner-links`, branch `sc775-beastheart-summoner-links` in the superproject and every submodule. Everything you edit is under W, including the workspace-level files (`W/CHANGELOG.md`, `W/docs/`). Never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except in this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (3134af8 when this was written); same for the superproject (61fedcea). Another effort, sc346-search-noise, may land in between.
- Read `W/steel-etl/AGENTS.md` and the "Linking Rules" section of `W/steel-etl/docs/linking-guide.md`.

## Task

1. Add the links of R1 to R5 in `W/steel-etl/input/beastheart/Draw Steel Beastheart.md` and `W/steel-etl/input/summoner/Draw Steel Summoner.md`. Line numbers in the ledger are from 3134af8. Copy the label targets from the Heroes source:

       **[Item Prerequisite](scc.v1:mcdm.heroes.v1/rule.downtime/item-prerequisite):**
       **[Project Source](scc.v1:mcdm.heroes.v1/rule.downtime/project-source):**
       **[Project Roll](scc.v1:mcdm.heroes.v1/rule.downtime/project-roll) [Characteristic](scc.v1:mcdm.heroes.v1/rule.character/characteristic):**

   With links stripped, both sources must be identical to the base. The ledger expects 154 links. If your count differs, say why; do not adjust the work to reach it.
2. Docs, under W:
   - `docs/scc-log.md`: a short dated entry (2026-12-24, SC-775) at the end, in the style of the last few. No code is added, so the registry counts do not move.
   - `CHANGELOG.md`: one bullet at the top of `## Unreleased`, in the style of its neighbors, for a reader of the site.
   - `steel-etl/docs/linking-guide.md`: only if a rule you applied is missing from it. Add no history.
3. Commit nothing in v2. No Go change is expected. If a parser drops or changes a field because of a link, or a link opens the wrong page, stop and report it before changing Go code.

## Builds and evidence

Build data and docs at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then `mkdocs build` in `W/v2` after your change (4 to 10 minutes). Report:

- Every link added: line, text, target, in a TSV in the ledger dir. Totals per book.
- `gen` warnings: 0 before and after. Registry unchanged.
- Data and docs: how many files changed, and proof that each differs only by the added links. The API files also carry a `generated` timestamp.
- The treasure fields: for all 27 treasures, compare the JSON and YAML project fields before and after with links stripped. Look at Precious Collar (Beastheart 2476) in particular, where three fields share one line.
- Built HTML: each added link opens an existing page with the right title, on the Browse pages and on the Books pages that show the same text. The five Perks links and the Kits link must open the Heroes chapters, not a chapter of the linking book or of Beastheart.
- One desktop-width screenshot of a Beastheart treasure page and one of a Summoner treasure page, from the built site served locally, in the ledger dir. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup.

## Gates

`go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok (98.4% on the last landing). If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer, CHANGELOG, docs) as a second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc775-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc775-beastheart-summoner-links/sc775-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
