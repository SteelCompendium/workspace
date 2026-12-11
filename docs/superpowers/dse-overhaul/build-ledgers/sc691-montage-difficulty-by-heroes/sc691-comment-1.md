**Ask: is this the feature you had in mind? Nothing is landed. This is a working mock to talk over, with three questions at the bottom.**

**What the mock does.** The Montage Test's **Set limits…** sheet gets a **Difficulty** row with three buttons: Easy, Moderate and Hard. Each button shows the success limit and failure limit the book gives for the number of heroes on the board. Pressing one fills the two number fields. **Save** writes them, the same as today. You can still type any numbers you like.

The sheet today:

{{IMG:sc691-r1-limits-before-dark.png}}

The mock, opened on a board with 3 heroes. The fields still hold the montage's current limits (6 and 3), so no button is pressed:

{{IMG:sc691-r1-limits-3heroes-dark.png}}

After pressing **Moderate**. The fields now read 4 and 2. The pressed button gets a check mark and bold text as well as its teal border, so the choice does not rest on colour:

{{IMG:sc691-r1-limits-3heroes-moderate-dark.png}}

**Where the numbers come from.** The book's Montage Test Difficulty table is for five heroes: Easy 5 / 5, Moderate 6 / 4, Hard 7 / 3 (success limit / failure limit). Both limits go down by 1 per hero under five, never below 2, and up by 1 per hero over five. The tracker's guide panel already prints that rule; the buttons do the arithmetic. The book's word is "Moderate", so the button says that (the ticket title says "medium").

| Heroes | Easy | Moderate | Hard |
|---|---|---|---|
| 3 | 3 / 3 | 4 / 2 | 5 / 2 |
| 4 | 4 / 4 | 5 / 3 | 6 / 2 |
| 5 | 5 / 5 | 6 / 4 | 7 / 3 |
| 6 | 6 / 6 | 7 / 5 | 8 / 4 |

**What I'd like your view on**

1. **Should the limits follow the roster afterwards?** In the mock they do not. You press Moderate with four heroes and get 5 / 3. If you add a fifth hero later, the limits stay 5 / 3 until you open the sheet and press Moderate again. The other design stores the difficulty in the block and recalculates the limits whenever a hero is added or removed. I recommend the mock's way. The book has the Director set the limits. A montage in progress never has its finish line move on its own. Hand-typed limits never compete with a stored difficulty. The cost is one extra press after a roster change.

2. **No heroes on the board yet.** The mock then shows the book's five-hero numbers and says so under the buttons (picture below). The alternative is a small "Heroes" number in the sheet that starts at the board's count and can be changed, for a Director who sets limits before adding anyone. I left it out to keep the sheet small. Do you want it?

{{IMG:sc691-r1-limits-noheroes-dark.png}}

3. **The menu item is still called "Set limits…".** A user looking for "difficulty" may not look there. Rename it (for example "Set difficulty and limits…"), or leave it?

If you had something different in mind, such as the difficulty shown on the board itself or chosen when the block is first inserted, say so and I'll mock that instead.

**Two small things in these pictures that are not new.** The title sits very close to the first row, and the Success limit and Failure limit fields do not line up on their left edge. Both are in the sheet today (see the first picture). I plan to fix both in the same change unless you object.

---

For the record:

- The pictures are from the browser test harness, not real Obsidian. The final round will check the sheet in real Obsidian.
- The mock is real code with 16 unit tests on branch `sc691-montage-difficulty-by-heroes` (dse `34308f70`), not pushed, not landed. It adds nothing to the block's YAML. Type-check, lint and unit tests pass; no existing screenshot changed.
- If you approve this shape, what remains is the real-Obsidian tests, the docs page, the changelog line and an independent review.
