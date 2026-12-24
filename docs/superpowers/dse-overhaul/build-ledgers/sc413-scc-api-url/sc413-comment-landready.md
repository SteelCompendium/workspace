**Every `url` in the SCC API now opens the right page. The live API changes at your next deploy.** Nothing is needed from you on this ticket.

Before, 685 of the 3,097 addresses led to a missing page. For example, the Basilisk companion:

- was `…/Browse/monster/companion/beastheart/statblock/basilisk/` (no such page)
- is now `…/Browse/monster/companion/beastheart/basilisk/`

The other 2,412 addresses are unchanged, and so is every page on the site.

**Why it happened.** The site moves some pages when it builds: it drops the `statblock/` folder, puts kit abilities under Kits, and groups chapters by book. The API did not know about those moves. Both now use the same rules, so they stay in step.

**How it stays fixed.** A test builds the site from all four books and checks that every API address opens the page carrying that entry's own code. If a change to the site settings ever leaves entries without a page, the data build now prints a warning with the count. It does not stop the build.

---

For the record: `steel-etl` `bbbaeb44`, based on `bf107768`. An independent reviewer checked the work and re-checked the fixes. 1,218 tests pass, 0 fail. The built site is byte-identical with and without the change (7,213 files). The branch is ready to land.
