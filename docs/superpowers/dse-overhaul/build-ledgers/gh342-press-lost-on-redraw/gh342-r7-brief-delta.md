# gh342 r7 — delta check of the last fix

Review only the change from `cd8548ee` to the new head named in `gh342-r6-fix.md`. You did not write it (r5 designed it, r2's author applied it).

1. Read the delta. Is there an input, select or checkbox where it now refuses a press that should count, or still lets a wrong one through?
2. Real Obsidian, forced redraw: counter + project with typed boxes (nothing written, 6 presses), party with a typed award (nothing awarded, 6), both with untouched boxes (6 each, counted), plain counters in Reading view and Live Preview (24 each), your own two-pane Ogre case (12).
3. Mutate the new rules, see red.
4. Rebuild, compare hashes with r6's; tsc, lint, jest; check r6's other gate logs against its claims.

Verdict LAND or FIX, returned inline. About 1 hour at most.
