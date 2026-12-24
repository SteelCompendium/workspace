# SC-777 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc777-other-summoners-heading-markup/sc777-decisions.md` (cause, measurements, rulings R1 to R4). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc777-other-summoners-heading-markup`, branch `sc777-other-summoners-heading-markup` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W, including the workspace-level `CHANGELOG.md` and `docs/`. Never write under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions, except in this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (13c65d5 when this was written). Two other steel-etl efforts, SC-776 and SC-778, may land meanwhile; use the same base for both builds below and report its sha.
- Read `W/steel-etl/AGENTS.md`, `Build` in `W/steel-etl/internal/site/build.go`, and in `W/steel-etl/docs/site-builder.md` the sections on the Rival Summoner, the Summoner Retainer, class-owned back-links and inline item cards.

## Task

1. In `Build`, move the `augmentRivalSummonerPages` and `augmentSummonerRetainerPages` loops to after `embedItemCards`, next to `augmentClassOwnedBackLinks` (R2).
2. Remove the second `buildLeafCardIndex` walk and give `embedItemCards` the first index, if the full site output is byte-identical with and without the second walk (R4). If it is not, keep the walk and report which files differ and why.
3. Replace `TestBuild_EmbeddedCardsSeeSummonerRetainerAugments` with a `Build`-level test of the new behavior: the container page has no `## Summons`, no `## Advancement Features` and no `sb-backlink`, while the retainer's own page has both sections and the minion's own page has the back-link. Cover a Rival Summoner with a minion too. The test must fail if either pass moves back before embedding; show that for each pass separately.
4. Update every comment that describes the old order or the re-walk as a rule: `build.go` (the early-index INVARIANT and the pass comments), `rival_summons.go`, `summoner_retainer.go`, `cards.go` and `embed_cards.go` where they mention it, and `site-builder.md`, whose class-owned back-links section already explains this timing. Describe what the code does now. Grep for other mentions.
5. One bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors: the Other Summoners chapter under Books no longer shows `## Summons` and `## Advancement Features` as text. The preview cards under them and the "Summoned by" lines are gone from the chapter, which has the full stat blocks right there; the summoners' and minions' own pages under Browse still have them.

No v2 file changes. If one turns out to be needed, stop with NEEDS_CONTEXT.

## Builds and evidence

Make two builds in W: one at the base before your change, one after. For each, from `W/steel-etl`:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the Monsters book is skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then `mkdocs build` in `W/v2` (about 4 minutes). Keep copies of `data`, `v2/docs` and `v2/site` from each build in your scratch folder. `/tmp/claude-1000/s/281410877227/scratchpad/sc346-r2-impl/` has working examples: `build.sh`, `compare.py`, `restore.sh`, the `g-*.sh` gates and `bench.sh`. Copy what you need into your own folder and change every path in it; they point at another worktree.

- Data: identical between builds.
- Docs: expected that `Read/summoner/other-summoners.md` is the only file that differs, by 1 `## Advancement Features` section, 5 `## Summons` sections and 17 `sb-backlink` lines removed, and nothing else. Check by script over all files. Explain anything else.
- Site: list every html page that differs, and compare the search index entry by entry (`/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc346-search-noise/` describes the earlier check; the script `sc346-index-diff.py` is in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc346-search-noise/` if it still exists). No rendered page may show a literal `## ` heading in its text, code blocks excepted.
- Search bench with `--gate` on the new index: it passes at #1 >= 95%; the last run gave 98.4%.
- Screenshots at 1400px wide, light scheme, base and new: on `Read/summoner/other-summoners/`, the Devil Detective card down to the start of its advancement features, and the 1st-echelon Rival Summoner down to its Skeleton. On `Browse/monster/retainer/devil-detective/` and `Browse/monster/rival/1st-echelon/rival-summoner/`, the full page, which must be identical. Serve W's own build on a free port and confirm the page is yours before shooting. Look at each image yourself: spacing between the stat block and the next heading should match the rest of the chapter.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (nothing listed that you touched; run it, do not assume), `go test ./...` (8 packages ok), and `steel-etl validate --scc-stable` (3,110 codes, none changed). If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer and CHANGELOG) as a second commit. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files in v2 with `git -C W/v2 clean -fdq docs site` and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc777-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run, apart from the example scripts named above.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc777-other-summoners-heading-markup/sc777-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If that write is blocked, return the report inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
