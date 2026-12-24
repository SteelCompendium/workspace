**Fixed and ready to land: statblocks with stamina like `5 | 5`, or with an empty EV, now survive being written to sc-md markdown and read back.** Nothing is needed from you to land it.

Checked by writing all 527 statblocks in the unified data and reading them back:

* **Pipe in stamina:** 46 statblocks lost stamina and free strike, and 18 of those also lost stability. Now none do. The writer escapes the pipe in every table cell, and the reader understands the escape.
* **Empty EV:** 85 statblocks lost it. Now none do.
* The writer's output changed only for those 46 statblocks, and only in their tables.

**I decided part 3 without you: the SDK does not read the published `md` files.** Splitting `Minion Ambusher` would not have made them readable. Today none of the 527 come back intact, and every one loses its name. The same data is already published as JSON and YAML, which the SDK reads. The README and the reader's code comment now say this. If you do want the SDK to read those files, that is a separate feature; say so and I'll file it.

npm users get the fix with the next SDK release. The changelog entry is under Unreleased and I did not bump the version; publishing is yours.

**Older problems found on the way, not fixed here (both in Backlog)**

* SC-748: two table rows in the Monsters book source are missing a pipe. Iron Jaws (Gnoll Malice) is published as two broken abilities, and Net Trap (Lizardfolk Malice) loses its keywords, usage, distance and target.
* SC-749: abilities also lose their place on the sc-md round trip. In 126 statblocks a cost, a usage or some effect text comes back in the wrong field.

**For the record**

* `data-sdk-npm` commits `210cdd4` (fix) and `efeecb5` (one more test, wording), on top of `v3` (`940f281`).
* Build clean, 16 of 16 test suites, 461 tests (448 before). An independent review repeated the build, the tests and the 527-statblock check with its own script, and found nothing blocking.
