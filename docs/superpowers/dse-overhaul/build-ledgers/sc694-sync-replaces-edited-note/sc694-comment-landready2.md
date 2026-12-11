**Landing as built, per Scott's call: Sync keeps a compendium note you edited.** The keep-or-replace question is now SC-714 (Backlog) to revisit later.

The branch is rebased onto the latest develop (SC-692 and SC-707 landed in between) and every gate was re-run. Nothing in SC-694's code changed in the rebase.

One gate note: the real-Obsidian lifecycle run reads 63 of 64. The one failure (G-S112, a Windows-line-ending note in a hover preview) also fails on a clean develop build without this change, and on the older build that passed it on 2026-11-27. So the cause is outside this branch. It is filed as SC-719.

---

Mechanics, for the record:

- dse `sc694-sync-replaces-edited-note` @ `1c7e9c73` on develop `545a4804` (7 commits; range-diff identical except the changelog's context lines). Superproject @ `26771cdd` on main `a94537f8` (workspace CHANGELOG only).
- tsc and lint clean. jest 15116 passed / 2 skipped. e2e 951/970 ok, 0 failed, 19 known-bug, coverage 540/540. Lifecycle 63/64 (G-S112, SC-719). styles.css identical to a clean develop build, so screenshots, freeze and parity carry.
