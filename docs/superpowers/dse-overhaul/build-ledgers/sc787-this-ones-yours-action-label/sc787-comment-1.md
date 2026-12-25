This One's Yours now says "Free Triggered Action" on the three pages where its card said "Main Action": the Beastheart class page, the level 2 feature's page, and the class chapter under Books. This is ready to land and goes live with your next deploy.

{{IMG:sc787-r1-feature-page.png}}

The feature's own card on the Level 2 list and in Search & Filter changes too: it says "Grants the This One's Yours free triggered action" instead of "Grants the This One's Yours ability".

**One change in the data files, which you may veto.** In the `md-linked` format, the headings of three Beastheart abilities (This One's Yours, Death and Violence, For the Pack!) now carry `data-action-type="…"`, next to the codes already there. The card reads the action type from it. The other formats are unchanged.

**Two new tickets, both in Backlog. Both faults are older than this change:**

- SC-793: on the Beastheart class page, the ability cards don't show their Ferocity cost. Rain of Fire, for example, says "5 Ferocity" only on its own page. It affects 44 abilities, on three pages each, and two signature abilities lack their "Signature" badge in the same way.
- SC-792: "Copy as Markdown" also copies the heading codes, on 243 pages.

**Details:** this ability is the only one in the four books without a keyword and action table, so its card had no action type to read. An independent reviewer built the site from both versions and found only the changes above. steel-etl `6cc440b`, workspace `ba78a1e1`.
