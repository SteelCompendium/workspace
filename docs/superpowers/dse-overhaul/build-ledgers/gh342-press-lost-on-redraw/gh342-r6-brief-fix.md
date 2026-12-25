# gh342 r6 — one small fix, then the final battery

Scope: `src/framework/host/pressCarry.ts` (`shownOn`) and its tests. Nothing else.

**Finding (r5, verbatim core):** "the added click can act on a box the redraw has just reset. Without a pending edit of its own, `shownOn` ignores input values. With one, it ignores `checked`. A counter and a project card share a callout. Type Roll 15 and Points 17. Press + on the counter. About 0.35 to 0.4 s later, press 'Add project roll'. The counter's save redraws the project card with empty boxes, and the tracker clicks there. `roll: 0, points: 0` is saved to the note."
**And:** "a name made of a symbol and a number is masked. Heroes '🐉 1' and '🐉 2' [...] add `\p{So}` to the character class."

1. Fetch; rebase if `origin/develop` moved past `bc8497dd`.
2. Apply `gh342-r5-prescribed.patch` from the ledger dir (`shownOn`, `draftsOf`, `\p{So}`). Check whether a `select` holds an unsaved choice on any card (`grep` `src/elements`, `src/framework/kit`); if one does, include it. Tidy the comment to the file's style, and state what is still confusable.
3. jest: party with a typed award and project with typed roll boxes, each redrawn mid-press: no click. The same cards with untouched boxes: one click. A ticked checkbox reset by the redraw while the card has an edit pending: no click. "🐉 1" / "🐉 2": no click. A stepper value changed by another pane: still one click. Mutate each rule once, show red.
4. In real Obsidian, once each: the counter + project callout above (nothing written), and `G-S342`, `G-S83`, `G-S61` alone.
5. Commit, then the whole battery on that head, nothing carried over. Expected: jest 16076 / 1 plus yours, lifecycle 66/66, e2e 1038/1045 0 failed, shots 656, freeze 320/320, parity 0/0/24, `styles.css` hash unchanged.

No attribution trailers, no push. Report `gh342-r6-fix.md` in the ledger dir: head and base sha, red proofs, gate table, `main.js` hash, what you did not verify.
