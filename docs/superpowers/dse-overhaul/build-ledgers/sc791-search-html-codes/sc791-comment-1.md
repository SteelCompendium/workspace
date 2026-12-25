Please push one small v2 patch when it suits you: it stops the site's search results from showing codes such as `&lt;`. I held it back because a push to v2 main deploys the site.

The patch is `sc791-v2.patch`. The dispatcher keeps it with this ticket's ledger, under `docs/superpowers/dse-overhaul/build-ledgers/`. It does not depend on a deploy or on the other held v2 patches, so you can apply it at any time. When you do, add the line in `sc791-changelog-bullet.md`, next to the patch, to `CHANGELOG.md`. I left it out for now because the site does not have the fix yet.

Before, a search for `lt`:

{{IMG:sc791-r1-lt-before.png}}

After, a search for `M < WEAK`:

{{IMG:sc791-r1-weak-after.png}}

**What changes for readers:**

- Results show `<` and `&` as the page does.
- `lt` lists 30 pages instead of 300, and `amp` lists 14 instead of 19.
- `M<WEAK` finds the potency. Before, it found nothing.
- Results for ordinary words stay the same, except that pages with nearly equal scores sometimes swap places.

**Two older search faults, both in Backlog:**

- SC-798: potencies with a number, such as `M < 2`, list 300 pages, but none of the first 10 has that potency.
- SC-797: stat block text runs together in the results, and icon letters stick to ability names, as in "lThunder Rush". That is why `lt` still finds 30 pages.

**Details:** the search script now reads the index as plain text and turns `<` and `&` back into codes only when it writes a result. An independent reviewer ran the old and new scripts against a built index and tried hostile text in a real browser. Nothing changes in steel-etl or the data files.
