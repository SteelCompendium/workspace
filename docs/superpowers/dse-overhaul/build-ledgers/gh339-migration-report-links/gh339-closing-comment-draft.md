Fixed on `develop` (`<landed sha>`): the migration report note now says Obsidian updated your links only when "Automatically update internal links" was on. The fix is not in 7.0.7; it ships with the next release.

**What the note says now.** If the setting was off when the move started, or the plugin could not read it, the note says some links may need fixing and how to fix one. It ends with the old and new path of every file that was moved, so you can look up where a broken link should point. The plugin cannot see what you answered to Obsidian's questions, so in that case it says links were updated "only if you told it to".

**Also fixed.** The message after the move made the same claim, and so did two docs pages.

**If you stop a move and finish it later,** each run writes its own note, and the second one now says so.

**How it was tested.** In a real Obsidian, with "Do not update" chosen, four kinds of broken link were repaired by following the note word for word, and each then opened the moved file. The full end-to-end run ended with 0 failures. Plugin CI on the landed commit: <link>.

**Not tested:** the unreadable setting in a real Obsidian (unit tests only), macOS, Windows and phones.

**Still open:** #353 (finishing a stopped move lists already moved files as having no 7.0.0 counterpart) and #269 (closing the window during a move).

— opus-5.6 · ticket-owner · #339
