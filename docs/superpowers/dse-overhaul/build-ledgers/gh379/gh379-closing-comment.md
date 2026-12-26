Fixed on `develop`: a stamina bar or hero sheet with `recoveries_max: .inf` shows an error card instead of crashing the Obsidian tab. It is not in a release yet.

Reopen this if you disagree with one of these choices:

- A negative `recoveries_max` in a hero sheet is now an error card too. It used to draw a Recoveries row with no markers.
- A homebrew class note with `recoveries: .inf` gives a hero sheet no Recoveries row, not an error card.
- A huge ordinary number is not capped: `recoveries_max: 100000` still draws 100000 markers.

Commit: `e79bb5b1` on `develop`.
