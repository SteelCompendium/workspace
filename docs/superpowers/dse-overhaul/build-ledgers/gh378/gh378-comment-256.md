One more way to lose keyboard focus, with no edit from outside.

A note holds two identical counters. Press `+` on the lower one, then use the keyboard to bring the upper one to the same number. When that save lands, focus goes to the page and further Enter presses do nothing.

Obsidian reuses the drawn card of the lower counter for the upper one, because both now read the same, and draws a new card for the lower one. The focused card is thrown away.

Measured in Obsidian 1.15.1 on develop `fae3f94f`, in a plain note and in an embedded note. Found while working on #378, which does not change it.
