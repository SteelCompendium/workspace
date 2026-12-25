# SC-802: reviewer brief (rounds 1 and 2 together)

Review two small patches you did not write: `sc802-v2.patch` and `sc802-workspace.patch`. They make the 16 pages under Browse > Projects show the project's name once, on the card. Do they do that, on every page and width, without side effects? The v2 file holds two commits: SC-799 (the title on the Hone Career Skills card was squeezed to one letter per line) and SC-802. Run things rather than only reading.

## Context

- L is `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc802-downtime-project-name-twice`. Read `sc802-decisions.md` (the spec: facts and rulings) first. The task as the author got it is in `sc802-r1-implementer-brief.md`. Form your own view of the diff before you open `sc802-r1-implementer-report.md` and `sc802-r2-implementer-report.md`; the round 2 task is `sc802-r2-fix-brief.md`. Workers never call the tracker.
- The patches go on top of SC-796's (apply the workspace ones with `git am -3`), in `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc796-downtime-project-export-buttons`. SC-796 is reviewed already and is not in scope, except where SC-802 changes it.
- W, `/home/scott/code/steelCompendium/worktrees/sc802-downtime-project-name-twice`, is on its bases (v2 86f1b88990, steel-etl 7142049, superproject 23ce40b1) and must end so: clean, with no commits on its branches. To read the patched tree, use your own scratch `git worktree` of v2.
- Two ready sites, read only: `site-before-02fc1e6` (SC-796 alone) and `site-after-02fc1e6`, both built at steel-etl 02fc1e6, in `/tmp/claude-1000/s/281410877227/scratchpad/sc802-r1-impl`. Confirm that the hand-written files in `site-after-02fc1e6` equal the patched tree before you trust it. steel-etl main has since moved to 7142049 (one career table).

## Questions

1. Is the title gone, and the rule with it, on all 16 pages, and does the name still show on the card at every width, in dark, light and print?
2. Does any other page lose a title it needs? Search the built site for every page where the new selectors match, rather than testing a sample.
3. With the title gone, is anything lost or misplaced: the browser tab title, the breadcrumb, the space above the card, the button plate on touch at 375 and 820 px (it must not cover the breadcrumb or anything else), moving between project pages through site navigation, the site header's title on scroll, links to the page's own heading? The measure is what ability and kit pages do now. A difference from them is a finding; the same behavior as theirs is not.
4. Do the tests guard this? Take the two selectors out, and separately take out only the rule's, and see what fails.
5. Are the comments, DESIGN.md and the CHANGELOG bullet true and complete? Is any text left that says project pages keep their title, or that reserves space for the rule?
6. SC-799's rule: is every project card's title readable, with no word broken, from 481 to 1920 px, also at a larger browser font size, in print, and in the PNG download? Does it move any head that was fine before, here or on other card types? On very small screens (500 and 320 px) one long word may still break; that is known and accepted.
7. Run `node --test tests/*.test.js`, `page-titles.e2e.cjs` and `chrome-panel.e2e.cjs` yourself, on your own build at steel-etl 7142049 with both v2 patches in it. From W/steel-etl: build the binary into your scratch folder, then `<binary> gen --config pipeline.yaml --all`, then `<binary> site --config ../v2/site.yaml` (never pass pipeline.yaml to `site`: that once wiped a working tree). Then put the patches' hand-written files into W/v2 and run `mkdocs build` there (2 to 10 minutes; if it passes the tool limit, start it detached and poll its own log and exit-code file). Copy `W/v2/site` to your scratch folder. Say whether the 16 project pages differ from the 02fc1e6 build. If one check fails once, run it again and report both.
8. Restore W: undo the hand-written files you put in with `git -C W/v2 checkout -- <each file by name>`, then `git -C W/v2 clean -fdq docs site`, `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`, `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`. All trees must end clean.

## Working rules, each from a past failure

- Node and python come from devbox. Write a script file and run `devbox run -c W -- bash <script>`; record exit codes inside the script, because devbox's wrapper loses `$?`, and a pipe into `tail` hides a failure.
- Use `git -C <absolute path>`, never `cd X; git ...`.
- Scratch goes in your own new folder `/tmp/claude-1000/s/281410877227/scratchpad/sc802-review`. The scratchpad is shared: never wait on a file there that you did not write in this run.
- Run gates in the foreground with output redirected to a file, one call each, `timeout` 600000. A job you put in the background will not wake you.
- Do not use `git clean` anywhere but in the two commands above.
- No `rm` with a variable or glob in the path, no `pkill` by pattern. Kill only a PID you have confirmed is yours. Stop your web servers and remove your git worktree when done.
- Apart from that build, change nothing in W; and nothing in the patches, or under `/home/scott/code/steelCompendium/workspace/`, except your report in L.

## Return

Write the report to `L/sc802-reviewer-report.md`, opening with a summary of 10 lines or fewer: READY or NOT READY, then findings by severity, each with file and line, how it fails, and the fix you propose (tried, if it is CSS). Mark which faults exist without the patch too. If the write is blocked, return it inline.

Your final text goes to the ticket-owner, not to a person: verdict, findings, measured numbers, absolute paths of images worth looking at. You cannot message the owner mid-task; if you need an answer, end with `STATUS: NEEDS_CONTEXT` and the question.
