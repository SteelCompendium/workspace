# SC-769 round 1: reviewer brief

## Context

- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc769-links-to-missing-pages`. Review the commits on branch `sc769-links-to-missing-pages` over `origin/main`, in `W/steel-etl` and in the superproject W.
- In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc769-links-to-missing-pages/`: `sc769-decisions.md` has the problem, the cause and rulings R1 to R3; `sc769-r1-implementer-brief.md` is the task as given to the author; `sc769-r1-implementer-report.md` holds the author's claims. Form your own view of the diff before reading that report, then check its claims.
- Workers never call the tracker. You wrote none of this code; do not fix it, report on it.

## What to find out

After this change, does every link on the project pages, and on every page that holds a copy of a project card, open the page its author meant, with no link anywhere on the site made worse? Run and probe rather than only read. Known places to look:

- Your own link comparison of the built HTML, base against branch, written independently of the author's script. Each changed link's new target must be right for the sentence it is in, judged from the book source, not only a page that exists. Look also for links that before or after open a real page that is the wrong one.
- Pages served at a folder's own URL (`index.md`), where the extra `../` would be wrong: does any project page or copied card land on one? Are `#anchor`, external, `index.md` and image targets handled?
- Code that reads these links after they are written (copied cards, back links, search labels, the "copy as markdown" text, the SCC API).
- The new real-corpus test: does it fail when the fix is reverted, and when a single bad link is added on some other page? Can it pass while checking nothing, or skip silently in the setup used here? Does it miss a kind of link that readers click? Does the API URL check it shares a build with still test what it did? What does it cost in time? Check by mutation in a scratch copy, not in W.
- Whether the docs, comments and the CHANGELOG bullet describe the behavior as built.

Run the gates yourself: `go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (9 files at fa4403b), `go test -count=1 ./...`, `steel-etl validate --scc-stable` (2,980 sections at fa4403b), and the search bench `W/v2/tests/search/bench.cjs` with `--gate` (passes at #1 >= 95% with all named cases ok; 98.2% at the base). Rebuild from the branch rather than trusting existing output: `gen --config pipeline.yaml --all`, then `site --config ../v2/site.yaml`, both from `W/steel-etl`, then `mkdocs build` in `W/v2`; never give `pipeline.yaml` to `site`. For the base's built site you may use the one the author used, if you first confirm that its docs tree matches one you generate at the base commit. Afterward restore only generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record exit codes inside the script, because devbox's wrapper loses `$?`, and piping to `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`. Do not write under `/home/scott/code/steelCompendium/workspace/` except this ledger dir.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc769-r1-review`. The scratchpad is shared, so do not trust a file there that you did not write in this run, apart from the base build as described above.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A background job will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path, no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Do not commit, push, land or deploy.

## Return

Write the report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc769-links-to-missing-pages/sc769-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer; if the write is blocked, return it inline. Give every finding you have, including ones you are unsure of or think minor, each with severity, confidence, file:line, a concrete failure scenario and a prescribed fix. The owner decides what to act on.

Your final text goes to the ticket-owner, not to a person: verdict, findings, measured gate numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.

## Added after dispatch of round 1 (2026-12-24)

- The branch is rebased: the review base is steel-etl `c5b4cd0` and superproject `8eafe283` (SC-771, card label text, landed during round 1). Where this brief says fa4403b, use c5b4cd0.
- The author's comparison of two full built sites was made at fa4403b, before the rebase. The base site it used there does not match c5b4cd0, so for your own comparison build the base site at c5b4cd0.
