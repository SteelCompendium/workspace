# SC-772 round 1: reviewer brief

## Context

- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc772-enhancement-link-target`. Review the commits on branch `sc772-enhancement-link-target` over `origin/main`, in `W/steel-etl` and in the superproject W.
- In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc772-enhancement-link-target/`: `sc772-decisions.md` has the problem and rulings R1 to R5; `sc772-r1-implementer-brief.md` is the task as given to the author; `sc772-r1-implementer-report.md` holds the author's claims. Form your own view of the diff before reading that report, then check its claims.
- Workers never call the tracker. You wrote none of this; do not fix it, report on it.

## What to find out

Does a reader who clicks "enhancement", "implement" or "Imbue Treasure" anywhere in the site now land on the page that explains the word, with every existing permanent link still opening what it opened before, and nothing else changed? The rulings themselves are open to challenge: if you think one gives readers or users of the data a worse result, say so and why. Run and probe rather than only read. Known places to look:

- The source diff: with links and annotation comments stripped it must equal the base. Judge each re-pointed or unlinked place in its sentence.
- Your own comparison of the built site and of the data output, base against branch, written independently of the author's scripts. Pages under Browse and under Books, the treasure rules index, the Crafting Projects rule page, the search index, and the SCC API.
- What the new code on Imbue Weapon changes for the content nested in it ("Unarmed Strike Treasures", "Stop Right There", "Nova") and for Master Crafter, Dragon's Fire and other pages that refer to these sections.
- The new Imbue Weapon page in a real browser: does it look like Imbue Implement's, at desktop and phone width?
- `/scc/<code>/` pages for `rule.treasure/enhancement`, `rule.treasure/implement` and `rule.treasure/imbue-weapon`.
- The new corpus test: does it fail on the base source, on a plural or capitalized link, and in another book? Can it pass while checking nothing? Check by mutation in a scratch copy, not in W.
- Whether the docs, counts and the CHANGELOG bullet describe the result as built.

Run the gates yourself: `go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (compare with the base), `go test -count=1 ./...`, `steel-etl validate --scc-stable`, and the search bench `W/v2/tests/search/bench.cjs` with `--gate` (passes at #1 >= 95% with all named cases ok; 98.2% at the base). Rebuild rather than trusting existing output: `gen --config pipeline.yaml --all`, then `site --config ../v2/site.yaml`, both from `W/steel-etl`, then `mkdocs build` in `W/v2`; never give `pipeline.yaml` to `site`. Afterward restore only generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record exit codes inside the script, because devbox's wrapper loses `$?`, and piping to `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`. Do not write under `/home/scott/code/steelCompendium/workspace/` except this ledger dir.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc772-r1-review`. The scratchpad is shared, so do not trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A background job will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path, no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Do not commit, push, land or deploy.

## Return

Write the report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc772-enhancement-link-target/sc772-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer; if the write is blocked, return it inline. Give every finding you have, including ones you are unsure of or think minor, each with severity, confidence, file:line, a concrete failure scenario and a prescribed fix. The owner decides what to act on.

Your final text goes to the ticket-owner, not to a person: verdict, findings, measured gate numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.

## Added at dispatch (2026-12-24)

- Review tip: steel-etl `cafb199` (base f5297a4), superproject `0fde3cbb` (base f81760fe). The author's full built-site comparison was made at 61b572b, before the one-link commit cafb199, so build the site at cafb199.
- Out of scope, already ruled on in `sc772-decisions.md`: the missing card descriptions on the rules lists (SC-773), the order of that list, and stale line numbers in `rule-term-mapping.md`.
