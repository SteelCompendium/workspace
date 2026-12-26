In Live Preview, two identical counters in an embed of one heading can swap cards. After that, clicks on the first one show on the card but are not saved.

**How it happens**

1. A note holds two identical counters under one heading. Another note embeds that heading (`![[note#Heading]]`), open in Live Preview.
2. Click `+` on the second counter and let it save (6).
3. Click `+` on the first counter so it reaches the same number (6), and keep clicking both quickly.
4. The notice "the block changed on disk first" appears. The first counter's card keeps counting, but the note stops at 6.

**Measured** (Obsidian 1.15.1, develop `5c15674e`, normal save speed): of 15 quick clicks, 9 on the first counter were lost. Its card showed 15 and the note said 6. The same click pattern failed on each of three runs. No other pattern tried in this layout showed it.

**Expected:** both counters keep every click, or the card shows what the note holds.

Close to #350, which is about hover previews. This one needs no change from outside.

Found while working on #367. The #367 fix does not cover it.
