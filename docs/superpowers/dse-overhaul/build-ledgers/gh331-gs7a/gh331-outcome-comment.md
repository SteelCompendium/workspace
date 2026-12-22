Fixed on `develop` (a4c94aec): `G-S7a` no longer goes red on a cold GitHub runner, and neither should whatever scenario runs first after launch. It was the test harness, not the plugin.

**Cause.** On a fresh runner, Obsidian's page accepts scripts seconds before its window can paint, because Chromium's GPU process is still being read from a cold disk. Obsidian draws Reading view in an animation frame, so until the first frame the note is not drawn at all. `G-S7a` is the first scenario of part 1. It edited the note, waited its fixed 1.2 s, and clicked + on a note that had never been drawn.

**Evidence**, from launches of `G-S7a` alone on fresh runner VMs:

- First launch on the VM: 17 red of 80. Every later launch on the same VMs: 0 red of 630.
- In all 17 reds the window's first animation frame came after the click (218 to 3595 ms after). In all 693 green launches it came before the click.
- The plugin was not late: it had finished its own start-up work about 3.8 s before the click.
- It can be forced on any machine by pausing Obsidian's GPU process for the first 7 s. The old harness then fails 5 of 5 times with this issue's message. The fixed harness passes 5 of 5.

A user cannot hit this: a window that has not painted shows no button to click.

**The other three scenarios reported above.** Pausing the GPU process for 15 s makes the old harness fail with the same messages the runners gave, and the fixed harness passes:

| First scenario | Old harness | Fixed harness | Message |
|---|---|---|---|
| `G-S115` | 2 of 2 red | 2 of 2 green | `rv: the link to the previewed note is drawn` |
| `G-S83` | 1 of 1 red | 1 of 1 green | the same |
| `G-S59` | 2 of 2 red | 2 of 2 green | `reading 'getBoundingClientRect'` |

So the late first frame can produce all of them. Nobody measured the first frame in those particular runner runs, so I cannot prove it was the cause there. With a 7 s pause these three pass even on the old harness, so those runs would have needed a longer stall than any I measured (the longest was 7.7 s after the plugin loaded).

**Fix.** The harness waits for the window's first animation frame before it starts the first scenario. If none comes within 30 s, the run stops as an environment error (exit 2). No assertion, sleep or retry changed. The fix suggested in this issue (`clickIncrease` waiting for its button) would have covered that one click only.

**Proof on GitHub.** Run 51099428925 ran part 1 on 40 fresh VMs: `G-S7a` passed 40 of 40, and every cell was 21/21. In 12 of the 40 the first frame took longer than 3.9 s, which is about when the old harness clicked, so about 12 cells would have failed before. That is the strong part of the proof. The count alone is weaker: at the 2 red in 29 first seen in CI, 40 greens in a row would happen by luck about 6% of the time. Parts 2 to 7 ran once each and were green.

**Next.** All four flaky scenarios now have fixes on `develop`. #333 can go ahead with its sample of every part. The comment in `plugin-ci.yml` that explains why the jobs are held still lists `G-S7a`; #333 replaces it.
