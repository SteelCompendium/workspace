# SC-342 round 1: independent review brief

You did not write this change. Check it by running and probing, and decide whether it can land.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc342-beastheart-treasure-metadata-lines`. Read `L/sc342-decisions.md` first (facts and rulings, it replaces the ticket), then the summaries of `L/sc342-r1-implementer-report.md` and `L/sc342-r2-implementer-report.md`. Workers never call the tracker.
- W is `/home/scott/code/steelCompendium/worktrees/sc342-beastheart-treasure-metadata-lines`. Review the steel-etl commit and the superproject commit (CHANGELOG, pointer) on branch `sc342-beastheart-treasure-metadata-lines`, against steel-etl 58a0654 and workspace f29263fd. Change nothing in W's tracked files.

## Check

1. The source diff: only paragraph breaks, in the twelve lines R1, R2 and R4 name (15 breaks); no lost text, no trailing spaces, links intact.
2. Completeness, with a search of your own over all four books: any treasure or project field (including Yield, Effect and the level lines) still sharing a line with another field, or a field glued to the paragraph before or after it. The author's search looked for five labels only.
3. Generated output: build it yourself with `steel-etl gen --config pipeline.yaml --all`, then `steel-etl site --config ../v2/site.yaml`, each from the `steel-etl` folder (never pass `pipeline.yaml` to `site`: that once wiped a working tree). Compare with the author's base build. Data frontmatter, JSON and YAML fields must be the same, except `level_effects` of Third Eye Seeker (R4), which must now hold the right `1st`, `5th` and `9th` texts; name anything outside the expected pages, and say whether any card changed. For Portable Cloud, also check which text its `item_prerequisite` and `effect` hold.
4. The CHANGELOG bullet: every claim in it true of the built site, names spelled as in the book. The comments changed under R3: true, and complete.
5. Gates: `go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`.
6. Commit messages: end in `(SC-342)`, no co-author trailer or AI attribution (`git log --format=%B`).

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc342-r1-review`. That scratchpad is shared: never wait on a file there that you did not write in this run. The author's builds are in `sc342-r1-impl` beside it; read them, do not change them.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A background job will not wake you.
- No `rm` with a variable or glob in the path, no `pkill` by pattern.
- Leave W clean: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS.

## Return

Write the report to `L/sc342-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If the write is blocked, return the content inline. Findings by severity with file:line, what goes wrong, and the exact fix.

Your final text goes to the ticket-owner, not to a person: verdict (LAND, or FIX with the list), measured numbers, absolute artifact paths, `Follow-ups:`. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
