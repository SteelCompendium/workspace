The e2e test `NEGO-O22` failed once on GitHub. The cause is not known: it can be the test's timing, or the options menu of a pinned negotiation going away after its card is refreshed.

**What happened** (Plugin CI run 52223180923, `e2e` job 161493648263, commit `5cc328c0`, Obsidian 1.14.4, 2026-12-28)

- `NEGO-O22` pins a negotiation to the sidebar, opens its options menu, edits the note from outside, and checks that one menu is still open. That check passed.
- The click on **Reset negotiation** right after it then failed. WebDriver answered "element not interactable" four times in about 2 seconds, and "element did not become interactable" 5 seconds later.
- The other four tests in `e2e/specs/negotiation/menu-redraw.e2e.ts` passed in the same run.

**Why it is probably not that commit**

`5cc328c0` (#382) changes only the montage windows. The `e2e` job was green on the next commit, `fb40227f`, which contains it. It is the only failed Plugin CI run on GitHub among the last 40.

**To find out**

- See whether the item still had a size when it was clicked. The failed run's e2e artifact may show it.
- Repeat the spec with a second redraw of the card forced after the menu count is read.

If the menu really closes, that is a plugin bug in the sidebar, which is behind the `experimental` switch.

Related: #249, which added the test.
