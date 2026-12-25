A block pinned in the sidebar can overwrite a change made to the same block from outside (another pane, Sync, a script). It needs a slow save.

**What happens:** you click a seal on a pinned negotiation. While that save is still being written, the block changes from outside, and you click something else on the card. The second save then puts the old values back. The note loses the outside change, while the card still shows it.

**Expected:** the outside change stays in the note, and the second click shows the "was not saved" notice.

<details>
<summary>Agent notes</summary>

- Measured on develop `b16117e2` in Obsidian 1.14.4 with the first save held back by a patched `vault.process`: 4 of 4 runs lost the outside change (2 with Reset as the second click, 2 with a Patience seal). Not seen at normal save speed, and not tried on a really slow disk.
- Only the negotiation was measured. The code is shared, so other pinned elements are probably affected too.
- Cause, read from the code: `SidebarPanel.handleExternalChange` (`src/framework/sidebar/SidebarPanel.ts`) awaits `view.settlePendingWrite()`, which waits only for the writes already started. A write scheduled during that wait then passes the "block changed" check, because the new body has been adopted by then.
- Likely fix, not tried: repeat the settle until nothing is pending, before adopting the new body.
- The sidebar is behind the `experimental` switch.

</details>

Found while working on #249.
