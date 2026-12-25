The menu panel now stays under your pointer after `+` or `-` in a Live Preview pane too, and its buttons work there. That was the last open place from this issue; hover previews and Reading view were fixed by #332.

Also fixed here: in a popout window the panel still disappeared, in Reading view and in a hover preview.

`G-S83` has a new Live Preview check: it rests the pointer on the pencil while the save redraws the card, then clicks without moving the mouse. It fails without the fix.

**Still loses the panel, left as it is:**

- The note is changed from somewhere else (typing in it, a sync) while the pointer rests on the panel.
- Two blocks with exactly the same text: `+` on the first, then the pointer on the second one's pencil.

Reopen this if you want either of those covered.

Tested on Linux with Obsidian 1.15.1. Not tried on a touch device, macOS or Windows.

Commits: `78310ef0` (fix), `bc8497dd` (check and docs), on `develop`, not in a release yet.
