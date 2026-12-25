# SC-803 round 1: implementer brief

Goal: the Sailor career's Inciting Incident table shows the die numbers 1 to 6 in its "d6" column and the six incidents in its "Inciting Incident" column, as the other 17 careers do.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc803-sailor-inciting-incident-table`. Read `L/sc803-decisions.md` first: its facts and rulings R1 to R3 are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc803-sailor-inciting-incident-table`, branch `sc803-sailor-inciting-incident-table` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (02fc1e6 when this was written); same for the superproject (c92cc433). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md`.

## Task

1. In `W/steel-etl/input/heroes/Draw Steel Heroes.md`, lines 4098 to 4103, give each row its cells: `| 1  | **Alone:** … |` to `| 6  | **Water Fear:** … |`, padded with spaces to the header's width (455 characters). Change no words, links or punctuation, and leave the header and separator rows as they are.
2. Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, ending in `(SC-803)`. Say what a site reader sees and that the career's text in the data changes too.

## Evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both outputs (`data/data-unified` and `v2/docs`) in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree. Then show:

- The list of every generated file that differs, base against after. Expected: only the Sailor career and the chapters or pages that contain it, in each format, plus `generated` timestamps in the API files. In the Sailor JSON and YAML only `content` should change; say so if any other field does. Name anything unexpected.
- With markdown markup, table pipes, die numbers and whitespace removed, the six rows are the same text before and after.
- Two screenshots of the Sailor page (Browse > Careers > Sailor), cropped to the table at 1440 px wide, saved as `L/sc803-r1-sailor-before.png` and `L/sc803-r1-sailor-after.png`. The before image can come from the live site, https://steelcompendium.io/. The after image comes from a `mkdocs build` of your after state (4 to 10 minutes), served locally; `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at both images. Also check the rendered table in the built HTML of the Heroes "Background" chapter under Read: six body rows, two cells each, first cells 1 to 6.

## Gates

`go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. If something fails, run it at the base too and report both.

Make one steel-etl commit, and one superproject commit (steel-etl pointer and CHANGELOG) whose subject names the steel-etl short sha. Both subjects end in `(SC-803)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added.

Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc803-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run. Leave the base and after outputs there when you finish: the reviewer will use the base one.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc803-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
