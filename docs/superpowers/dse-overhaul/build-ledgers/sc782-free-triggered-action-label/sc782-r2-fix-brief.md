# SC-782 round 2: fix brief

The review of 251848c passed the Go code and the patch, and asks for three small fixes. Rulings R10 to R13 in `sc782-decisions.md` cover them; the findings in full are in `sc782-r1-reviewer-report.md`. The round 1 brief's worktree rules, working rules and return format still apply.

1. **F1 / R10.** `W/steel-etl/input/beastheart/Draw Steel Beastheart.md:1534`: change `@action: Triggered Action` to `@action: Free Triggered Action`. Leave line 1724 (Death and Violence) alone. Change no other text.
2. **F4 / R13.** `TestActionInfo_GeneratedActionTypes` in `internal/site/ability_cards_test.go`: also compare the glyph in every case, and show that a wrong glyph for "Free Maneuver" fails it.
3. **F1 and F3 / R10 and R12.** The bullet in `W/CHANGELOG.md`:
   - The count is 19, and the 19th, This One's Yours (Beastheart, Level 2), said "Triggered Action" on its own page as well, and in the data files. The bullet's opening becomes "Site and data".
   - One sentence says that the cards in Search & Filter on the Features page keep the old labels for now.
   - Keep it as short as it can be with that in it.

Out of scope: F2, the "Main Action" label where This One's Yours is nested in another page (SC-787), and the layout and `boldNums` faults (SC-786, SC-785).

Fetch first. If main is still at 88c43e9 / 100b0db4, no rebase is needed; if it moved, rebase onto the new tips and report them. Amend both existing commits, so that there is still one in each repo, and point the superproject commit at the new steel-etl sha and name it in the subject.

Then build data and site at the new tip and compare with 251848c. Expected: only This One's Yours and its parent feature change, in about 4 site pages and 16 data files. List them. Run all the gates again, with the node tests on the patched script, and confirm that the patch still applies. Restore the generated files and leave all trees clean.

Add a "Round 2" section to `sc782-r1-implementer-report.md`.
