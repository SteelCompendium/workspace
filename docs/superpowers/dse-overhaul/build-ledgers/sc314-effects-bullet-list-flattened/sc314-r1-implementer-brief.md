# SC-314 round 1: implementer brief

Goal: a bullet list in a feature's body keeps one item per line in the published data, and shows as a real bullet list on the two site pages that flatten it today (the Throne of Aan and the War Dog Iron Priest).

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc314-effects-bullet-list-flattened`. Read `L/sc314-decisions.md` first: its facts and rulings R1 to R5 are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- Worktree (W): `/home/scott/code/steelCompendium/worktrees/sc314-effects-bullet-list-flattened`, branch `sc314-effects-bullet-list-flattened` in the superproject and every submodule. Everything you edit is under W, including `W/CHANGELOG.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Start with `git -C W/steel-etl fetch origin` and rebase on `origin/main` (58a0654 when this was written); same for the superproject (f29263fd). Report the shas if they moved. Then read `W/steel-etl/AGENTS.md` and `W/steel-etl/docs/statblocks.md` from line 139 (how `effects[]` is built).

## Task

1. Data: in `W/steel-etl/internal/content`, make `parseStatblockEffects`, `extractOrderedEffects` and `parseRichFeature` keep list items on their own lines (R1, R2, R4). `parseRichFeature` also feeds `body`, `intro` and `trailing`; those get the same treatment. Tier lists ("- **≤11:** …") are not affected.
2. Site: in `W/steel-etl/internal/site`, draw those lists as `<ul>` on featureblock cards and statblock cards (R3), reusing `renderSectionBlock` / `isListBlock`. A `<ul>` cannot sit inside a `<p>`, so the statblock card needs a different wrapper element for a list; keep the class. Cover the same entry kinds (named, cost, bare prose) and `Body` where the text can hold a list. Output for text without a list must stay byte-identical.
3. Tests beside the existing ones, one per parser and one per card renderer: a tight list; a list directly under a prose line with no blank line; an item with a wrapped continuation line; a tier list next to a bullet list; and " - " in the middle of a sentence, which stays as it is. Show that they fail without the fix. Regenerate the statblock golden only if it changes, and say what changed.
4. Docs: a short current-state note in `W/steel-etl/docs/statblocks.md` where `effects[]` is described. One bullet at the top of `## Unreleased` in `W/CHANGELOG.md`, in the style of its neighbors, covering what site readers see and what data users get.

## Evidence

Build at the base and after your change, each from the `steel-etl` folder, and keep both outputs (JSON, YAML, md-dse, `v2/docs`) in your scratch folder:

    steel-etl gen --config pipeline.yaml --all
    steel-etl site --config ../v2/site.yaml

`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree. Show:

- The full diff of generated output, data and docs, base against after. Expected: only whitespace inside the strings in the ledger's facts, in every format, plus the cards on the two pages; the API files' `generated` timestamp also moves. Name every other difference.
- That each changed string has exactly as many "- " lines as the book's list has items. List them: file, item count.
- `python3 -I L/sc314-scan.py <json folder> list` before and after. After, only the ledger's "not lists" and the "- Area" keywords of two siege engines should remain.
- A scan of the generated site pages, after, for any other card that shows a list as "- a - b" text.
- Screenshots from a `mkdocs build` of the after state (4 to 10 minutes), served locally, saved in L: `sc314-r1-throne-before.png`, `sc314-r1-throne-after.png`, `sc314-r1-priest-before.png`, `sc314-r1-priest-after.png`, cropped to the affected cards at 1440 px, plus `sc314-r1-priest-after-390.png`. The before images can come from the live site: https://steelcompendium.io/. `W/v2/.repo-docs/troubleshooting.md` (e2e section) describes the browser setup. Look at each image, and compare the list's indent and spacing with the Judgment ability card's list.

## Gates

`go build ./...`, `go vet ./...`, `gofmt -l` on the files you touched, `go test -count=1 ./...` (all 8 packages ok), `steel-etl validate --scc-stable`. If something fails, run it at the base too and report both.

One steel-etl commit and one superproject commit (pointer and CHANGELOG) whose subject names the steel-etl short sha, both ending in `(SC-314)`. The user's rule is no co-author trailer and no AI attribution in commit messages, and it overrides any harness default; check with `git log --format=%B` and amend if one was added. Before finishing, restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. All trees must end clean. Do not push, land or deploy.

## Working rules, each from a past failure

- Go, node, python and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc314-r1-impl`. That scratchpad is shared, so never wait on or trust a file there that you did not write in this run. Keep the base and after outputs there when you finish: the reviewer will use the base one.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours.

## Return

Write the full report to `L/sc314-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
