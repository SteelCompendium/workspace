The Beastheart ability cards now show their Ferocity cost on the Beastheart class page, on the page of the feature that grants them, and in the class chapter under Books. This is ready to land and goes live with your next deploy.

{{IMG:sc793-r1-class-page.png}}

That covers all 44 abilities with a cost. Shadowmeld and Feral Strike now show "Signature" on the larger pages too, as on their own pages.

**A question for later, in SC-794:** are Shadowmeld and Feral Strike really signature abilities? The site and the data say so, but the text in our copies of the books doesn't. It needs a look at the printed books. This change only makes the existing label show in more places.

**One change in the data files, which you may veto.** In the `md-linked` format, more headings now carry site codes next to the ones already there: `data-cost` on the Beastheart abilities, and `data-subtype` on every ability our source marks as signature, triggered or free strike. The cards read the cost and the "Signature" badge from these. The other formats are unchanged.

**Details:** the site used to guess "Signature" from the sentence above a card. It now reads it from the source, and no card lost its badge. An independent reviewer compared 1,888 of these cards with the abilities' own pages: 139 badges were missing before, none are now. steel-etl `4a529a4`, workspace `da433786`.
