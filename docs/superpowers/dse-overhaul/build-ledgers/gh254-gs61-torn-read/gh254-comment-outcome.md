G-S61 no longer fails when a file write is slow. It was a fault in the test's recorder, not in the plugin: no card showed or wrote the wrong block. The fix is on `develop` at `202e6ff2`.

**Cause.** Obsidian saves a note by emptying the file and then filling it. The recorder reads the file every frame. When a write was slow, the recorder saw an empty note for 3 or more frames and failed the scenario because it could not judge the cards.

On the GitHub runners the write itself was in flight for the whole gap, 53 to 301 ms. Why the runners' writes stall is not established.

**Is the plugin exposed to the same gap?** No case was found. The plugin reads and writes notes only through Obsidian's own file queue, so it never reads a note in the middle of a write. With writes slowed to 200 ms and 1000 ms on purpose, every note value and every card stayed correct.

**Fix.** The recorder now watches the writes of the note. While a write is in flight and the file reads empty, it checks the cards against the text being written. Before, it checked nothing in those frames. No limit, wait or retry changed. A torn read with no write in flight still fails, and four new failures cover the recorder itself: a write it did not see, a note that changed with no write seen, a write still open at the end, and an error in the recorder's own write tracking.

**Proof on GitHub** (run 51101279542, lifecycle part 4, 60 copies):

- 60 passed, 0 failed.
- In 8 of the 60, the file read empty for 3 to 18 frames in a row. The old rule fails at 3, so it would have failed those 8.
- With a 200 ms write delay added on purpose, the old recorder failed 3 of 3 and the new one passed 3 of 3.

At the old rate (2 failures in 31 runs), 60 clean runs would happen by luck about 2 times in 100. The sample alone still allows a remaining failure rate of up to 4.9% (95% bound).

**Still checked.** A wrong card injected during a slow write fails the scenario. The SC-557 probe controls X1, X2, X5, X6 and T keep their pass or fail results. T's failure message can now be either the torn-read text or the wrong-card text, depending on timing.

**Remaining limit.** One write that stalls for more than 1000 ms can still fail G-S61, through the existing limit on how long the editor may lag behind the note.

The probe branch is deleted. Adding the lifecycle jobs back to CI is #333.
