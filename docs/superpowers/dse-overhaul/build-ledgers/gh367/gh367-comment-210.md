#367 fixes part of this. After a save fails on disk, the card no longer believes the note holds the new value. The next click saves both changes, where before it was refused with "the block changed on disk first".

Still open: a failed save shows no notice, and the card keeps showing the unsaved number until the next click or redraw.

Landed on `develop`: `fae3f94f`.
