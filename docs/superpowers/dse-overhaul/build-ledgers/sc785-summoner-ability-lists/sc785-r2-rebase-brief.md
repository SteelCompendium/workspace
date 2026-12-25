# SC-785 round 2: rebase brief

SC-783 landed after round 1. Rebase onto it and show that the result still holds. The round 1 brief (`sc785-r1-implementer-brief.md` in this folder) still applies: paths, working rules, commit rules, cleanup and return format. Scratch goes in a new folder, `/tmp/claude-1000/s/281410877227/scratchpad/sc785-r2-impl`.

1. Fetch, then rebase `W/steel-etl` onto `origin/main` (cb77815) and the superproject `W` onto `origin/main` (efd981cf). If either has moved again, use the newer one and report it. No steel-etl file overlaps. In `W/CHANGELOG.md` keep both bullets, SC-785's on top. The superproject pointer must be the rebased steel-etl commit, and the commit subject must name its new short sha.
2. Fix any review findings listed at the end of this file, in the same commits.
3. Generate data and docs at the new base cb77815 and at the tip, and diff them. Expected: the same 10 distances on the two Summoner list pages and nothing else, apart from the API files' `generated` timestamp. No `mkdocs build` and no new screenshots.
4. In the generated docs at the tip, search every page for an HTML entity with a tag inside it (such as `&#<b>39</b>;`), since SC-783 changed how card text is rendered. Expected: none.
5. Run all the round 1 gates on the rebased tip.

Report to `sc785-r2-implementer-report.md` in this folder, summary first, with the output of `git range-diff` for both repos. Do not push.

## Review findings to fix

1. The CHANGELOG bullet describes damage that readers never saw. The live pages show 14 and 4 intact cards; only the distance text was wrong. The scrambled layout appears only in builds with an older Python, such as devbox's 3.12.8. Replace the bullet with:

   > - **Site: the Summoner's ability lists now read "Summoner's Range".** On Browse > Features > Abilities > Summoner, ten cards on the Level 1 and Level 3 pages, such as Call Forth and Cavalry Call, showed the distance as `Summoner&#39;s Range` (SC-785)

2. For the same reason, no commit message or code comment should say that the card breaks. steel-etl subject: `fix(site): show "Summoner's Range" on ability list cards, not its HTML code (SC-785)`. Superproject subject: `bump steel-etl to <sha>: show "Summoner's Range" on ability list cards, not its HTML code (SC-785)`. In the `boldNums` comment, end the last sentence at "breaks the entity (SC-785)."

Out of scope, already filed: the Python versions, search highlighting, and the buttons over the page title.
