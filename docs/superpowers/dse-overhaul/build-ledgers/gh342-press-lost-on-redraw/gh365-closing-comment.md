Fixed by the #342 fix: a click whose card is redrawn during the press is no longer lost, so `G-S61` no longer has a click to miss.

`G-S61` itself is unchanged and as strict as before. The patch above was not used, because it would have hidden #342 if it ever came back. A new check, `G-S342`, forces the redraw during a press and fails without the fix.

With the note's save slowed as in the failed run, 9 of 192 clicks were lost before the fix and none after.

Landed on `develop`: `29829577`.
