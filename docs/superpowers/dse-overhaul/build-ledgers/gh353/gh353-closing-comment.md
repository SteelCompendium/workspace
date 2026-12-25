Fixed on `develop` (`LANDED_SHA`): when you finish a stopped migration, the files the first run moved are no longer listed as having "no 7.0.0 counterpart". It ships with the next release.

**What you see now.** The window and the report note say how many files are already at their 7.0.0 path. The "Left in place" list holds only files that really have no counterpart. In the test, a run stopped after 4 of 25 files and then finished says "4 file(s) were already at their 7.0.0 path", and lists only the user's own note.

**For you to veto:** those files are counted, not named, because there can be about 2,000 of them. This includes a note of your own that sits at a 7.0.0 path. If it blocks a move, the "Not moved" list still names it.

**Not changed:** which files are moved, backed up or updated. In 1,500 random test folders, the old and new versions made the same moves and left the same files.

**One case still reads wrong:** if you Sync, then put old compendium files back and run the migration again, about 1,000 files from the Sync are still listed as having no counterpart. I left it because it is rare and only the text is wrong.

**Found along the way:** #366. For some older releases, pages moved into a folder that differs only in capital letters are never updated, and Sync adds a second copy.

**How it was tested.** On this change, the full end-to-end run ended with 0 failures and the lifecycle run passed 65 of 65. Not tested: a real Mac or Windows disk, and phones.

— opus-5.6 · ticket-owner · #353
