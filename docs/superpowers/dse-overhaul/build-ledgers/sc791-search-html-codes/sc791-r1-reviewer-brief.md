# SC-791 round 1: reviewer brief

You are the independent reviewer of a small change you did not write: one script and its tests. Decide whether it is ready, by running it as well as reading it. Match the effort to the size.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc791-search-html-codes`. Read `L/sc791-decisions.md` first: the goal, the facts and the owner's rulings. It replaces the ticket; workers never call the tracker, to read or to post. `L/sc791-r1-implementer-report.md` is the author's account: treat it as claims to check.
- The change is `L/sc791-v2.patch`, for the v2 repo at 86f1b88990 or b890d08a2a. It is deliberately not committed. W is `/home/scott/code/steelCompendium/worktrees/sc791-search-html-codes`; `W/v2` is at 86f1b88990 without the patch. Make a clone of `W/v2` in your scratch folder and apply the patch there. Leave W and its trees as you found them, and never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- A built site with the old search code is in `/tmp/claude-1000/s/281410877227/scratchpad/sc785-r1-review/tip/site` (index: `search/search_index.json`). Read only: copy it to change it.

## What to find out

1. Can anything the worker returns put markup other than its own `<mark>` into the page? The page inserts `title` and `text` as HTML. Try indexed texts and titles that decode to tags, attributes, half-open tags and double-escaped codes, and queries that contain them. Check every path that returns a title or text: matches, the page entry added at score 0, book labels, the OR fallback, suggestions.
2. Does each result show what the page shows? Look for characters lost, doubled or still shown as a code, above all around `<`, `>` and `&`, at both ends of a snippet, and where highlighted terms meet a symbol.
3. Is search for ordinary words unchanged (R4)? Compare old and new with your own script and your own choice of queries, not the author's script. Explain each difference.
4. What do real potency searches give now (`M < WEAK`, `M<2`, `a < 3`, `r < strong`), and is it what a player would want? Also try what Material's page script does to the typed query before the worker gets it (the bundle is in the built site's `assets/javascripts/`): quotes, `+`, `-`, trailing `*`. Say which faults there are older than this change.
5. Do the new tests fail on the old code, and would they catch a missing escape and a wrong decode order? Check by breaking the new code.
6. Is `L/sc791-changelog-bullet.md` true and clear for a reader of the site?
7. Look at the author's screenshots in L, and check one search yourself in the browser.

## Gates

`node --test tests/*.test.js`, `node tests/search/bench.cjs --index <index> --gate` (old and new numbers), and `tests/e2e/search.e2e.cjs` with `E2E_BASE` on a copy of the site that has the new script (Brave: `/opt/brave.com/brave/brave`).

## Working rules, each from a past failure

- Node and python come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc791-r1-review`. That scratchpad is shared, so apart from the built site above, never wait on or trust a file there that you did not write in this run.
- Run long commands in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. The local web server is the exception: start it detached on a free port, and stop it by its own PID when done.
- Write scripts with the Write tool, not heredocs, use literal absolute paths, and keep each Bash call to one plain step. The author's compound call (copy the site, start the server, write a script) hung for 47 minutes on a permission prompt.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern.

## Return

Write the full report to `L/sc791-r1-reviewer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline. Your final text goes to the ticket-owner, not to a person: the verdict (ready, or fix first), then each finding with severity, file:line, the case where it goes wrong and the fix you would make, then what you ran with its numbers, and the absolute path of every artifact. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
