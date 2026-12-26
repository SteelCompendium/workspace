A montage with `success_limit: .inf` or `failure_limit: .inf` now draws, and says "no limit set". The work is finished and tested, but not on `develop` yet.

The freeze was real. In Obsidian, `success_limit: .inf` hung the app before the fix; after it, the card draws and its buttons work. The note keeps `.inf` until you save new limits. `failure_limit` runs the same code and was checked in the automated tests, not in Obsidian.

**Two choices you may want to veto**

- **A huge ordinary limit is not capped.** `success_limit: 1000` draws in 0.17 s, but its boxes run off the card and over the text beside them. By the box width, that should start at about 55. 10000 takes 4.6 s, and 100000 still hangs Obsidian (no answer for over 7 minutes). A cap needs a decision on what the card shows instead of the boxes, so I left it.
- **The totals follow the same rule.** `successes: .inf` or `failures: .inf` also reads as 0. The issue only asked for the limits.

Also filed: #379, `recoveries_max: .inf` crashes the tab in a stamina bar and in the hero sheet. This change did not cause it.

An independent review found nothing to fix. On `426b9cee` (branch `gh377`, based on `develop` `ee569d82`):

- jest: 16530 passed, 1 skipped (63 new)
- real-Obsidian lifecycle: 66/66
- e2e: 0 failed, 564/564 pairs covered (one new scenario)
- print screenshots: 320/320 unchanged
