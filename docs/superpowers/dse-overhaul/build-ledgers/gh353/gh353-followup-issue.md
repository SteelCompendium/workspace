When you migrate a compendium from an older pre-7.0.0 release, a few pages keep their old text for good, and Sync adds a second copy of each next to them.

This happens to pages whose new folder has the same name as an old one except for capital letters, such as `movement/` and `Movement/`. Your links point to the moved page, so they open the old text.

**Steps** (Linux, or any disk where `Movement` and `movement` are two folders): have a compendium from a release that still had a top-level `Movement/` or `Negotiation/` folder, run the migration, then Sync.

**Expected:** each moved page is updated by the Sync.

**Actual:** the page is moved to `Movement/climb-or-swim.md`, and the Sync creates `movement/climb-or-swim.md` beside it. In a test with the files of release `patron4.20250127200015`, 171 files moved and 16 of them ended up this way. No text is lost.

The last pre-7.0.0 release does not have these folders. It can still happen there if you made a folder yourself with such a name, such as `Career/`.

<details>
<summary>Agent notes</summary>

* `execute()` moves the file to the path `ensureParentFolders()` returns, which reuses the spelling of an existing folder, but records the path from the map (`recordWindow`, write-ahead). `reconcile()` looks the recorded path up with its exact letter case, finds nothing and does not adopt the file, so the next Sync treats the 7.0.0 path as new.
* On a disk that ignores letter case (macOS, Windows), a simulated Sync threw `File already exists`. Not tried on a real one.
* The same lookup covers the compendium folder itself: with both `DS Compendium/` and `ds compendium/` in the vault, files can be moved into the other one.
* Possible fix: record and adopt the path the file really landed at, and have Sync reuse the same folder spelling.
* Measured with unit-test probes on the fake vault at `484c31e4`, not in a real Obsidian. Found in the review of #353, which does not change it.

</details>
