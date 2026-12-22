Draw Steel Elements 7.0.4 fixes fourteen bugs. Most of the fixes come from @LegendaryGatz and @hunkyukang. Thank you!

## Fixes

**Compendium sync**

- "Move old compendium to trash" now waits until the new release has downloaded (#268). Before, a failed download left you with no compendium in place.
- A compendium folder whose old-layout files are all blocked syncs again (#271). Before, Sync said "nothing to migrate" and stopped every time.
- The migration window no longer promises automatic link updates when Obsidian's "Automatically update internal links" setting is off (#274).

**Your notes are left alone**

- Stamina bars and projects keep the extra keys you add to the block, such as `note_to_self: …` (#264). Before, they were deleted the next time the block saved.
- Montage: a logged action typed with the wrong kind of value, such as `round: "2"`, is no longer deleted from the note (#244).
- Clicking into a counter's number box and away no longer changes the number (#257). Before, a saved 25 with a maximum of 20 became 20, and typing `-0` saved `-0`.
- A hero block whose lines are all indented no longer breaks when it saves (#255).

**Initiative tracker**

- A minion squad made by the encounter builder gets its "With Captain" Stamina bonus (#298).
- A captain can name a minion squad that has only a `statblock:` (#129, #297).
- The Edit form's preview shows the same names and Stamina as the card in your note (#296).
- Minion pool window: the Apply Damage button is no longer cut off in a narrow window (#239).

**Other**

- "Edit Recoveries with a popover" reaches stamina bars and hero sheets that are already open (#241).
- A block sent to the sidebar reads `style:` the same way as before it was sent, capitals included (#201).
- On Obsidian 1.16, + / - and the edit form's Save work in the hover preview of a heading of a note that mixes Windows and Unix line endings (#287).

It still needs Obsidian 1.13.0 or newer.

## Links

- Full changelog: https://github.com/SteelCompendium/draw-steel-elements/blob/7.0.4/CHANGELOG.md
- Documentation: https://steelcompendium.io/draw-steel-elements/latest/
- Report a bug: https://docs.google.com/forms/d/e/1FAIpQLSc6m-pZ0NLt2EArE-Tcxr-XbAPMyhu40ANHJKtyRvvwBd2LSw/viewform?usp=sharing&ouid=105036387964900154878
