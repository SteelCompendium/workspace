**Ask (unchanged, now the only thing holding this ticket): reply "1" or "2". The fix is built, reviewed and tested; it lands as soon as you answer.**

The question: when Enter comes before the `/ds` list has caught up with your typing (about 60 ms after the last letter), what should the pick do?

1. **Insert the block for what you typed (built, recommended).** `/dssta`, then `m` and Enter fast, gives the Stamina bar over the whole `/dsstam`, with no stray `m`. `/ds`, then `stam` and Enter in one burst, gives the Stamina bar, not a Horizontal rule. If no block matches what you typed, nothing is written and the text stays.
2. **Do nothing.** Enter writes nothing when the text changed; the list reopens and you press Enter again.

If you answer 2, it is a few lines and the matching tests flip before landing.

**Fixed either way:**

- A change from another pane, a sync or a plugin in that gap no longer deletes text on the line below, and Obsidian no longer shows "Invalid change range".
- The field-name list inside a block had the same gap (`max_sta`, then `m` and Enter wrote `max_staminam`). It is fixed the same way.
- A second Enter right after the pick adds a new line; it no longer opens the field-name list over the new block.
- A refused pick (inside another block) shows its message once and no longer brings the `/ds` list back.

**Checks:**

- An independent reviewer drove 262 cases in real Obsidian, in Live Preview and Source, on the old and new builds. The old build lost text in 4 of them and threw the error twice. The new build did neither.
- 16 of the 19 new real-Obsidian tests fail on the old build and pass on the new one. The other 3 check that the fix does not get in the way of a normal pick, so they pass on both.
- Full test run on the current `develop`: 955 of 975 pass, 0 fail, 20 are known bugs marked as such. The plugin's stylesheet is unchanged.

+++ Agent notes

* Plugin branch `sc693-ds-list-enter-stale-token` @ `9305c059` on dse `develop` `17187e4c`; superproject `45f69e71` on `ddda07ec`.
* Gates: tsc + `tsc -p e2e` and lint clean · jest 15052 passed / 2 skipped (base 15018, +34) · lifecycle 64/64 · e2e `OBSIDIAN-E2E done: 955/975 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs` · styles.css sha256 identical to base, so shots 636 / freeze 280/280 / parity 0/0/24 carry.
* Policy lives in `src/authoring/stalePick.ts` (`decideStalePick`); option 2 = its `changed` branch returns null.
* Review rounds: r2 (3 LOW, folded), r4 (1 LOW, folded), r6 (clean); mutation-tested (all non-equivalent mutants killed).

+++
