# SC-772 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc772-enhancement-link-target/sc772-decisions.md` (facts and rulings R1 to R5). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc772-enhancement-link-target`, branch `sc772-enhancement-link-target` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W. Workspace-level files (`CHANGELOG.md`, `AGENTS.md`, `docs/`) also live in W's superproject; never write them under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions. The only thing you write there is this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (f5297a4 when this was written); same for the superproject (f81760fe).
- Read `W/steel-etl/AGENTS.md`, the "Linking Rules" section of `W/steel-etl/docs/linking-guide.md`, and the "Downtime project cards" section of `W/steel-etl/docs/site-builder.md`.

## Task

1. In `W/steel-etl/input/heroes/Draw Steel Heroes.md`:
   - Every `rule.treasure/enhancement` link in Imbue Treasure's own text (after `#### Imbue Treasure`, before the annotation above `##### Imbue Armor`) becomes plain text (R2). Every other one, including the glossary headword, goes to `mcdm.heroes.v1/project/imbue-treasure` (R1). No link to the old code remains. 62 in total; report the split.
   - Annotate `##### Imbue Weapon` as `<!-- @type: rule | @group: treasure | @id: imbue-weapon -->`, placed like the one above `##### Imbue Implement` (R4).
   - Link "Imbue Treasure" in "the Imbue Treasure project" (line 29352, R5).
   - The Imbue Armor and Imbue Implement annotations do not change (R3). With links and annotation comments stripped, the file must be identical to the base.
2. Test: add a corpus test in the style of the existing link tests (`internal/content/class_feature_link_lint_test.go` is one) that fails if a book source links the word "enhancement(s)" to `rule.treasure/enhancement`. Show that it fails on the base source. Leave the test data that uses the old code in `granted_by` alone; that code still exists.
3. Docs, all under W:
   - `steel-etl/docs/rule-term-mapping.md`: the Enhancement row becomes `reuse` with the new target; say in Notes that `rule.treasure/enhancement` remains the code of the Imbue Armor section and is not the target for the word. Update that file's summary counts if they count this row.
   - `steel-etl/docs/linking-reference.md`: the Enhancement row's code, plus a row or note for Imbue Weapon, following how the table treats its neighbors.
   - `docs/scc-log.md`: a dated entry (2026-12-24, SC-772) in the style of the last few. `docs/scc-reference.md` and the SCC summary in `AGENTS.md`: the new registry counts.
   - `CHANGELOG.md`: one bullet at the top of `## Unreleased`, in the style of its neighbors: in the Heroes book the word "enhancement" opened the Imbue Armor page even in the weapon and implement text and now opens Imbue Treasure, which has the general rules; Imbue Weapon now has its own page in the rules list, beside Imbue Armor and Imbue Implement.
   - Correct any other doc or comment this makes wrong (grep for "Imbue Implement" and for the old counts).
4. v2: commit nothing there. If a hand-written v2 source has to change, save it as `sc772-v2.patch` in the ledger dir, restore the file, and say so.

## Builds and evidence

Build the data and docs at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then run `mkdocs build` in `W/v2` on both docs trees (4 to 10 minutes each). Report:

- Registry: exactly one code added (`mcdm.heroes.v1/rule.treasure/imbue-weapon`), none removed or renamed; totals.
- Data and docs: every file that changed, grouped by why, and proof that nothing else in them changed beyond link targets, removed links, the new section's code and page, and lists that now include it. Pay attention to what the new code could change by side effect: abilities or sections nested in Imbue Weapon ("Unarmed Strike Treasures", "Stop Right There", "Nova"), the treasure rules index page, the Crafting Projects page, the Books chapter, and search coverage.
- Built HTML: no link to a missing page anywhere on the site; no link with the text "enhancement(s)" still opens Imbue Armor; `/scc/mcdm.heroes.v1/rule.treasure/enhancement/`, `.../implement/` and `.../imbue-weapon/` each open the right page.
- Any change in `gen` or `mkdocs` warnings, and in the search index.
- Screenshots of the new Imbue Weapon page (top part) and of the treasure rules index page, desktop width, from the built site served locally. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (compare with the base's list; no file you touched may be on it), `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable` (report the section count before and after). Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok, and was 98.2% at the base. If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer, CHANGELOG, docs) as ONE second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc772-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc772-enhancement-link-target/sc772-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
