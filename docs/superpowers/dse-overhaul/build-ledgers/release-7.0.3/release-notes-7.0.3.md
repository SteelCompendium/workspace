Draw Steel Elements 7.0.3 fixes four bugs. The fixes come from @LegendaryGatz and @hunkyukang. Thank you!

## Fixes

- A custom condition named in a non-Latin script (Korean, Japanese, Chinese, Cyrillic, Hindi, Thai and others) can now be added in the Conditions window (#114). Before, "Add custom" did nothing for such a name.
- Compendium sync refuses a Destination folder of `.obsidian`, `.trash`, any other folder whose name starts with a dot, or an existing note, before anything is downloaded or written (#273). If an earlier Sync already put the compendium in `.obsidian` or `.trash`, choose another Destination folder, Sync again, and delete the old copy yourself (Obsidian hides those folders, so use your file manager).
- A field suggestion picked with the cursor in the middle of a word replaces the whole word (#261). Before, `max|_stamina: 30` became `max_stamina_stamina: 30`.
- In the compendium search, a Ctrl-click (Cmd-click on a Mac) copy that the clipboard refuses now shows a "Could not copy" notice instead of nothing (#260).

It still needs Obsidian 1.13.0 or newer.

## Links

- Full changelog: https://github.com/SteelCompendium/draw-steel-elements/blob/7.0.3/CHANGELOG.md
- Documentation: https://steelcompendium.io/draw-steel-elements/latest/
- Report a bug: https://docs.google.com/forms/d/e/1FAIpQLSc6m-pZ0NLt2EArE-Tcxr-XbAPMyhu40ANHJKtyRvvwBd2LSw/viewform?usp=sharing&ouid=105036387964900154878
