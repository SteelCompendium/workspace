# SC-342 round 1: implementer brief

Goal: in the book sources, every treasure project field (Keywords, Item Prerequisite, Project Source, Project Roll Characteristic, Project Goal) stands in its own paragraph.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc342-beastheart-treasure-metadata-lines`. Read `L/sc342-decisions.md` first: its facts and rulings are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- W is the worktree `/home/scott/code/steelCompendium/worktrees/sc342-beastheart-treasure-metadata-lines`, branch `sc342-beastheart-treasure-metadata-lines` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (58a0654 when this was written); same for the superproject (f29263fd). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md`.

## Task

1. R1: in `W/steel-etl/input/beastheart/Draw Steel Beastheart.md`, split the nine lines the ledger names. Replace the single space before each following bold label with a blank line. No other character changes. Scorpion Tails (line 2724) is the model.
2. R2: the same in `W/steel-etl/input/heroes/Draw Steel Heroes.md`, line 24192, before `**Thunderhead Cloud:**`.
3. R3: correct code and test comments that describe the books as having several fields on one line (`internal/content/treasure.go`, `perk.go`, `treasure_test.go`; search for others). No code or test behavior changes.
4. One bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, for a reader of the site: which treasures, what they see now, where. State only what your builds show. End it with `(SC-342)`.

## Builds and evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.) Show:

- By script: with whitespace collapsed, both book files are identical before and after. The diff adds 12 paragraph breaks in Beastheart and 1 in Heroes.
- By script over all four books, with links reduced to their text: no line holds two of the five field labels.
- The full diff of generated output, data (all formats) and site. Expected: the bodies of the eight Beastheart treasures and Portable Cloud, the chapters that contain them, the stored copies in those site pages, and `generated` timestamps. Treasure frontmatter must not change; if any frontmatter, JSON or YAML field changes, show it. Name every other difference.
- The list and card pages: say whether any treasure's card text changed.
- After one `mkdocs build` in `W/v2` (about 2 minutes, up to 10) of the changed output: the built HTML of those nine treasure pages has each field in its own `<p>`. Take one screenshot of Horned Champion's page before and one after, into L as `sc342-r1-horned-champion-before.png` and `-after.png`, desktop width. The "before" needs a build of the base output too. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l` on the files you touched (no output), `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-342)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc342-r1-impl`. That scratchpad is shared, so never wait on a file there that you did not write in this run. Keep both builds there after you finish: the reviewer will use them.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc342-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
