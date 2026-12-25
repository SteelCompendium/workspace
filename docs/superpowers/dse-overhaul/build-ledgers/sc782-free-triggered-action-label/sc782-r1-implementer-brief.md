# SC-782 round 1: implementer brief

Goal: an ability's list card names the same action type as the ability's own page, so a player can see from the list that For the Pack! is a free triggered action. Free maneuvers get the same treatment, on the page as well as the card.

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc782-free-triggered-action-label/sc782-decisions.md` (L below is that folder). Its facts and rulings R1 to R5 are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc782-free-triggered-action-label`, branch `sc782-free-triggered-action-label` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (74bea46 when this was written); same for the superproject (83ad7b1f). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md`.

## Task

1. steel-etl, `internal/site`: implement R1, R2 and R3. Update the comments that describe the label lookup, since `actionByKey` no longer decides the label alone. `singleGrantPhrase` picks up "free maneuver" through `actionInfo`; check what that changes on real pages.
2. Tests, beside the existing ones in `internal/site`:
   - `actionInfo` for every `action_type` value found in the generated pages, linked and plain (`Free [triggered](…)`, `[Free maneuver](…)`, `Free triggered`, …).
   - Through `extractPreviewItem`, the card and the JSON of a free triggered action, a free maneuver, and an ordinary triggered action: label, unchanged group key, and `action_label` absent on the ordinary one.
   Show that the new tests fail without the fix.
3. v2: in `W/v2/docs/javascripts/steel-feature-browser.js`, make `abilityCard` follow R3, escaped like the other fields, and add the field to the item-shape comment at the top. Leave the filter chips alone (R4). The file sets `window.SCBrowse`, so a small node test in `W/v2/tests/` that stubs `window` and calls `SCBrowse.card` should be possible; add one in the style of its neighbors. Save the script and test as `L/sc782-v2.patch` with `git -C W/v2 diff --binary` (include the new file, for example with `git add -N`), confirm it applies to a clean checkout with `git apply --check`, then restore v2. Commit nothing in v2.
4. Docs: check `W/steel-etl/docs/site-builder.md` and `W/v2/.repo-docs/` for text this makes wrong, and fix only that (a v2 doc goes in the patch). Add one bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, for a reader of the site. It covers the list pages and the free maneuvers' own pages, and by R5 not Search & Filter.

## Builds and evidence

Build the data and docs at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.) Then run `mkdocs build` in `W/v2` with your script change in place (4 to 10 minutes). Show:

- The full diff of generated output between base and after. Expected: only the action label on the cards of the free triggered actions and free maneuvers, the label on the free maneuvers' own pages, `action_label` in the Features page JSON, and perhaps a grant phrase. Give counts and name every ability. Name anything else you find. Data files should not change at all, apart from the API files' `generated` timestamp.
- For every ability page, that the card's label equals the page's label. Check this by script over the generated site, not by sample.
- Screenshots at desktop width in L, from the built site served locally: `sc782-r1-list-card.png` (the Beastheart Level 9 list, with the For the Pack! card), `sc782-r1-free-maneuver-page.png` (the Time Bomb page's card), and `sc782-r1-browser.png` (Search & Filter on the Features page, searched for "For the Pack"). In the browser, also confirm that the Action filter's "Triggered Action" chip still finds both kinds, with the count before and after. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each image: the longer label must not wrap badly or push into the title. Check the list card at 390 px wide too, and save that as `sc782-r1-list-card-mobile.png`.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal/site` (no output for files you touched), `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`, and the node tests in `W/v2/tests/*.test.js` with your patch applied. If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-782)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. Save the patch before you restore the script, by naming its files. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc782-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc782-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
