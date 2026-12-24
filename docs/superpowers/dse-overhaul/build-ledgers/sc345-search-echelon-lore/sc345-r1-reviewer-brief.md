# SC-345 round 1: reviewer brief

## Context

- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc345-search-echelon-lore`. Review the commits on branch `sc345-search-echelon-lore` over `origin/main`, in `W/steel-etl` and in the superproject W.
- Read `sc345-decisions.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc345-search-echelon-lore/` for the problem, the cause and rulings R1 to R4. The task as given to the author is `sc345-r1-implementer-brief.md`; the author's claims are in `sc345-r1-implementer-report.md`. Form your own view of the diff before reading that report, then check its claims.
- Workers never call the tracker. You wrote none of this code; do not fix it, report on it.

## What to find out

Does every word of the four groups' echelon sections now reach a Browse page that search indexes, exactly once, in the right place, without changing anything else? Run and probe rather than only read. Known places to look:

- Text loss or misplacement: compare each echelon section in `W/steel-etl/input/monsters/Draw Steel Monsters.md` with the built landing, in all 16 sections. Include text that follows statblocks in the book (Customizing Rivals, The Black Iron Pact and its Goals, No Loyalty Collar?, Vampires and Sunlight), and Bonecage and Lithgekh.
- What a group page looks like in each unified format (md, md-dse, the linked variants, json, yaml). The DSE plugin and the SCC API consume this data.
- Links and anchors on the landing: relative links resolve from the new location, and heading ids do not collide with ones already on the page.
- Other callers of whatever was changed: summoner, beastheart, retainer and dynamic-terrain groups, and skill groups, which share `mergeGroupLanding`.
- Failure cases: an echelon with prose and no cards, cards and no prose, a group with one echelon, a heading that only resembles an echelon heading.
- Whether the tests fail when the change is reverted. Check by mutation in a scratch copy, not in W.
- Whether docs and comments describe the behavior as built, including the v2 patch file, which must apply cleanly to `W/v2`.
- The built landings at desktop and phone width, in light and dark schemes.

Run the gates yourself: `go build ./...`, `go vet ./...`, `gofmt -l internal cmd`, `go test ./...`, `steel-etl validate --scc-stable`, and the search bench with `--gate` (passes at #1 >= 95% with all named cases ok). Rebuild the site from the branch rather than trusting existing output: `gen --config pipeline.yaml --all`, then `site --config ../v2/site.yaml`, both from `W/steel-etl`; never give `pipeline.yaml` to `site`. Afterward restore only generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record exit codes inside the script, because devbox's wrapper loses `$?`, and piping to `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`. Do not write under `/home/scott/code/steelCompendium/workspace/` except this ledger dir.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc345-r1-review`. The scratchpad is shared, so do not trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A background job will not wake you.
- No `rm` with a variable or glob in the path, no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Do not commit, push, land or deploy.

## Return

Write the report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc345-search-echelon-lore/sc345-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer; if the write is blocked, return it inline. Give every finding you have, including ones you are unsure of or think minor, each with severity, confidence, file:line, a concrete failure scenario and a prescribed fix. The owner decides what to act on.

Your final text goes to the ticket-owner, not to a person: verdict, findings, measured gate numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
