**Links in the Heroes book no longer start or stop in the middle of a word.** "l" plus a linked "and prone" is now "land" and a linked "prone". Nothing needed from you. The site and data change at your next deploy.

There is no auto-linker in the build. The bad links were typed into the Heroes book source, most likely by the old scripted link passes. The other three books had none.

I fixed 130 links. The book's wording is unchanged.

- **Power roll results:** "WEAK, prone" now links only "prone". The comma used to be inside the link.
- **Word endings:** "bonuses", "teleported" and similar are now linked as whole words. Before, the "es" or "ed" was left outside.
- **Connecting words:** "prone and" and "are prone" now link only "prone".
- **Ordinary words:** "arranged", "impatience", "instability", "renowned", "implementing", "objectively" and "interested" are no longer linked, because they are not used as game terms there.

**To stop it coming back:** `gen`, which every deploy runs, now prints a warning with the file and line when a link splits a word. It does not stop the deploy. A test also fails if any of the four books contains such a link. The script that inserts links now skips these matches.

I filed SC-755 (Backlog) for the three link-audit scripts, which no longer give useful results.

Details: steel-etl `910d006`, `07c6f21`, `c5ae41f`, `a04f1f1`, `069d2e4`, `15e9474`. All steel-etl tests pass, the four books give no warnings, and every finding from an independent review is fixed. No SCC codes changed, and there is no commit to the v2 repo.
