# SC-764 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc764-site-links-wrong-page/sc764-decisions.md` (cause and rulings R1 to R4). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc764-site-links-wrong-page`, branch `sc764-site-links-wrong-page` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W. Workspace-level files (`CHANGELOG.md`, `docs/`) also live in W's superproject; never write them under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions. The only thing you write there is this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (0c6b329 when this was written). Other steel-etl efforts are landing today.
- Read `W/steel-etl/AGENTS.md`, `W/steel-etl/docs/site-builder.md`, and the plugin source named in the ledger.

## Task

1. In `steel-etl/internal/site`, make the site builder write every same-folder link in a page body as `./name.md` instead of `name.md`, keeping any `#anchor`. `rewriteSectionLinks` in `build.go` is where most of them come from, but section indexes, landings and cards may write their own. Pick the place, one shared step if that is sound, that covers all of them (R2) and does not disturb code that reads these links during the build: `cardHref`, `dirURL`, `rebaseLinks` and the others that convert `.md` targets to page URLs. Raw HTML `href`s, frontmatter and `data-src` text must come out as before.
2. Some bare links may work today only because the plugin finds their page in another folder. Written as `./`, those would break. Find every bare link whose target is not in its own folder, in the base build, and list them. If there are any, fix each at the code that writes the wrong path; if the right target is unclear, return the list to the owner.
3. Tests, written to fail without the change: a same-folder link, one with an anchor, a link to `index.md`, one that already has a slash (unchanged), external and `#anchor` links (unchanged), and a test at `Build` level that no page body it writes has a link the plugin's `AUTOLINK_RE` matches.
4. Docs: say in `steel-etl/docs/site-builder.md` that same-folder links are written with `./` and why, and put a short comment at the code. Correct anything in W outside v2 that now describes this wrongly. Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, naming a few of the links a reader would have seen open the wrong page.
5. v2: commit nothing there. If you find a hand-written v2 source that has to change, save it as `sc764-v2.patch` in the ledger dir and restore the file.

## Builds and evidence

Compare two full builds: one at the base before your change, one after. For each, from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the Monsters book is skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree). Then run `mkdocs build` in `W/v2` for each (4 to 10 minutes each) and keep both built sites and both `docs` trees in your scratch folder. Build both in the same place, one after the other, so that the paths match.

- Docs source: every changed line differs only by `./` added to bare links, apart from any you fixed under item 2. Report how many links and files changed. Data output: no difference.
- Built HTML: extract every `<a href>` from every page of both builds and compare the resolved targets, link by link. Report every link whose target changed, as page, link text, old target, new target. The review that found this counted 14 wrong links; explain it if your number differs. Report any other difference in the HTML, too.
- Check the new build on its own terms, not only against the old one: every one of these links must open the page in its own folder, and that page must exist. Report the count checked and the count of broken links in both builds, and compare the mkdocs warnings.
- The search index must be the same in both builds, or each difference explained.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (the base lists 9 files; no file you touched may be added), `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable` (2,980 sections). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok, and was 98.2% on the base. If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer, CHANGELOG, docs) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc764-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc764-site-links-wrong-page/sc764-r1-implementer-report.md`, opening with a summary of 10 lines or fewer, and save the list of changed link targets beside it as `sc764-changed-targets.txt`. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
