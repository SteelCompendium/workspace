"Copy as Markdown" now gives clean headings on the 241 pages that had the problem. This is ready to land and goes live with your next deploy.

`## Trinity of Trickery {data-scc="…" data-cost="9 Wrath" data-subclass="trickery"}` now copies as:

```
## Trinity of Trickery (9 Wrath)
```

`## This One's Yours {…}` copies as `## This One's Yours`. The pages, their cards and the data files are unchanged.

**Two choices you may veto:**

- The cost goes in the heading, as the Heroes book prints it. The Beastheart book has no cost in its headings, but the copy shows it there too, because it would otherwise be lost.
- The "Signature" label, the subclass and the action type are left out of the heading. The books' headings don't have them either.

**Two older faults, filed in the Backlog:**

- SC-795: the data files contain 160 of our own `<!-- @type: … -->` comments. The copied text of the summoner fixture pages has some of them too.
- SC-796: the downtime project pages have no "MD" or "PNG" button.

**Details:** an independent reviewer clicked the button on every one of the 241 pages and found no site codes left. All 512 costs match the old values. steel-etl `58a0654`, workspace `261e4e9c`.
