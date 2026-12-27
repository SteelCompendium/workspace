# gh378 r5: one changelog line, one check

1. **CHANGELOG.md, the #376 bullet only**, as one docs commit on top of `86eb9129`:
   - title: `**Identical cards in an embedded heading no longer stop saving** (#376).`
   - Before: unchanged.
   - `Now: both cards keep saving. After a line or block is added or removed under that heading, a click can still be refused, with the notice.`
   No other file. `git diff 86eb9129 --stat` must show CHANGELOG.md alone. No gate is rerun for it; check that no test, build or harness file reads CHANGELOG.md, and say so.
2. **Real Obsidian, on the `86eb9129` bundle you have:** heading embed, two identical plain counters, clicks 0, 1, 1, a line added under the heading from outside, clicks 0, 0 (the last refused). Then close and reopen the host note, click 0 and 1 again: saved in their own blocks? The same for the other leftover: both equal with the lower clicked first, the upper block deleted from outside, a refused click on the one left, reopen, click again. Reading view and Live Preview, two trials each.
3. In `gh378-r4-fix.md` correct the count of the #370 check: 8 trials on each build, 16 in all.

Append a short section "r5" to `gh378-r4-fix.md`. Return the new head sha and the trial table.
