# SC-766 implementer report, round 1

**DONE.** steel-etl `52926cb`, workspace `d751b8ef` (CHANGELOG only). Not pushed, no pointer bump, no v2 commit.
Bases unchanged after fetch: steel-etl origin/main ec86f60, workspace origin/main 2bb00c85 (no rebase).
Gates: build 0, vet 0, gofmt -l empty on touched files, `go test -count=1 ./...` 8 packages ok, gen WARN 0 (before and after).
Build diff: data identical; v2/docs differs in exactly `Browse/monster/rival/index.md`, +28/-0 lines = 4 folder cards, counts 3, 3, 4, 4.
All 4 hrefs resolve (pages exist; HTTP 200 on own mkdocs build).

## Change
- `steel-etl/internal/site/bestiary_cards.go`: new `groupFolderContents(dir, relPrefix, files, subdirs)` (featureblocks,
  statblocks, subfolder folder cards), used for the group's own dir and for each echelon. `groupSubdirCards` takes
  `relPrefix`; href is prefixed, icon and count are read from `dir/relPrefix/<d>`. Doc comments updated.
- `bestiary_cards_test.go`: `TestMonsterGroupContent_EchelonSubfolder`. On the old code it fails only on the group-page
  assertion (bestiary_cards_test.go:320, "want one folder card..."); the echelon-page assertions pass on old code.
- `steel-etl/docs/site-builder.md`: `buildMonsterGroupContent` paragraph.
- `CHANGELOG.md` (workspace): one bullet at the top of `## Unreleased`.

## Build verification
- BEFORE (ec86f60) and AFTER (52926cb): `gen --config pipeline.yaml --all`, `site --config ../v2/site.yaml`; gen/site exit 0, WARN 0.
- `diff -rq` data: no differences (no timestamp differences either).
- Each group-page card body is identical to the card on that echelon's own page (only the href differs: `summoner/`).
  Counts equal the files in each `summoner/minion/` (3, 3, 4, 4). Echelon pages and `summoner/` pages unchanged.
- Screenshot: 1400x900, scheme `default` (light), own `mkdocs build` served on 127.0.0.1:8766, served page byte-identical to
  own `site/` file, server stopped by PID. Licensed fonts were not fetched, so body text is the fallback face.

## Cleanup
steel-etl, v2 and steelCompendium.github.io: `git status` clean. Workspace shows only ` M steel-etl` (unbumped pointer).
Beyond the brief's restore commands:
- `git -C W/steelCompendium.github.io clean -fdq docs/api/v1/`: gen left 12 untracked
  `resolve/mcdm.heroes.v1/feature.conduit.level-4/*.json` files (the tree was clean before my first gen).
- `git -C W/v2 checkout -- devbox.lock`: my `devbox run` in v2 bumped a python plugin_version (0.0.4 -> 0.0.5).
The mkdocs build (332 s) was moved to the background by the harness after 180 s; I blocked on its PID until exit 0.

## Evidence
- LEDGER/sc766-rival-index.diff
- LEDGER/sc766-rivals-after.png
- /tmp/claude-1000/s/281410877227/scratchpad/sc766-impl-r1/{before,after}/{docs,data} (kept), before-gen.log, after-gen.log,
  gates.out, redtest.out, mkdocs.log

Drive-by fixes: none.

Follow-ups: none for this change. (The two cleanup items above come from the org-site pin lagging generated output and
devbox version churn.)
