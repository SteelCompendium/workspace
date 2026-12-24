# SC-774 round 1: implementer brief

## Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc774-monsters-sample-treasure-links/sc774-decisions.md` (facts and rulings R1 to R8). It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W below): `/home/scott/code/steelCompendium/worktrees/sc774-monsters-sample-treasure-links`, branch `sc774-monsters-sample-treasure-links` in the superproject and every submodule. Check `pwd` before any write. Everything you edit is under W. Workspace-level files (`CHANGELOG.md`, `docs/`) also live in W's superproject; never write them under `/home/scott/code/steelCompendium/workspace/`, which is shared with other sessions. The only thing you write there is this ledger dir.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (87e1b87 when this was written); same for the superproject (54cd8fe9). Another effort, sc773, may land in between.
- Read `W/steel-etl/AGENTS.md` and the "Linking Rules" section of `W/steel-etl/docs/linking-guide.md`.

## Task

1. `W/steel-etl/input/monsters/Draw Steel Monsters.md`, line numbers from 87e1b87:
   - The five boxes: Devil Temptations (5587 to 5593), What's In A Hoard? (6661 to 6677), Hag Goodies (12529 to 12531), Manticore Treasures (15243 to 15246), Ogre Lairs (15882 to 15884). Link per R1 to R5.
   - The shambling mound's Alchemical Ingredients list (18713 to 18716), R5. Use the targets the Heroes book uses for the same labels.
   - Find a Cure at 15261, 20040 and 24953, R6.
2. `W/steel-etl/input/beastheart/Draw Steel Beastheart.md`: the names and rule terms of R6.
   Link format: `[text](scc.v1:mcdm.heroes.v1/type/id)`. Take each treasure's code from the generated frontmatter (for example `treasure.2nd-echelon.trinket/evilest-eye`), not from `docs/linking-reference.md`, whose treasure codes are out of date. The displayed text must not change: with links stripped, both sources must be identical to the base. That includes the book's own spellings and the "Warding II armor enhancement" slip.
3. Docs, all under W:
   - `steel-etl/docs/linking-guide.md`: beside "Projects and gods", a short rule for treasures and single enhancements (R2, and R4 as the example of several equal pages).
   - `docs/scc-log.md`: a dated entry (2026-12-24, SC-774) in the style of the last few. No code is added, so the registry counts do not move.
   - `CHANGELOG.md`: one bullet at the top of `## Unreleased`, in the style of its neighbors, for a reader of the site.
4. v2: commit nothing there. If a hand-written v2 source has to change, save it as `sc774-v2.patch` in the ledger dir, restore the file, and say so.

No new Go test is asked for. If a parser drops or changes a field because of a link, stop and report it before changing Go code.

## Builds and evidence

Build data and docs at the base and after your change, each from the `steel-etl` folder, and keep both outputs in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

(`--all` is needed or the other books are skipped; never pass `pipeline.yaml` to `site`, which once wiped a working tree.) Then `mkdocs build` in `W/v2` after your change (4 to 10 minutes). Report:

- The list of every link added: line, text, target. Totals per book.
- `gen` warnings: 0 before and after. Registry unchanged.
- Data and docs: every changed file, and proof that each differs only by the added links. The statblock lines 20040 and 24953 also reach the JSON, YAML and DSE formats; check them there.
- `scripts/link_audit.py --book monsters --terms-from heroes --type treasure` after the change: what is left, and why. The same for `--book beastheart`.
- Built HTML: each added link opens an existing page with the right title. Check it on the five group pages (Devil, Dragon, Hag, Manticore, Ogre), on the Books pages that show the same text, and on the Beastheart page.
- Screenshots at desktop width of the Hag Goodies and Devil Temptations boxes from the built site served locally. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup.

## Gates

`go build ./...`, `go vet ./...`, `go test -count=1 ./...` (all packages ok), `steel-etl validate --scc-stable`. Then the search bench, `W/v2/tests/search/bench.cjs` with `--gate`, on the new build: it passes at #1 >= 95% with all named cases ok. If something fails at the base too, show that with the base's own run.

Commit in steel-etl, then the superproject (pointer, CHANGELOG, docs) as one second commit whose subject names the steel-etl short sha. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log -1 --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`, which holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc774-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.
- Commit after each working step.

## Return

Write the full report to `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc774-monsters-sample-treasure-links/sc774-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
