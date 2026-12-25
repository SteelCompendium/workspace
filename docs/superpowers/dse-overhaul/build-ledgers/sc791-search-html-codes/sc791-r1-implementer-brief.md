# SC-791 round 1: implementer brief

Goal: search results on the site show `<` and `&` as the page does, never `&lt;` or `&amp;`, and `lt` or `amp` finds only pages that contain such a word.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc791-search-html-codes`. Read `L/sc791-decisions.md` first: its facts and rulings are the spec. It replaces the ticket; workers never call the tracker, to read or to post.
- W is `/home/scott/code/steelCompendium/worktrees/sc791-search-html-codes`, branch `sc791-search-html-codes`. You edit only `W/v2/docs/javascripts/sc-search-core.js` and `W/v2/tests/sc-search-core.test.js`. Never write under `/home/scott/code/steelCompendium/workspace/`, which other sessions share, except in L.
- Read `W/v2/AGENTS.md`, and `W/v2/.repo-docs/decisions/2026-09-06-custom-search-worker.md` for why the ranking is as it is. `W/v2` stays on its pin, 86f1b88990; no rebase is needed.
- A built site with the current search code is in `/tmp/claude-1000/s/281410877227/scratchpad/sc785-r1-review/tip/site` (index: `search/search_index.json`, 9,895 docs). Read only: copy it (360 MB) to your scratch folder to serve it. No mkdocs build is needed, because only the script changes.

## Task

1. Fix the core per R1 to R3. The functions involved are `stripTags`, `splitWords`/`tokenize`, `highlight`, `snippet`, `titleTier`, `suggestFor` and `createEngine`. Keep the change small and the public names in the export list, and make clear in names or comments which strings are HTML and which are plain text.
2. Tests in the existing file, in its style. Cover at least: a potency (`M &lt; WEAK`) found by `lt` before and not after; `M < WEAK`, `M<WEAK` and `weak` all find it, and its snippet shows an escaped `<` with "WEAK" highlighted; a title with `&amp;` searched by `am` and by its exact text ("Gods & Religion" gets the exact-title tier); suggestions never offer "amp"; a page whose text is literally `&lt;` (`&amp;lt;` in the index); a text that decodes to `<script>` or `<img onerror=…>` comes back escaped; a snippet cut near an escaped character. Show that they fail on the old code.

## Evidence

Compare old and new code on the built index with a script, and keep it in L as `sc791-compare.cjs`, with paths as arguments:

- For `lt`, `gt`, `am`, `amp`, `M < WEAK`, `M<2`, `Gods & Religion`: number of result groups and hits, the top 5, and the number of hits with a broken code in title or text, old and new.
- For every result of a wide set of queries, `title` and `text` contain no tag but `<mark>` and no `&` except in `&lt;`, `&gt;`, `&amp;`, and with the marks removed they equal a piece of the page's plain text (plus the "…" and the book label).
- For R4: take as queries every distinct page title and every distinct word of three letters or more in the index (sample if this takes over 10 minutes, and say how). List each query whose result pages or order differ, and explain the causes. Snippets may show different text where they used to be cut inside a code or were counted in escaped length; confirm that these are the only snippet differences.
- `node tests/search/bench.cjs --index <index> --gate`, old and new, with the numbers.
- In the browser: serve a copy of the site with the new script in place, run `tests/e2e/search.e2e.cjs` against it (`E2E_BASE`, Brave is at `/opt/brave.com/brave/brave`), and take screenshots at 1440 px of the open search panel for `lt` and `M < WEAK`, old and new: `sc791-r1-lt-before.png`, `sc791-r1-lt-after.png`, `sc791-r1-weak-before.png`, `sc791-r1-weak-after.png`, in L. Expand "more on this page" where it helps show the text. Look at each image.

## Gates

From `W/v2`: `node --check` on the core, `node --test tests/*.test.js` (report the counts, and run it at the base too if something fails).

## Deliverables

- `L/sc791-v2.patch`, made with `git -C W/v2 diff`. Check that it applies to 86f1b88990 and to b890d08a2a (`git apply --check` in a scratch clone or worktree at an absolute path; remove a worktree you add). Then restore the two files in `W/v2`, so that all trees end clean. Commit nothing and push nothing.
- `L/sc791-changelog-bullet.md`: one bullet for `CHANGELOG.md` in the style of the newest ones under `## Unreleased` in `W/CHANGELOG.md`, for a reader of the site. Do not edit CHANGELOG.md itself.

## Working rules, each from a past failure

- Node and python come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record each exit code inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`: a failed `cd` once reset the shared checkout.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc791-r1-impl`. That scratchpad is shared, so apart from the built site above, never wait on or trust a file there that you did not write in this run.
- Run long commands in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you. The local web server is the exception: start it detached on a free port, and stop it by its own PID when done.
- No `rm` with a variable or glob in the path (it can hang on a permission prompt), no `pkill` by pattern.

## Return

Write the full report to `L/sc791-r1-implementer-report.md`, opening with a summary of 10 lines or fewer. If a write is blocked, return the content inline.

Your final text goes to the ticket-owner, not to a person: verdict, measured numbers, the absolute path of every artifact, then `Drive-by fixes:` and `Follow-ups:` lists. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
