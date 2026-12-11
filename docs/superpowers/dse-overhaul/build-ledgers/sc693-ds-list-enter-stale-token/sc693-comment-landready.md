**Ready to land, as you chose ("1"): pressing Enter right after typing a `/ds` name inserts the block for the full name, with no stray letters left behind. Nothing is needed from you.**

What changed since the last comment:

- The same fix now also covers the nested field-name lists that SC-707 added (entries inside a hero or creature list). A fast second Enter there no longer reopens the list over the new block.
- The branch is rebased onto the current `develop`, which includes SC-692, SC-707, SC-694, SC-419, SC-691 and SC-653. Every check was re-run on that head.

**Checks on the final head:** the full real-Obsidian test run is 999 of 1015 passing, 0 failing, and 16 known bugs marked as such. The plugin's stylesheet is unchanged.

+++ Agent notes

* Plugin `sc693-ds-list-enter-stale-token` @ `a6dc9321` on dse `develop` `bcaf10bc`; superproject `2a51b01e` on `ef423a9c`.
* tsc + `tsc -p e2e` and lint clean · jest 15255 passed / 2 skipped fresh (+35) · lifecycle 63/64 (G-S112 only, SC-719) · e2e `OBSIDIAN-E2E done: 999/1015 ok, 0 failed, 16 known-bug, coverage: 553/553 pairs` · styles.css identical to base, so shots 636 / freeze 280/280 / parity 0/0/24 carry.
* Review rounds r2, r4, r6, r10, r12 (independent reviewer); every LOW finding was fixed in this branch, none deferred.

+++
