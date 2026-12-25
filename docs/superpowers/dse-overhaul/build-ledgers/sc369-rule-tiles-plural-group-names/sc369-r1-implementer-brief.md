# SC-369 round 1: implementer brief

Goal: on the site, the tile of a single rule names its group in the singular (Monster, Treasure, Negotiation). Page titles, folder cards and nav titles stay plural.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc369-rule-tiles-plural-group-names`. Read `L/sc369-decisions.md` first: its facts and ruling R1 are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- W is the worktree `/home/scott/code/steelCompendium/worktrees/sc369-rule-tiles-plural-group-names`, branch `sc369-rule-tiles-plural-group-names` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (02fc1e6 when this was written); same for the superproject (c92cc433). Report the shas if they moved. Read `W/steel-etl/AGENTS.md`.

## Task

1. In `W/steel-etl/internal/site/cards.go`, make `ruleCard` title-case the group directory name without `typeTitles`. Reuse what is there; a short comment should say why it does not use `dirToTitle`.
2. A test beside the existing card tests: the three groups give Monster, Treasure and Negotiation; one hyphen-free group that was already right (such as Dice) is unchanged; `dirToTitle` still gives the plurals for the three. Show that it fails without the fix.
3. If a doc describes the tile's label, correct it. Search `W/steel-etl/docs`, `W/DESIGN.md` and `W/v2/.repo-docs`; do not add a new section.
4. One bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, ending in `(SC-369)`.

## Evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both copies of `v2/docs` in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree. The `gen` output does not depend on this change, so one `gen` run serves both.

- Give the full diff of `v2/docs`, base against after. Expected: 21 changed lines, all `sc-card__type` labels (Monsters to Monster 9, Treasures to Treasure 5, Negotiations to Negotiation 7), on whichever pages show those tiles. A tile that appears on more than one page raises the count; say where. Name every other difference.
- Two screenshots from a `mkdocs build` of the after state (4 to 10 minutes), served locally, of the treasure rules list (`/Browse/rule/treasure/`) at 1440 px, showing the page title and the tiles: `L/sc369-r1-treasure-before.png` and `L/sc369-r1-treasure-after.png`. The before image can come from the live site, https://steelcompendium.io/. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at both images.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l` on the files you touched, `go test -count=1 ./...` (all 8 packages ok). If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-369)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc369-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run. Keep both `v2/docs` copies there when you finish: the reviewer will use the base one.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc369-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
