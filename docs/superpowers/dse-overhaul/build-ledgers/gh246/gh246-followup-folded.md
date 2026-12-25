A folded montage that ran out of rounds names a round that does not exist. A finished 2-round montage folds to "MONTAGE: Cross the Gap (round 3 · 3/6)". The open card says **Complete**.

**Expected:** the folded line says the montage is complete, as the open card does.

<details>
<summary>Agent notes</summary>

- The line is built in `src/elements/montage/definition.ts` (`montageChrome.summary`) from `current_round`, which is `rounds` + 1 once End round is pressed on the last round. `HeadView` shows "Complete" when `montageTallies(m).complete`.
- `docs/gm-trackers.md` quotes the line for a live montage.
- Read from the code while working on #246; not reproduced in Obsidian.

</details>
