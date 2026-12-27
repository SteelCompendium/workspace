With two identical stamina bars in a note, Undo or an open Stamina window can change the other bar. There is no notice.

**Undo**

1. A note holds two identical stamina bars with recoveries.
2. Press Catch Breath on the lower bar.
3. Within 8 seconds, change the upper bar so that both read the same.
4. Press Undo on the "Caught breath" message. The upper bar is changed. The lower one keeps the breath.

**Stamina window**

1. Open the Stamina window on the lower bar and set some damage, but do not apply it.
2. Something outside this pane (Sync, another pane) changes the upper bar so that it reads the same as the lower one.
3. Press Apply. The upper bar is changed.

**Expected:** Undo and Apply change the bar they were started on, or say that they could not.

**Measured** (Obsidian 1.15.1, the #378 branch, stamina bar)

| Where | Undo | Apply |
|---|---|---|
| Plain note, Reading view | wrong bar | wrong bar |
| Plain note, Live Preview | right | wrong bar |
| Embed or hover preview of a whole note | wrong bar | wrong bar |
| Embed or hover preview of one heading | refused with a notice | the window closes, the change is lost, no notice |

This is rare: both bars must read the same at the right moment.

It is older than #378, with one exception: for bars in two identical callouts in an embed or hover preview, both were right before #378, by luck.

The hero sheet uses the same Undo and window code. It was not tried, and neither were the initiative and montage windows.

**Likely fix:** remember the block's place when the window opens or the message appears, and write through it. The block edit form already does this (`pinPosition`).

Found while reviewing #378.
