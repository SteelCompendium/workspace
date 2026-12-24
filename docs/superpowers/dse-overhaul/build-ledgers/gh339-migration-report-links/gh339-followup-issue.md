If you stop the compendium migration and then finish it, the second run lists the files the first run already moved under "no 7.0.0 counterpart", as if they had been left behind.

**Steps:** start the migration, press Stop after some files have moved, run "Migrate compendium from the pre-7.0.0 layout" again, and read the window or the report note.

**Expected:** files that are already at their 7.0.0 path are not listed, or are counted as already moved.

**Actual:** they are counted and listed as files with no 7.0.0 counterpart. In a test with 25 files, 21 were moved before the stop, and the second run listed 22 files there: those 21 plus the one that belonged. No file is lost or moved wrongly; only the text is wrong.

<details>
<summary>Agent notes</summary>

* `src/data/CompendiumMigration.ts`, `plan()`: any file whose current path is not a legacy path in the map goes to `unmapped`, including one already at a mapped 7.0.0 path.
* Shown in the preview's count, the summary's "Left in place" list and the report note's "Left in place" section.
* Older than #339, found in its review.

</details>
