# SC-769 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc769-links-to-missing-pages/sc769-decisions.md` (cause, measurements, rulings R1 to R3). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc769-links-to-missing-pages`, branch `sc769-links-to-missing-pages` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W. Workspace-level files (`CHANGELOG.md`, `docs/`) also live in W's superproject; never write them under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions. The only thing you write there is this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (fa4403b when this was written). One other steel-etl effort, sc771-rivals-summon-label, is running and may land first.
- Read `W/steel-etl/AGENTS.md`, and in `W/steel-etl/docs/site-builder.md` the "Downtime project cards" section and the parts on links and embedded cards.

## Task

1. Fix the links per R1. Afterward no page has a raw HTML link to a missing page. If any of the 20 pages still has one after the project prose is fixed, it has another cause: find it and fix it if it is in the site builder and small, otherwise report it.
2. Tests, each failing without the fix:
   - unit tests in `internal/site` for a project page, a `rule` page with enhancement projects, and a project card copied into a page at another depth (a chapter, or a rule page in another folder). Cover a link to a sibling page, to another folder, with an `#anchor`, to an `index.md`, and external and `#anchor`-only links, which stay as they are.
   - the real-corpus test of R2. `TestSCCAPIURLs_RealCorpus` in `internal/pipeline/scc_api_urls_test.go` already builds the real site into a temp dir; make both checks use that one build, and keep its skip conditions. The check walks every `.md` page the builder wrote, takes the relative `href`s in its raw HTML (not frontmatter, `<template>` or `<script>` content, or comments), resolves each against the URL folder mkdocs serves the page at, and requires a page or file there. The test copies no hand-written pages from `v2/docs`, so a link to one of those needs a sound answer that is not a list of exceptions. On failure it prints the total and a few examples per page, not 1,688 lines. It also fails if it checked suspiciously few links; the owner's script finds 53,741. That script, `sc769-rawhref.py` in the ledger dir, shows one way to do the check and should agree with yours on the same docs.
3. Docs: in `steel-etl/docs/site-builder.md`, say in the project cards section how these links are written, and mention the new test where a person adding a card renderer would look. Short code comment at the fix. Correct any comment that is now wrong. Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors: what a reader saw (on the downtime project pages, the Downtime Projects chapter, and the Crafting Project, Research Project, Enhancement and Implement rule pages, links such as "project roll" opened a missing page), and that they now open the right page.
4. v2: commit nothing there. If a hand-written v2 source has to change, save it as `sc769-v2.patch` in the ledger dir and restore the file.

## Builds and evidence

Build the docs at the base and after your change, each from the `steel-etl` folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the Monsters book is skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree). Then run `mkdocs build` in `W/v2` on the new docs (4 to 10 minutes) and keep the docs tree and built site in your scratch folder. For the base's built site you may use SC-764's build of fa4403b, `/tmp/claude-1000/s/281410877227/scratchpad/sc764-r1-impl/new3/` (`docs` and `site`, read only), if its `docs` tree is identical to the base docs you generated. Otherwise build the base too.

Report:

- Docs: the files that changed, and that in each only link targets in raw HTML changed. Data output: no difference.
- Built HTML: extract every `<a href>` from every page of both sites and compare the resolved targets link by link. Give the number whose target changed, split into those whose old target was missing and those whose old target was a real page but the wrong one (R3; list all of these with page, link text, old and new target).
- For every changed link, the new target must be the page the project's markdown source names, not merely a page that exists. Check this against the md-linked source and report the count checked and any mismatch.
- Links to missing pages over the whole built site: 1,688 before, 0 expected after.
- Any `#anchor` on a changed link must exist on its target page.
- Any other HTML difference, any difference in the search index, and any change in the mkdocs warnings.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (the base lists 9 files; no file you touched may be added), `go test -count=1 ./...` (all packages ok; report the time for `internal/pipeline` before and after), `steel-etl validate --scc-stable` (2,980 sections at fa4403b). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok, and was 98.2% at the base. If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer, CHANGELOG, docs) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc769-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run, apart from the SC-764 build named above.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc769-links-to-missing-pages/sc769-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
