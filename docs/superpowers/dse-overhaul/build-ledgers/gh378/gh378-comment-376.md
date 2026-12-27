Mostly fixed by #378. With the steps in this issue every click is now saved, in Live Preview and in Reading view.

It was wider than described: it also happened in Reading view, in hover previews of a heading, and with slow clicks.

**What is left**

1. Two identical counters under one heading, shown in an embed of that heading.
2. Click `+` on the upper one, then twice on the lower one.
3. Add a line of text under that heading in the note.
4. Click `+` on the upper one twice. The second click is refused with the notice.

The same can happen after one of two equal counters is deleted from outside. Closing and reopening the note ends the refusals (8 of 8 tries); the refused click itself is not saved.

A fix for this was tried and taken out. In a simulated run with an outside undo it saved a click into the wrong counter, and a refused click is better than that.

Landed on `develop`: `c3bf15d7`. I left this issue open for the rest.
