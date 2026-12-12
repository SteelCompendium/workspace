**Pre-release for beta testers. Not the final 7.0.0.** Install it with [BRAT](https://github.com/TfTHacker/obsidian42-brat), not the community store. The store stays on 6.0.2.

**To install:** BRAT → "Add beta plugin" → `SteelCompendium/draw-steel-elements` → choose `7.0.0-rc.4`.

**Already on rc.1, rc.2 or rc.3?** Update it through BRAT. If you chose a fixed version, choose `7.0.0-rc.4` instead.

**Before you upgrade:** 7.0.0 is a major release and needs Obsidian 1.13.0 or newer. If you're coming from 5.x or 6.0.x, read the [migration guide](https://github.com/SteelCompendium/draw-steel-elements/blob/cc14c530dbcbbaac53898318804577476420e176/docs/migrating-to-7.md).

**Getting the final 7.0.0 later:** Update through BRAT, or remove the plugin from BRAT's list and install 7.0.0 from the community store once it ships.

## Changes since 7.0.0-rc.3

### Compendium sync

- Sync no longer replaces a compendium note you edited. It keeps your version, and its summary says how many notes it kept and names them.
- In a vault that ran the 7.0.0 migration, a compendium note you edited is no longer moved to the trash by a later Sync.
- After you change the Destination folder, Sync treats the new folder like a first sync: it asks before writing into a folder that holds files, and it never overwrites a note of yours there.
- If you moved or renamed the compendium folder yourself, the files in it that you didn't edit keep updating.
- "Move old compendium to trash" is offered only for a folder that holds at least 20 compendium files. It always moves the folder to your vault's `.trash` folder and never deletes it for good.
- Any other folder that holds files opens "This folder already has files in it". **Cancel** does nothing. **Sync into** adds the compendium beside your files and doesn't change them.
- A folder with no files in it, even one with empty subfolders, now syncs at once with no window.

### Compendium blocks

- A `ds-scc` block for a skill, skill group, saint, god, chapter, project, movement, negotiation or monster group now draws a card instead of saying "has no renderer in this plugin".
- A chapter card shows the chapter's name, its first paragraph and an "Open chapter" link to the synced note.

### Initiative tracker

- A beastheart companion or summoner champion under heroes now shows a "Stamina not set" row instead of `NaN`. Its **Set max Stamina** button asks for a number and saves it to the note.
- A `max_stamina` that isn't a whole number above 0 shows the same row and quotes what you wrote. A quoted number such as `"60"` is now accepted.
- Minion Stamina written as `5 | 5` is read as 5 per minion.
- A companion, champion, retainer, summon or summoner minion listed under Enemy groups shows a message saying why it can't be an enemy. The rest of the encounter, and the rest of its group, keep working.
- A note that already holds `.nan` from the old Stamina bug is repaired when it loads.
- Typing inside an initiative tracker block now suggests its fields, including the fields inside each hero, enemy group, creature and `malice`.

### Montage Test

- **Set limits…** has **Easy**, **Moderate** and **Hard** buttons. Each fills in the book's success and failure limits for the number of heroes on the board. Nothing is saved until you press **Save**.
- The montage menu has a new **Remove a hero** item. It takes the hero's row, their skills and every action logged for them out of the note. It can't be undone.

### Writing blocks

- An Insert Draw Steel command, a compendium insert or a `/ds` pick with the cursor inside another block or the note's properties now inserts nothing and shows a message. This was a known issue in rc.3.
- An insert with several cursors gives each cursor its own block, laid out for that cursor's line. One undo removes them all.
- After you pick a block from the `/ds` list, the list closes, so the next Enter starts a new line.
- Pressing Enter right after typing a `/ds` name inserts the block you typed, not the one that was highlighted a moment before. Picking a field name right after typing works the same way.
- A `/ds` pick no longer deletes text or lands on the wrong line when the note was changed from somewhere else while the list was open.
- The Skills block also suggests the fields inside its `custom_skills` entries.

### Known issues

- An embedded tracker (`![[Tracker note]]`) can show an old state after its note goes back to earlier text, for example after Undo. A click on the old card is refused and the note is not changed. Reopening the note that holds the embed fixes it.
- Live Preview doesn't draw a block inside a plain quote (a line starting with `>` that is not a callout). Use a callout, or Reading view.
- A block inside a list item draws, but a click on it can't be saved, and a notice says so. Move the block out of the list or into a callout.
- Picking a field name from the suggestion list while the cursor is in the middle of a word still doubles the rest of the word.
- On a Canvas, elements are read-only.
- Summoner minions can't be added to an initiative tracker yet.
- Field suggestions while you type exist only for the initiative tracker, the Stamina bar and Skills.

### Behind the scenes

- The docs site is rewritten for people who have never written YAML. It has a page for each element and new pages for troubleshooting, known limitations, compendium references, compendium links and "Reference or copy?".
- Every screenshot and GIF in the docs is regenerated from the plugin.
- Every complete example block in the docs is now tested to parse.
- The docs site no longer loads polyfill.io.
- The docs site's root address will redirect to the latest version once 7.0.0 ships.
- The real-Obsidian test suite now covers the compendium sync and migration windows, and has new tests for the changes above.
- A compendium sync test that failed at random on GitHub is fixed.
- The CHANGELOG's 7.0.0 section is complete and moved to the top of the file.
