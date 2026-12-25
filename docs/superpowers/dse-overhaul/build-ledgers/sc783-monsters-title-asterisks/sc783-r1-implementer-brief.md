# SC-783 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc783-monsters-title-asterisks/sc783-decisions.md` (cause, facts, rulings R1 to R4). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc783-monsters-title-asterisks`, branch `sc783-monsters-title-asterisks` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W, including the workspace-level `CHANGELOG.md`; never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (88c43e9 when this was written); same for the superproject (100b0db4). Record the bases you used.
- Read `W/steel-etl/AGENTS.md` and the ability card section of `W/steel-etl/docs/site-builder.md`.

## Task

The ticket: on the ability cards of Edict of Perfect Order (Censor), Muse of Fire (Elementalist), Counterstrategy (Tactician) and Doubt (Talent), the text reads "(see \*Draw Steel: Monsters\*)" with an asterisk at each end of the book's name. "It should be in italics without asterisks."

1. Implement R1 and R2 in `W/steel-etl/internal/site/`. Keep the shared pattern beside `mdBoldRe` in `ability_cards.go`. Correct every comment this makes wrong (`richInline`, `traitInline`, and the notes in `statblock_card.go` that compare `richSb` with `richInline`).
   - Check that an asterisk inside a link's target or inside an HTML attribute cannot be turned into a tag. If it can, say so and whether any current text does it.
   - Check the other places these four texts reach: ability preview cards on the list pages, the JSON behind Search & Filter, page descriptions, the search index. Report any that still show asterisks; fix one only if it is the same small change, otherwise list it under `Follow-ups:`.
2. Tests, shown to fail on the base code: italics in `richInline`, including beside bold, around a link, and the lone or spaced asterisk that must stay; and one ability taken through the real card renderer with the title in an effect paragraph and in a power roll tier.
3. Docs: `site-builder.md` only if it describes what `richInline` renders. `W/CHANGELOG.md`: one bullet at the top of `## Unreleased` in the style of its neighbors, ending `(SC-783)`. Name the four abilities and say what a reader sees and where.
4. v2: change and commit nothing there. If a hand-written v2 source has to change for the result to look right, stop and return `STATUS: NEEDS_CONTEXT`.

## Builds and evidence

Build base and tip yourself, from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Copy each docs result to your scratch folder. Then run `mkdocs build` in `W/v2` on the tip (4 to 10 minutes), and on the base if you need it for the search comparison or the screenshots. Report:

- Data: no file differs from the base.
- Docs: compare every file. The expected difference is 16 places in 13 files: the four ability pages, four class pages, four class feature pages, and the Heroes Classes chapter under Read. List the files, and every change that is not one of these. A change on a trait or featureblock card is unexpected; show it in full.
- A scan of all generated docs for literal single asterisks still visible in card HTML, with the regex you used. Allow for links inside the italics.
- Search: whether any index entry changes, and how.
- Screenshots from the built site served locally: Muse of Fire (the title is in a power roll tier) on base and tip at desktop width in light, and on the tip in dark and at 390px wide; Doubt (the title is in the effect text) on the tip at desktop width in light. Check that the title is visibly italic in the computed style, not only in the markup. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each one yourself before reporting it. Save them in the ledger dir with names starting `sc783-r1-`.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (compare with the base's list; no file you touched may be on it), `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable` (3110 codes, the same as the base). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok; the last run on main was 98.4%. If something fails, show whether it fails on the base too.

Commit in steel-etl, then the superproject (pointer, CHANGELOG) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc783-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc783-monsters-title-asterisks/sc783-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` (obviously correct, local to a file you touched) and `Follow-ups:` (left alone) lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
