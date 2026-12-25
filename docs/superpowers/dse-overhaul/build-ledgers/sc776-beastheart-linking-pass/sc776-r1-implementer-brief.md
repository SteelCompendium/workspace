# SC-776 round 1: implementer brief

Goal: a reader of the Beastheart book can click its rules terms the way a reader of the Heroes book can. You add the missing links to one Markdown source, in every rules section, without changing a word of its text.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc776-beastheart-linking-pass/sc776-decisions.md` (facts and rulings R1 to R9). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc776-beastheart-linking-pass`, branch `sc776-beastheart-linking-pass` in the superproject and every submodule. Everything you edit is under W, including the workspace-level files (`W/CHANGELOG.md`, `W/docs/`). Never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except in this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (13c65d5 when this was written); same for the superproject (687bae91). Two other efforts, sc777 and sc778, may land in between; neither edits the Beastheart source.
- Read `W/steel-etl/AGENTS.md` and all of "Linking Rules" in `W/steel-etl/docs/linking-guide.md`. Targets: `W/steel-etl/docs/linking-reference.md` for Heroes terms, and `sc776-term-rates.tsv` in the ledger dir for how each book links each term.

## Task

1. Link `W/steel-etl/input/beastheart/Draw Steel Beastheart.md` from line 268 to the end, by R1 to R6.
   - When a term or a construction is unclear, look at how the Heroes source treats the same one (the Fury and Tactician sections are the closest match) and do that.
   - Judge each instance in its sentence. A script may propose links, but words such as strike, charge, turn, edge, cover, line, size, combat, might, nature, hide and track are often plain English here. The guide's test is: would the page the link opens explain the word as it is used in this sentence?
   - Link the whole term, not a part of it: "free triggered action", "temporary Stamina", "recovery value", "damage immunity". The TSV counts overlapping terms separately, so it is a guide to the convention and not a to-do count.
   - Before you link the tables and headers of the companions' own abilities (R3), link one, build, and compare its data. Decide from that.
   - Work section by section and commit after each: class introduction and level 1, companions, companion rules to level 1 abilities, levels 2 to 5, levels 6 to 10, rewards, perks.
2. When the pass is done, run `python3 W/steel-etl/scripts/link_audit.py --book beastheart` with and without `--terms-from heroes` (its `--help` lists the options), and your own search for the terms in the TSV. For each term still plain somewhere, be able to say why.
3. Docs, under W:
   - `steel-etl/docs/beastheart-linking-reference.md` (R7), in the style of `summoner-linking-reference.md` but short: the rulings of R5 as rules, and the own terms with codes. Add it to `steel-etl/docs/index.md`, and point to it from the first paragraph of `linking-guide.md`. In the guide, change a rule only if this pass showed it missing or wrong; add no dated note.
   - `docs/scc-log.md`: a short dated entry (2026-12-24, SC-776) at the end, in the style of the last few. No code is added, so the registry counts do not move.
   - `CHANGELOG.md`: one bullet at the top of `## Unreleased`, in the style of its neighbors, for a reader of the site.
4. Commit nothing in v2. No Go change is expected. If a link makes a parser, card or page drop or change something, stop and report it before changing Go code.

## Builds and evidence

Build data and docs at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then `mkdocs build` in `W/v2` after your change (4 to 10 minutes). Show:

- With links stripped, the source is identical to the base.
- `gen` warnings: 0 before and after. Registry unchanged.
- With links stripped, every generated data file (all formats) and every generated site page is identical to the base. The API files also carry a `generated` timestamp. Name every other difference: a field that vanished, a card that lost a line, a changed search text. Index cards are the likely place, since SC-775 lost two card lines this way.
- For the fields that Heroes keeps free of links in JSON and YAML (names, keywords, costs, stat grids), Beastheart keeps them free of links too.
- Built HTML: every link in the book opens an existing page with the right title, in Browse and in Books.
- A TSV in the ledger dir of every link added or retargeted: line, text, target. Totals by target.
- Screenshots at desktop width in the ledger dir, from the built site served locally: Feral Strike or another ability with a power roll, the Precious Collar page, one companion page, and the matching index cards. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup.

## Gates

`go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok (98.4% on the SC-775 landing). If something fails at the base too, show that with the base's own run.

The steel-etl commits may stay as one per section. The superproject gets one commit (pointer, CHANGELOG, docs) whose subject names the final steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check every commit with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc776-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc776-beastheart-linking-pass/sc776-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. Include the judgment calls you made that the rulings do not settle, with a line number each. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
