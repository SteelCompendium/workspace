# SC-314 round 2: rebase and two small additions

The review passed your round 1. The ledger (`L/sc314-decisions.md`, end of file) has the new rulings. L, W, the gates, the restore commands and the working rules are those of `L/sc314-r1-implementer-brief.md`. Use a new scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc314-r2-impl`.

1. Rebase `W/steel-etl` on `origin/main` (c0c9fb6) and `W` on `origin/main` (2b295981). Report the shas if they moved again. The superproject conflicts in `CHANGELOG.md` (keep every bullet, ours on top) and in the `steel-etl` pointer (use the rebased sha).
2. R12: in `TestRenderFbFeat_RendersLists`, extend the "Flat" case with an `Intro`, a `Trailing`, one `Sections` entry and one `Enhancements` entry that hold lists. Show that the test fails when any of the four lines in `renderFbFeatFlatFallback` goes back to its old rendering.
3. R9: in `W/steel-etl/input/monsters/Draw Steel Monsters.md`, lines 26593 and 26707, change `**- Area, Ranged, Weapon**` to `**Area, Ranged, Weapon**`. Make this its own steel-etl commit, ending in `(SC-314)`. Add a sentence to our CHANGELOG bullet that names the pages where a reader sees the difference, if any do.
4. Fold the test into the first steel-etl commit. End with two steel-etl commits and one superproject commit whose subject names the final steel-etl short sha.
5. Generate data and docs at c0c9fb6 and at your tip, and compare. Expected: the same list changes as in round 1, plus the "Area" keyword. Name every page and data file that R9 changes, and anything else you find. No `mkdocs build` or screenshots are needed.
6. Run all the gates on the rebased tip. Leave all trees clean, with no co-author trailer or AI attribution in the commit messages. Do not push.

Write `L/sc314-r2-implementer-report.md` (summary of 10 lines or fewer first; if the write is blocked, return it inline). Return raw facts: shas, gate results, the comparison, artifact paths.
