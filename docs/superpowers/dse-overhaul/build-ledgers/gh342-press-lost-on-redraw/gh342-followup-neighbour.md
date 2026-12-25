With two or more identical counters in one note, quick clicks on one of them can be lost while another one is still saving. The card shows the clicks at first, then the note ends up with a lower number.

**How it happens**

1. Click `+` on the first counter. Its save takes longer than usual.
2. Click `+` quickly, a few times, on an identical counter next to it.
3. The first save finishes and Obsidian redraws both cards. The second card is redrawn from the note before its own clicks were saved.
4. The next click on it counts from that old number and saves over the earlier clicks.

**Measured** (Obsidian 1.15.1, develop `484c31e4`): with the first save held for 60 to 150 ms, 3 clicks were counted as 1 or 2. A normal save took a few milliseconds, and the longest seen without holding it was 31 ms, so this should be rare. It was not seen at normal speed.

**Expected:** every click on the second counter is kept, however long the first save takes.

This is not #342. There the click never arrives. Here every click arrives and its result is overwritten.

Found while working on #342.
