# SC-796 round 1: reviewer brief

You are the independent reviewer of a small website change you did not write. Decide whether the two patches are ready to hand to Scott, by running them as well as reading them. Match the effort to the size: one more card family for an existing toolbar (a few lines of JS and CSS), a fix to the PNG export that reaches every card family, tests, docs and a CHANGELOG bullet.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc796-downtime-project-export-buttons`. Read `L/sc796-decisions.md` first: the goal, the facts and the owner's rulings. It replaces the ticket; workers never call the tracker, to read or to post. `L/sc796-r1-implementer-report.md` is the author's account: treat it as claims to check.
- What to review: `L/sc796-v2.patch` (on v2 86f1b88990) and `L/sc796-workspace.patch` (on workspace 8dea3488). They are not on any branch, on purpose (R5).
- W is `/home/scott/code/steelCompendium/worktrees/sc796-downtime-project-export-buttons`, clean on its bases. You may apply the v2 patch in `W/v2` to work with it, but leave W as you found it: no commits, clean trees, original HEADs. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- The author's built sites are `/tmp/claude-1000/s/281410877227/scratchpad/sc796-r1-impl/site-fix` and `site-base`. Confirm that their scripts and stylesheets equal the patched and the base files, then use them instead of building again. Leave them unchanged; copy one if you need to edit it.

## What to find out

1. Does the toolbar work on all 16 project pages, in a real browser: permalink, pin, MD, PNG, keyboard focus, touch and narrow widths, print, dark and light, and after moving between pages through site navigation? Try widths between phone and desktop too.
2. Does relaxing the card's `overflow: hidden` let anything out: wide tables, the head's background at the round corners, the diamond under the head, long names? Compare the card at rest before and after, on pages with tables and on Imbue Treasure.
3. Did anything change where it should not: project cards that are not a page's main card (the enhancement cards, Read chapters, rule pages, index pages), and the five existing families? Look for other code or CSS that treats project pages as plain pages, or that depends on the page strip being there.
4. Does the plate cover the H1, the rule or other text when it shows? Project pages keep a visible H1, which the other families hide.
5. Are the copied Markdown and the PNG file right for a reader? Open a few.
6. Do the new tests fail when the fix is taken out? Run the whole `chrome-panel.e2e.cjs` and the unit tests (`node --test tests/*.test.js`) with the patch applied.
7. Do both patches apply with `git am`, also on v2 origin/main b890d08a2a? Are the commit messages free of co-author trailers and AI attribution (the user's rule)? Are the CHANGELOG bullet, the comments and the docs true and clear, and is any count of "five" families left?

8. The PNG fix (`sc-export.js`, `steel-export.css`) changes the download on every card family. Compare before and after for each family that has the button, a page with a wide table and a phone-width download included. Is it better everywhere, and is what the CHANGELOG says about it true?
9. The author reports two older faults: on Hone Career Skills at 1280 px the card title wraps one letter per line, and a project page printed from the dark scheme has very pale body text. Confirm each at the base, and say which other pages have it.

If a fault is older than this change, say so and show it at the base. The rulings in the ledger are settled, but say so if one of them turns out badly in the browser.

## Working rules, each from a past failure

- Go, node, python and mkdocs come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure. `W/v2/.repo-docs/troubleshooting.md` (browser E2E section) describes driving Brave with playwright-core.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc796-r1-review`. That scratchpad is shared, so apart from the author's site, never wait on or trust a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern. Kill only a PID you have confirmed is yours, and stop your web server when done.
- If you must clean `W/v2`, never check out all of `docs/`: it holds hand-written JS and CSS.

## Return

Write the full report to `L/sc796-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline. Your final text goes to the ticket-owner, not to a person: the verdict (ready, or fix first), then each finding with severity, file:line, the case where it goes wrong and the fix you would make, then what you ran with its numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
