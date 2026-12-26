Fixed. The mouse wheel no longer changes a number box in any card or window of the plugin. The wheel only scrolls, and what you typed stays as you typed it.

- The up and down arrow keys still step the number.
- The boxes look exactly as before.

**When it happened:** in Obsidian 1.15.1 a box you had clicked into changed when the page could not scroll any further that way: a short note, the top or bottom of a long one, or a window such as Stamina. A long note that could still scroll just scrolled.

**Cause:** the browser's own up/down arrows on a number box were hidden, but they still took the wheel. The plugin now removes them.

**Two calls made while you were away. Say so if you want either one changed:**

- The issue offered keeping the wheel as a way to step the number on purpose. I took "a wheel scroll does not change the value" instead.
- The fix covers every number box, not only the steppers: also party awards, projects, montage limits, the Stamina windows and the Malice quick-add. If another plugin draws a number box inside one of our cards, the wheel no longer steps that one either.

Checked with a real mouse wheel in Obsidian 1.14.4 and 1.15.1 on Linux, in every place the plugin draws a number box. Not checked on Windows, macOS or phones.

Landed on `develop`: `beae1017`. Not released yet.
