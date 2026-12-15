Draw Steel Elements 7.0.2 adds a way to open a statblock from the initiative tracker and fixes eight bugs. All nine changes come from @LegendaryGatz. Thank you!

## New

- **Open a statblock from the initiative tracker** (#300). When a hero or creature comes from a `statblock:` line, a small book button sits after its name. Click it to open that statblock's note in a new tab. The Stamina windows have an **Open statblock** button too. Opening a statblock changes nothing in your note.

## Fixes

- A roll line like "Power Roll + Reason + 2" now adds the 2 (#305). If you added that bonus yourself before (with the stepper, a skill, or `bonus:` in `ds-roll`), remove it, or it counts twice.
- A quoted characteristic score, such as `"+2"`, is drawn as +2, not ++2 (#301).
- A counter whose `current_value` is quoted or not a plain number now steps as a number (#303). After a step, the value is saved as a plain number.
- A condition key you wrote by hand, such as `High Ground`, now matches the condition `high-ground` (#308).
- In a montage, typing as soon as **Set limits** opens now replaces the Success limit instead of adding to it (#306).
- Inserting a Montage Test, Party or Project block no longer writes an `_dse_anchor:` line into your note (#307).
- The "Unknown SCC code" card names the real insert command (#302).
- The help text of the **Enable rolling** setting no longer names `ds-roll` (#304).

## Maintenance

- The plugin no longer bundles an unused library that could read files outside your vault. Obsidian's community review flagged it as "Direct Filesystem Access".
- A bundled dependency with a security advisory (`fast-uri`) is updated.

It still needs Obsidian 1.13.0 or newer.

## Links

- Full changelog: https://github.com/SteelCompendium/draw-steel-elements/blob/7.0.2/CHANGELOG.md
- Documentation: https://steelcompendium.io/draw-steel-elements/latest/
- Report a bug: https://docs.google.com/forms/d/e/1FAIpQLSc6m-pZ0NLt2EArE-Tcxr-XbAPMyhu40ANHJKtyRvvwBd2LSw/viewform?usp=sharing&ouid=105036387964900154878
