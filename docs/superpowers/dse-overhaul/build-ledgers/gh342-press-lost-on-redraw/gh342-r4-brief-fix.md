# gh342 r4 — fix round

Read `gh342-r3-review.md` (findings verbatim) and the ledger's D7b and rulings. Scope: HIGH-1, LOW-1, LOW-3. LOW-2, #367, #368 and the sidebar are out of scope.

1. Fetch and rebase onto `origin/develop` (`e612bbf1` when written; it may move, say what you landed on).
2. **HIGH-1:** start from `gh342-r3-prescribed-fix.patch` in the ledger dir. Before you accept its row-key list, `grep` every `data-*` attribute that `src/elements/**` and `src/framework/kit/**` put on a repeated row or cell (party, encounter, project, hero, montage, negotiation, skills, initiative groups and squads) and add the ones that name a row. List what you found and what you left out, with the reason. The key check also applies when the card has an edit pending.
3. Say in the code comment what can still be confused: rows named only by a number and carrying no key.
4. **LOW-1:** return early when the pressed node is no longer in the card. Test it.
5. **LOW-3:** one test row per listed gap. Mutate each rule once and show the test goes red.
6. **Tests for HIGH-1:** jest: "Ogre #1" / "Ogre #2", "Hero 1" / "Hero 2", two rows with the same text and different keys, and a plain value changed by another pane that must still count. Lifecycle: add a two-pane initiative tracker trial to `G-S342`: pane A selects Ogre #2, pane B's press on "Remove condition" is redrawn mid-press; Ogre #2 keeps its condition in the note. Show it red on `79e8ccff` and green on your head.
7. Correct "numbers are ignored" in `.repo-docs/architecture.md`.

Do not change G-S61. Commit after each step. No Claude/AI attribution, no Co-Authored-By trailer.

## Gates on the final head
The whole battery as in r2 (full lifecycle and e2e under the host lock). Expected: common brief numbers plus your additions; lifecycle 66/66; freeze 320/320, baseline untouched; `styles.css` hash unchanged. Give the `main.js` hash.

## Report
`gh342-r4-fix.md` in the ledger dir: head and base sha, finding-to-commit table, red proofs, the row-key survey, gate table, what you did not verify.
