Fixed. What you type or tick in a party or project card stays there when the card is redrawn, and the button then saves that number.

- **Party:** "Victories to award".
- **Project:** Roll, Points, Breakthrough, Characteristic and Skill.
- It holds whatever caused the redraw: another block, the same note in another pane, the card's own save, or an edit of the note.
- A button you are holding down while the card is redrawn now counts once, with the numbers you typed.

**When the boxes start fresh:** after you close the note, or leave it and come back. Also in a few rare cases, such as when the plugin cannot tell which of several identical cards you typed in.

**Calls made while you were away. Say so if you want any of them changed:**

- "Log respite" and "Convert victories to XP" no longer clear boxes they do not use. "Add project roll", "Roll" and "Award victories" still clear their own.
- An edit made elsewhere, such as Sync, also keeps what you typed. The plugin cannot tell it from a save in another pane.
- The text is kept, but not the cursor. If the redraw falls between two keys, "15" can end up as "1" in the box. In Live Preview this is easiest to meet if you type the next roll right after "Add project roll". Keeping the cursor is #256.
- With two identical cards directly in a note, if the upper one is deleted or changed from outside, the number typed in it can show in the other one. It did this before too.
- A number typed in Reading view is still there when you switch to Live Preview and back.

Checked in Obsidian 1.15.1 on Linux, in Reading view, Live Preview, embeds, hover previews, popout windows and the sidebar. Not checked on Windows, macOS or phones.

Both cards are still behind the `experimental` switch, so there is no changelog entry.

Landed on `develop`: `LANDED_SHA`. Not released yet.
