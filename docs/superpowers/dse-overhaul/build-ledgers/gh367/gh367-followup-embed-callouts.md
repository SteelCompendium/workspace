In a note that embeds a whole other note, a click on one counter can change a different counter. There is no notice, and the note is saved with the wrong numbers.

**How it happens**

1. Note A holds two identical callouts, each with one counter in it. The counters are identical too.
2. Note B embeds all of note A (`![[A]]`). Open note B.
3. Click `+` on the lower counter. Wait a second.
4. Click `+` on the upper counter twice, waiting about a second between clicks.
5. The last click is added to the lower counter.

**Measured** (Obsidian 1.15.1, develop `53d5ae53`, normal save speed): 8 of 8 tries, in Reading view and in Live Preview.

**Expected:** each click changes the counter it was made on.

Related: #376, an embed of one heading. There the clicks are refused with a notice. Here they land in the wrong counter with no sign of it.

Found while reviewing #367. The #367 fix does not cover it.
