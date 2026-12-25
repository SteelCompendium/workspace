# SC-802 round 2: put the Hone Career Skills title fix in

Good work on round 1. I accept your concern and your candidate fix (ledger, R5). It is an existing ticket, SC-799; its text says: "Expected: the title keeps a readable width and the goal text wraps."

1. On W/v2 (still at 86f1b88990), apply SC-796's patch, then make a NEW commit with your candidate rule in `steel-project.css`, then your SC-802 commit on top. Subject of the new commit: `fix(site): keep the project card title readable beside a long goal (SC-799)`. Add a short comment on why the rule is there and why it starts at that width (the shared head goes to one column at or below it). Check that the breakpoint is exactly the complement of the one in `steel-cardhead.css`.
2. Add a check to `tests/e2e/page-titles.e2e.cjs`: at 1280 px and at 600 px, no word of the card's title breaks across lines on Hone Career Skills. It must fail without the rule.
3. Check the rule on every page with a `.pj` card (the 16 project pages, the four rule pages for treasures, both downtime rule pages, the Downtime Projects chapter), at 1920, 1280, 1220, 820, 700, 600, 500, 481, 480 and 375 px, and in print: list every card whose head changes, with its title and goal widths before and after. Expected: Hone Career Skills and Discover Lore only. A title that needs no more room than it had must not move.
4. CHANGELOG: a separate bullet for SC-799, directly below SC-802's. One or two sentences for a reader of the site, naming the three places that card appears (its own page, the Research Project rule page, the Downtime Projects chapter under Books) if you confirm them.
5. Images, same crop: `L/sc802-r2-hone-desktop-before.png` (SC-796 alone, 1280 px, so with the page title and the squeezed card), `L/sc802-r2-hone-desktop-after.png`, `L/sc802-r2-hone-600-after.png`, `L/sc802-r2-discover-lore-600-after.png`. All dark.
6. Your 02fc1e6 site copies are still good: only hand-written files change, so copy those in (`site-before-02fc1e6` stays SC-796 alone). Fetch first; if workspace or steel-etl origin/main moved past c92cc433 or 02fc1e6, tell me in the report rather than rebuilding.
7. Gates again: unit tests, page-titles on both sites, chrome-panel on `site-after-02fc1e6`.
8. Deliver as before: `git format-patch -2 --stdout` into `L/sc802-v2.patch` (both commits in one file, SC-799 first), `git format-patch -1 --stdout` into `L/sc802-workspace.patch`. Check again that they apply on top of SC-796's, on 86f1b88990, on b890d08a2a after the other held patches, and on c92cc433. Then reset the branches to their bases, trees clean, servers stopped.

Report to `L/sc802-r2-implementer-report.md`, summary of 10 lines or fewer first. Same return contract and working rules as round 1.
