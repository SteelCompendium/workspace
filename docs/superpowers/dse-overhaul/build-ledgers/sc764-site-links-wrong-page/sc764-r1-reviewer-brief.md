# SC-764 round 1: reviewer brief

## Context

- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc764-site-links-wrong-page`. Review the commits on branch `sc764-site-links-wrong-page` over `origin/main`, in `W/steel-etl` and in the superproject W.
- In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc764-site-links-wrong-page/`: `sc764-decisions.md` has the problem, the cause and rulings R1 to R4; `sc764-r1-implementer-brief.md` is the task as given to the author; `sc764-r1-implementer-report.md` holds the author's claims. Form your own view of the diff before reading that report, then check its claims.
- Workers never call the tracker. You wrote none of this code; do not fix it, report on it.

## What to find out

After this change, does every link on the built site open the page its author meant, with no link made worse? Run and probe rather than only read. Known places to look:

- Links the change misses: any page body, from any generator, that still has text the plugin's `AUTOLINK_RE` or `ROAMLINK_RE` matches, in the full `docs` tree and not only Browse and Read.
- Links the change breaks: bare links that worked only because the plugin found the page in another folder; links inside raw HTML, tables, callouts, code spans and code blocks, frontmatter, or `data-src` copy text; link text containing brackets; targets with parentheses, spaces, titles or anchors; images.
- Code that reads these links during the build (cards, back links, embedded cards, malice pages, search labels, permalinks, the SCC API): does any see `./x.md` and build a wrong URL from it?
- Your own link comparison of the built HTML, base against branch, written independently of the author's script. The list of changed targets must be the wrong links and nothing else, and each new target must be right for the sentence it is in, not only in the right folder.
- Whether the tests fail when the change is reverted. Check by mutation in a scratch copy, not in W.
- Whether the docs, comments and the CHANGELOG bullet describe the behavior as built. The named examples must be real.

Run the gates yourself: `go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (9 files on the base), `go test -count=1 ./...`, `steel-etl validate --scc-stable` (2,980 sections), and the search bench `W/v2/tests/search/bench.cjs` with `--gate` (passes at #1 >= 95% with all named cases ok; 98.2% on the base). Rebuild from the branch rather than trusting existing output: `gen --config pipeline.yaml --all`, then `site --config ../v2/site.yaml`, both from `W/steel-etl`, then `mkdocs build` in `W/v2`; never give `pipeline.yaml` to `site`. The base build may be the author's copy if you first confirm that its docs tree matches one you generate at the base commit. Afterward restore only generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record exit codes inside the script, because devbox's wrapper loses `$?`, and piping to `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`. Do not write under `/home/scott/code/steelCompendium/workspace/` except this ledger dir.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc764-r1-review`. The scratchpad is shared, so do not trust a file there that you did not write in this run, apart from the author's base build as described above.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A background job will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path, no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Do not commit, push, land or deploy.

## Return

Write the report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc764-site-links-wrong-page/sc764-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer; if the write is blocked, return it inline. Give every finding you have, including ones you are unsure of or think minor, each with severity, confidence, file:line, a concrete failure scenario and a prescribed fix. The owner decides what to act on.

Your final text goes to the ticket-owner, not to a person: verdict, findings, measured gate numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.

## Added after round 1 (2026-12-24)

- Review tips: steel-etl `73eea8a` on `ec86f60`; superproject `b24374e7` on `2bb00c85`. The author's full HTML comparison was made before the rebase (`0c6b329` against `8326805`); only the docs comparison and the new site build were repeated on the rebased tip.
- The author says 10 links on the built site were wrong and that the ticket's other 4 (Devil Malice, Practical Magic) never were, because they are in frontmatter. Check this for yourself on a base build.
- The author also reports 1,703 internal links to missing pages, the same with and without this change. The owner is ruling on that separately. Only tell us if this change adds to or alters that set.
