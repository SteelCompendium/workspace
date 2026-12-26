Fixed on `develop`: clicking a creature in the initiative roster no longer changes the note. It is not in a release yet.

Reopen this if you disagree with one of these choices:

- The open creature is remembered until Obsidian restarts or the plugin is turned off. It no longer follows the note to another device.
- A `selectedInstanceKey` already in a note is left alone and still decides which creature is shown first. Reset encounter removes it.
- The pinned sidebar, a second pane, and an embed of part of a note each keep their own choice.
- Renaming a group or creature by hand forgets the choice for that group.

Commit: `ebc24649` on `develop`.
