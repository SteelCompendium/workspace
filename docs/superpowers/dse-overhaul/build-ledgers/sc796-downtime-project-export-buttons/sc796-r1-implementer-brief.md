# SC-796 round 1: implementer brief

Goal: the 16 downtime project pages (Browse > Projects) get the same button toolbar on their card as ability, trait and stat block pages: permalink, pin, "MD", "PNG".

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc796-downtime-project-export-buttons`. Read `L/sc796-decisions.md` first: its facts and rulings are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- W is the worktree `/home/scott/code/steelCompendium/worktrees/sc796-downtime-project-export-buttons`. Everything you edit is under W, including `W/CHANGELOG.md` and `W/DESIGN.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Bases: steel-etl 58a0654, superproject 8dea3488, v2 86f1b88990. Do not rebase: v2 stays on its pin. Read `W/v2/AGENTS.md`, then the header comments of `W/v2/docs/javascripts/sc-chrome.js` and `W/v2/docs/stylesheets/steel-chrome.css`, which say what adding a family takes.

## Task

1. Add `.pj` as the sixth family (R1): `FAMILIES`, the frame offsets and clip relaxation in `steel-chrome.css` (`.sc-ability` is the model), and `cardKind` in `scc-card-copy-core.js`. The card must look the same as before at rest, round top corners included, in dark and light. Only the page's main card may change; the nine enhancement cards on Imbue Treasure, project cards inside Read chapters and rule pages, and print stay as they are.
2. Tests: `cardKind` in `W/v2/tests/scc-card-copy-core.test.js` (there is a second copy beside the script in `docs/javascripts/`; keep them in step if they are meant to match), and two new pages in `W/v2/tests/e2e/chrome-panel.e2e.cjs`: a one-card project and Imbue Treasure. Show that both tests fail without the fix.
3. Comments and docs that count or list "five" families: the two file headers, `cardKind`, the e2e header, `W/v2/.repo-docs/conventions.md`, and the "Card chrome plate" row in `W/DESIGN.md`. Search for others.
4. One bullet in `W/CHANGELOG.md` under `## Unreleased`, directly below the SC-792 bullet (so that it still applies after another ticket adds one on top), in the style of its neighbors, for a reader of the site. It should say that the permalink and pin buttons moved to the card too.

## Build and evidence

From `W/steel-etl`, build the binary, then `steel-etl gen --config pipeline.yaml --all` and `steel-etl site --config ../v2/site.yaml`. (`--all` is needed or the other books are skipped. Never pass `pipeline.yaml` to `site`: that once wiped a working tree.) Then `mkdocs build` in `W/v2` (about 2 minutes, up to 10). Scripts and stylesheets are copied into `site/` as they are, so later edits need only a copy, and the base version is the same site with the base files. `W/v2/.repo-docs/troubleshooting.md` (browser E2E section) describes serving it and driving Brave with playwright-core. Pick a free port and check that your server serves your folder; the e2e reads `E2E_BASE`.

Show, in a real browser:

- On all 16 pages: one plate, on the main card, holding permalink, pin, MD and PNG, no page strip, and no console errors.
- MD on all 16: the clipboard text equals the stored copy with its links made absolute, and those links resolve on the served site.
- PNG on three pages (Imbue Treasure, one with a table, one short): the file downloads and shows the whole card with no buttons in it. Save them as `L/sc796-r1-png-<page>.png`.
- Permalink copies the page's `/scc/...` link. A pin made on a project page shows the right name on the pins page, and a pin made before the change still shows as pinned.
- The plate appears once after moving from one project page to another through site navigation (instant loading).
- At rest, before and after: the card's pixels are the same in dark and light at 1280 px, on the main card and on one enhancement card. Explain any difference.
- `L/sc796-r1-hover-dark.png` and `L/sc796-r1-hover-light.png` (Imbue Treasure at 1280 px, cursor on the card, from the page's H1 to a little below the card's head), and `L/sc796-r1-mobile.png` (375 px). Look at them: the plate must not cover the H1 or other text.

## Gates

`node --test tests/*.test.js` in `W/v2`, the whole `chrome-panel.e2e.cjs` (all families, `0` FAIL lines), and `node --check` on the scripts you touched. If something fails, run it at the base too and report both. steel-etl should have no change; if you find it needs one, stop and return NEEDS_CONTEXT.

## Delivery (R5)

Nothing may stay on the branches, because a landing pushes them and a v2 push deploys the site.

1. Commit in `W/v2` (hand-written files only, never generated ones) and commit CHANGELOG and DESIGN in `W` (no submodule pointer). Subjects end in `(SC-796)`. The user's rule is no co-author trailer and no AI attribution, and it overrides any harness default.
2. `git format-patch -1 --stdout` each into `L/sc796-v2.patch` and `L/sc796-workspace.patch`.
3. Restore generated files: `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. Never check out all of `v2/docs`: it holds hand-written JS and CSS. Copy `W/v2/site` to your scratch folder first; the reviewer will use it.
4. With the patches saved, `git -C W/v2 reset --hard 86f1b88990` and `git -C W reset --hard 8dea3488`. These two resets are allowed in W only. Then check with `git apply --check` that the v2 patch applies to 86f1b88990 and to origin/main b890d08a2a (use a scratch `git worktree` or an index file, and remove it after), and the workspace patch to 8dea3488. All trees must end clean, on their bases.

## Working rules, each from a past failure

- Go, node, python, mkdocs and just come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc796-r1-impl`. That scratchpad is shared, so never wait on a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. If `mkdocs build` runs past that limit, start it detached and poll its own log and exit-code file.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours, and stop your web server when done.

## Return

Write the full report to `L/sc796-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
