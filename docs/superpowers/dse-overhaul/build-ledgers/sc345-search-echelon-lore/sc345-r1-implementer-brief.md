# SC-345 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc345-search-echelon-lore/sc345-decisions.md` (cause, measurements, rulings R1 to R4). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc345-search-echelon-lore`, branch `sc345-search-echelon-lore` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W. Workspace-level files (`CHANGELOG.md`, `docs/`) also live in W's superproject; never write them under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions. The only thing you write there is this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (f1db0fd when this was written). Other steel-etl efforts are landing today.
- Read `W/steel-etl/AGENTS.md`, and `W/steel-etl/docs/site-builder.md` on group landings.

## Task

Book prose inside the `### Demons-1st Echelon` style sections (demon, rival, undead, war-dog) must appear on the group's Browse landing, so that search finds it there.

1. `internal/content/monster.go`, `MonsterParser.Parse`: the group body must include, in document order, each `@type: monster-group` child's heading, its own body and its untyped descendants. It must not include statblocks or featureblocks, which have their own pages. `FullBodySource` has other callers whose output must not change.
2. `internal/site` (`mergeGroupLanding` in `build.go`, `buildMonsterGroupContent` in `bestiary_cards.go`): on the landing, each echelon's prose goes under the existing generated `## Nth Echelon` heading, above that echelon's cards, and the book's own `### Demons-1st Echelon` heading is not repeated. Ruling R2 defines where each echelon's part ends. If an echelon in the prose has no matching card section, or the reverse, no text may be lost.
3. Sub-headings (`#### Mummies`), callouts ("Vampires and Sunlight", "Customizing Rivals") and links must render on the landing as they do on other landings. Links must resolve from the landing's location.
4. The echelon sub-pages stay cards only (R3). Search coverage code keeps its behavior (R1).
5. Tests, written to fail without the change: the parser body (echelon prose in, statblock and featureblock text out); the landing (prose under the right echelon and above its cards, the Bonecage/Lithgekh case, no repeated heading); a flat group such as goblin unchanged.
6. Docs: the `search_coverage.go` header comment, `steel-etl/docs/site-builder.md`, `W/docs/superpowers/specs/2026-09-23-book-search-gap-fill-design.md` and any other place `grep -rn SC-345` finds under W, except v2, still say this gap is deferred. Correct them to the current state. Add one bullet under `## Unreleased` in `W/CHANGELOG.md` in the style of its neighbors, saying what a reader can now find and where, and that the unified data's group pages carry the text too.
7. v2: commit nothing there (R4). Write `sc345-v2.patch` in the ledger dir with (a) the corrected `v2/site.yaml` comment that mentions SC-345 and (b) named cases in `v2/tests/search/bench.cjs` for three phrases from the restored text, each expecting its landing. Then restore those two files.

## Builds and evidence

The deployed docs were built from an older steel-etl, so compare two builds made in W: one at the rebased base before your change, one after. For each:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(run from `W/steel-etl`; `--all` is needed or the Monsters book is skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree). Keep a copy of `data/data-unified` and `v2/docs/Browse` + `v2/docs/Read` from the first build in your scratch folder.

- `git diff --no-index` of the two builds, for data and for docs. Expected: only the four groups' pages change, plus whatever index or search metadata follows from them. Explain every other file that differs.
- `python3 <ledger>/sc345-gap-measure.py W/v2/docs --list` on both builds. On the older docs it gave 82 blocks for `Read/bestiary/monsters.md`; the target after the change is 0. The 30 blocks on other pages are expected to stay.
- The restored text must not be in search twice: its Read headings are still excluded, and the echelon sub-pages do not carry it.
- `mkdocs build` in `W/v2` (about 4 minutes), then the search bench with `--gate` and your named cases applied. The gate passes at #1 >= 95% with all named cases ok. Run the bench on the unpatched state too if a named case fails, so an existing failure is not blamed on this change.
- Screenshots of the built demon and undead landings at 1400px wide, light scheme, each showing an echelon heading, its prose and the start of its cards; and one of the search panel with "vampires and sunlight" typed. Serve W's own build on a free port and confirm the page is yours before shooting.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (nothing listed that you touched), `go test ./...` (all packages ok), and `steel-etl validate --scc-stable` (no codes changed). If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer, CHANGELOG, docs) as a second commit. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files in v2 with `git -C W/v2 clean -fdq docs site` and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder under `/tmp/claude-1000/s/281410877227/scratchpad/`, named `sc345-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc345-search-echelon-lore/sc345-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If that write is blocked, return the report inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
