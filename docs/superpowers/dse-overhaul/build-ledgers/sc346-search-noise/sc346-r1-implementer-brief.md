# SC-346 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc346-search-noise/sc346-decisions.md` (cause, measurements, rulings R1 to R4). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc346-search-noise`, branch `sc346-search-noise` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W. Workspace-level files (`CHANGELOG.md`, `docs/`) also live in W's superproject; never write them under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions. The only thing you write there is this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (4335c22 when this was written). Another steel-etl effort (SC-774) may land meanwhile.
- Read `W/steel-etl/AGENTS.md`, `W/steel-etl/docs/site-builder.md` where it covers search and embedded cards, and the search plugin's parser: `/home/scott/code/steelCompendium/workspace/v2/.venv/lib/python3.12/site-packages/material/plugins/search/plugin.py`, class `Parser`. Its skip set is keyed by tag name, which is why the wrapper in `markSearchExcluded` is an `<address>`.

## Task

1. `markSearchExcluded` (steel-etl `internal/site/embed_cards.go`): every `<h1>` to `<h6>` with an `id` inside the wrapped card also gets `data-search-exclude=""`. Ids and everything else about the heading stay. A heading that already has the attribute is left alone. Both callers (`embedItemCards` and the kit card in `cards.go`) go through this function, so both are covered.
2. `writeBookNavAndIndexes` (`internal/site/build.go`): on the section landing and each book landing, the card grid is excluded from search while the page and its `#` title stay indexed (R2). Reuse `markSearchExcluded` if the page then looks and behaves exactly as before; a bare attribute on the `<div class="sc-cards">` does not work, because of the skip set. Check that no CSS or script in `W/v2` depends on `.sc-cards` being a direct child of the content area. If the fix would need a v2 change, stop with NEEDS_CONTEXT.
3. Tests that fail without the change, for: headings with and without an id, one already marked, a heading with other attributes, `<h3 id=…>` text inside escaped code left alone; and both kinds of landing page.
4. Comments and docs: the `markSearchExcluded` and `search_coverage.go` comments, `steel-etl/docs/site-builder.md`, and `W/docs/superpowers/specs/2026-09-23-book-search-gap-fill-design.md` should describe the current behavior where they touch it. One bullet under `## Unreleased` in `W/CHANGELOG.md` in the style of its neighbors, saying what a reader sees: no more blank rows under Downtime Projects, Research Projects and Crafting Projects in search, and a chapter's opening text no longer also returns the book's contents page.
5. v2: commit nothing (R4). Write `sc346-v2.patch` in the ledger dir with new cases for `v2/tests/search/bench.cjs`: NAMED, top 1, for "the beastheart", "the summoner", "draw steel heroes" and "draw steel monsters" to their Read landings; ABSENT for "flow of play" with `loc` and `page` both `Read/heroes/`. Run the bench with the patch applied, then restore the file. `sc345-v2.patch` in `W/docs/superpowers/dse-overhaul/build-ledgers/sc345-search-echelon-lore/` is also waiting and adds lines at the end of the same NAMED list; make yours apply cleanly both with and without it, and test both orders.

## Builds and evidence

Make two builds in W: one at the rebased base before your change, one after. For each, from `W/steel-etl`:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the Monsters book is skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then `mkdocs build` in `W/v2` (about 4 minutes). Keep copies of `data`, `v2/docs` and `v2/site` from the first build in your scratch folder. `/tmp/claude-1000/s/281410877227/scratchpad/sc773-r1-review/` has working examples of the build, mkdocs, bench and screenshot scripts; copy what you need into your own folder and change the paths.

- `python3 <ledger>/sc346-index-diff.py <base site dir> <new site dir>`. Expected: about 60 entries from headings inside embedded cards at the base, 0 after; every removed entry is one of those; nothing added; the only changed entries are the five Read landings, now with title and no text. Explain anything else.
- Data identical between builds. Docs: every differing file differs only by the new attribute or the landing wrapper; check that by script, over all files, not by sample.
- Heading ids in the built HTML: the same set on every page, before and after.
- Search bench with `--gate` on both indexes, unpatched and patched. It passes at #1 >= 95% with all named cases ok; the base gave 98.4%.
- Screenshots at 1400px wide, light scheme, base and new, compared pixel by pixel: `Read/`, `Read/heroes/`, `Browse/rule/downtime/research-project/` and one kit page's index tile (`Browse/kit/`). Expected: identical. Also the search panel with "downtime projects" typed and its "more on this page" list opened, base and new. Serve W's own build on a free port and confirm the page is yours before shooting.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (nothing listed that you touched; run it, do not assume), `go test ./...` (8 packages ok), and `steel-etl validate --scc-stable` (3,110 codes, none changed). If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer, CHANGELOG, docs) as a second commit. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files in v2 with `git -C W/v2 clean -fdq docs site` and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc346-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run, apart from the example scripts named above.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc346-search-noise/sc346-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If that write is blocked, return the report inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
