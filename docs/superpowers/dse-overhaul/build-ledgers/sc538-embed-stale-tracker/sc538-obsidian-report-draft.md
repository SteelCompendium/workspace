**Embedded note doesn't update when the note goes back to its original text (e.g. after Undo)**

An embed (`![[B]]`) stops following its note when the note returns to the exact text the embed showed when it was first rendered. The embed keeps showing the in-between text until the host note is reopened. Any other change updates it normally.

Steps to reproduce (sandbox vault, no plugins):
1. Create note `B` containing `Hello`, and note `A` containing `![[B]]`.
2. Open `A` (Reading view or Live Preview). Open `B` in a split pane.
3. In `B`, type ` world` at the end and wait a few seconds for it to save. `A`'s embed now shows `Hello world`.
4. In `B`, press Ctrl+Z until it reads `Hello` again, and wait a few seconds.

Expected: `A`'s embed shows `Hello`.
Actual: `A`'s embed still shows `Hello world`.

The same happens when the file is restored on disk (sync, git checkout) to the text the embed first loaded.

Likely cause: the markdown embed's `onFileChanged` reloads only when the new text `!== this.data`, but `this.data` is set only on the first load and on `save()`, not when the embed reloads. So after one reload, going back to the original text looks like "no change". Setting `this.data` in the reload path fixed every case in our tests.

Obsidian version: VERSION_PENDING (r2), installer VERSION_PENDING. OS: Linux.
