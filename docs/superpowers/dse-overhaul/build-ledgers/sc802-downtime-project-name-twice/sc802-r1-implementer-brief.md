# SC-802 round 1: implementer brief

Goal: the 16 pages under Browse > Projects (`/Browse/project/<name>/`) show the project's name once, on the card. Today the page title and a rule stand above a card with the same title.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc802-downtime-project-name-twice`. Read `L/sc802-decisions.md` first: its facts and rulings are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- W is the worktree `/home/scott/code/steelCompendium/worktrees/sc802-downtime-project-name-twice`. Everything you edit is under W, including `W/CHANGELOG.md` and `W/DESIGN.md`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- P is `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc796-downtime-project-export-buttons` (read only). It holds SC-796's two patches, which your work goes on top of.
- Bases: superproject f29263fd, v2 86f1b88990. Do not rebase. Read `W/v2/AGENTS.md`.

## Task

1. `git -C W/v2 am P/sc796-v2.patch` and `git -C W am P/sc796-workspace.patch`. Your work is one new commit on top in each.
2. In `W/v2/docs/stylesheets/steel-project.css`, hide the H1 and the rule with the two adjacency selectors the other card styles use (top of `steel-kit.css` and `steel-traits.css`), with a short comment in their style.
3. In `steel-chrome.css`, remove the extra touch space SC-796 reserves for `.pj` (two `margin-top: max(3.1em, 58px)` rules and the comment paragraph on them), so that project cards use the same space as the other families.
4. Correct everything that says project pages keep or show their title or rule. Known places: `scc-card-copy.js` header, `chrome-panel.e2e.cjs` comments, the copy-link row in `W/DESIGN.md`. Search for others. Where SC-796 only reworded a sentence to make an exception for project pages, put the plain sentence back.
5. Tests. In `tests/e2e/page-titles.e2e.cjs` add Fishing and Imbue Treasure (hidden), and as guards the pages whose title must stay: `Browse/project/`, `Browse/rule/treasure/enhancement/`, `Browse/rule/downtime/crafting-project/`, `Read/heroes/downtime-projects/`. In `chrome-panel.e2e.cjs`, SC-796 added code to measure the rule's diamond; it exists only for project pages, so remove it if no page in the list shows a rule above its card any more. Keep the tablet run and every other check.
6. One bullet in `W/CHANGELOG.md` directly below SC-796's bullet, one or two sentences in the style of its neighbors, for a reader of the site.

## Build and evidence

No pipeline or mkdocs build is needed: this is CSS, comments, tests and docs. A full site built at the same steel-etl commit with SC-796 in it is at `/tmp/claude-1000/s/281410877227/scratchpad/sc796-r1-impl/site-fix` (read only). Copy it twice into your scratch folder, as `site-before` and `site-after`. Check that every hand-written script and stylesheet in it equals the one in W/v2 after step 1, and copy over any that differ. Then put your changed files into `site-after`. `W/v2/.repo-docs/troubleshooting.md` (browser E2E section) describes serving a site and driving Brave with playwright-core. Pick free ports, and check that each server serves your folder.

Show, in a real browser:

- On all 16 pages, before and after, at 1280, 820 (touch) and 375 px (touch): is the H1 shown, is the rule shown, how many times does the name appear as visible title text, the gap from the page's breadcrumb (or whatever is last above the card) to the card, and on touch whether the button plate overlaps anything above it. A table in the report.
- The browser tab title is unchanged, and the card looks the same as before apart from its position.
- For comparison, the same gap on an ability page and a kit page at the three widths. Project pages should match their family, or the report should say by how much they differ.
- Print (emulated print media) on Fishing: the name still prints, on the card.
- The five pages with project cards further down, and the Projects index, still show their title.
- Images, before and after, of the top of the Fishing page: `L/sc802-r1-desktop-before.png`, `L/sc802-r1-desktop-after.png` (1280 px, dark), `L/sc802-r1-phone-before.png`, `L/sc802-r1-phone-after.png` (375 px, dark), and `L/sc802-r1-desktop-after-light.png`. Same crop for each pair. Look at them yourself.

## Gates

- `node --test tests/*.test.js` in `W/v2`: expect 121 of 121.
- `page-titles.e2e.cjs` on `site-after`: all pass. On `site-before` your two project cases must fail and nothing else.
- `chrome-panel.e2e.cjs` on `site-after`: 0 FAIL (418 PASS with SC-796 alone; explain any other count).
- `node --check` on scripts you touched.

## Delivery

Nothing may stay on the branches, because a landing pushes them and a v2 push deploys the site.

1. One commit in `W/v2` and one in `W` (no submodule pointer), subjects ending in `(SC-802)`. The user's rule is no co-author trailer and no AI attribution, and it overrides any harness default.
2. `git format-patch -1 --stdout` each into `L/sc802-v2.patch` and `L/sc802-workspace.patch`.
3. With the patches saved, `git -C W/v2 reset --hard 86f1b88990` and `git -C W reset --hard f29263fd` (allowed in W only). Both trees must end clean.
4. In a scratch `git worktree` of v2 at origin/main b890d08a2a, check that these apply in order with `git am`: sc345-v2, sc346-v2, sc782-v2, sc791-v2, sc796-v2, sc802-v2 (find the first four with `find /home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers -name '*-v2.patch'`), and that sc796-v2 then sc802-v2 apply alone. Remove the scratch worktree after.

## Working rules, each from a past failure

- Node and python come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc802-r1-impl`. That scratchpad is shared, so never wait on a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours, and stop your web servers when done. Leave the two site copies in place for the reviewer.

## Return

Write the full report to `L/sc802-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, shas, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
