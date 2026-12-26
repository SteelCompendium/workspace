A finished montage now folds to "Montage: Cross the Gap (complete · 3/6)" instead of naming a round that does not exist. The work is finished and tested, but not on `develop` yet.

A montage still in play names its round as before. The bug was real in Obsidian: a finished 2-round montage folded to "round 3 · 3/5" before the fix and to "complete · 3/5" after it.

**Two choices you may want to veto**

- A montage that ended by reaching its success or failure limit also says "complete", not only one that ran out of rounds. Its open card says Complete too.
- The line does not say how the montage ended (Total Success and so on), only that it is complete.

Also filed: #377, a success or failure limit typed as `.inf` draws boxes without end. This change did not cause it.

An independent review found no problems in the change. On `53d5ae53` (branch `gh372`, based on `develop` `a1e7fc3b`):

- jest: 16450 passed, 2 skipped (11 new)
- real-Obsidian lifecycle: 66/66
- e2e: 0 failed, 564/564 pairs covered (one new scenario)
- print screenshots: 320/320 unchanged
