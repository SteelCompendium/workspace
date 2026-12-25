# SC-781 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc781-implement-keyword-raw-link/sc781-decisions.md` (cause, facts, rulings R1 to R4). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc781-implement-keyword-raw-link`, branch `sc781-implement-keyword-raw-link` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W, including the workspace-level `CHANGELOG.md`; never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (74bea46 when this was written); same for the superproject (83ad7b1f). Record the bases you used, and build base and tip from the same one.
- Read `W/steel-etl/AGENTS.md` and the `cards.go` part of `W/steel-etl/docs/site-builder.md`.

## Task

The ticket: "On the list page for leveled implements, the first keyword tag on the cards shows Markdown source instead of the word. Example: Browse > Treasures > Leveled > Implement. The tag on Abjurer's Bastion reads `[Implement](../../../rule/treasure/implement.md)`. Chaldorb and Ether-Fueled Vessel show the same. Expected: the tag reads "Implement"." "The other treasure lists should be checked for the same fault."

1. R1: in `W/steel-etl/internal/site/cards.go`, `tagsBlock` runs each tag through `stripMD` before escaping. Update its comment, or add one, in a line or two.
2. Tests, shown to fail on the base code: a treasure card with keywords `'[Implement](../../../rule/treasure/implement.md)'` and `Magic` taken through the real index path, giving the tags "Implement" and "Magic" and no `](` on the card. Also a guard that plain tags, and one with `&` or `'`, come out as before.
3. `W/CHANGELOG.md`: one bullet at the top of `## Unreleased`, in the style of its neighbors, ending in `(SC-781)`. Say what a reader sees, name the page and the number of cards.
4. `site-builder.md`: only if it says something this change makes wrong.
5. v2: change and commit nothing there. If you find that a hand-written v2 source has to change, stop and return `STATUS: NEEDS_CONTEXT`.

## Builds and evidence

Build base and tip yourself, from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then run `mkdocs build` in `W/v2` for each (4 to 10 minutes). Copy each result to your scratch folder. Report:

- Data: no file differs from the base.
- Docs: compare every file and list every changed line. The owner expects five tags on `Browse/treasure/leveled/implement/index.md` and nothing else.
- R3 scan of the tip's built HTML: parse each page and list every place where the text a reader sees, or a `title`, `alt`, `data-` or `aria-` attribute, contains a Markdown link (`](`), leaving out `script`, `style` and `code`. Do the same for the titles and text in `search_index.json`, and for the JSON data islands the browse pages load. Report count, page, class of the element and one example per kind. Do not fix these; list them under `Follow-ups:`. Say how many treasure list pages the scan covered.
- Screenshots at desktop width of `Browse/treasure/leveled/implement/` from the built site served locally, base and tip, showing Abjurer's Bastion and Chaldorb. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each one yourself before reporting it.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (compare with the base's list; no file you touched may be on it), `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable` (3,110 codes, the same as the base). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok; the last run on main was 98.4%. If something fails, show whether it fails on the base too.

Commit in steel-etl, then the superproject (pointer, CHANGELOG) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc781-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc781-implement-keyword-raw-link/sc781-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` (obviously correct, local to a file you touched) and `Follow-ups:` (left alone) lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
