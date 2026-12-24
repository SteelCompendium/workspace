Roll lines that end in several numbers, or in a minus, now add up correctly. `Power Roll + Reason + 2 + 1` adds 3, and `Power Roll + Reason - 1` takes 1 off. The fix is ready to land; nothing is needed from you.

**What changes for users**

- All the numbers at the end of the line are added or subtracted. The result card shows the sum, for example "-1 bonus".
- A plain hyphen, a real minus sign and an en dash all count as minus.
- Anyone who made up for the missing number by hand has to take that off, or it counts twice. The changelog says so.
- No existing roll line changes. The old and new code gave the same result for all the roll lines in the books, the published data and the plugin's own docs and test notes.

**One side effect I accepted**

A hyphen stuck to a number at the very end of a line now subtracts too, so "Agility test 12-16" would roll with -16. No known roll line is written like that, and "Reason-1" has to work.

**Details**

- Code: `src/framework/roll/parse.ts`, plus the shown text of a flat roll in `src/elements/roll/model.ts` ("1d6-2", not "1d6+-2"). `docs/rolling.md` and `CHANGELOG.md` are updated.
- Branch `sc740-roll-two-trailing-numbers`, head 24f96596, on develop ceb80e08. Independently reviewed and approved.
- Gates at that head: jest 15923 passed / 2 skipped, lifecycle 65/65, e2e 1031/1038 with 0 failed and 7 known bugs, coverage 564/564, tsc clean, lint 0 errors.
- Shots, freeze and parity were not run: `styles.css` is byte-identical and no screenshot fixture changed.
