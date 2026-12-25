# SC-796 round 2: fix brief (implementer)

The review says ready, with three Low findings. Fix all three. `L` and `W` are as in `sc796-r1-implementer-brief.md`, whose working rules, gates and delivery steps still apply. The findings, with the reviewer's evidence, are in `L/sc796-r1-reviewer-report.md`.

1. **F1** `steel-chrome.css:269` and `:273`: on touch screens the plate is taller than the space reserved for it and covers part of the page's rule. In both touch blocks add `.md-typeset .pj.sc-chrome-anchor.sc-chrome-anchor { margin-top: max(3.1em, 58px); }`, with a short comment that says why only project pages need it (their rule is visible). The reviewer measured 14.9 px clear at 375 and 14.0 px at 820. Let the e2e's phone clearance check cover it, on a touch tablet width (820) too, and count the diamond on the rule.
2. **F2** `steel-export.css:25`: a table wider than its box still gets a scrollbar in the PNG, from Material's outer wrapper. Add `.sc-export-shooting .md-typeset__scrollwrap { overflow-x: clip; overflow-y: visible; }`. The cut-off column stays; that is a separate ticket, so leave it alone and do not claim it in the CHANGELOG.
3. **F3** `chrome-panel.e2e.cjs`: on a project page, assert that the head's computed `clip-path` is not `none`. Show that it fails without the line.

Out of scope: the squeezed title on Hone Career Skills, dark printing, the visible H1, the stale test copy.

Work from the patches: `git am` each on its base in W (v2 86f1b88990, workspace 8dea3488), amend, write both patch files again under the same names, then reset to the bases as before and check that they still apply (v2 also on b890d08a2a, workspace also on current origin/main). Update the CHANGELOG or DESIGN only if a sentence stops being true. No new site build is needed: copy the changed files into your `site-fix`.

Rerun the unit tests and the whole `chrome-panel.e2e.cjs`. Look at, and save: `L/sc796-r2-mobile.png` (Imbue Treasure, 375 px, touch), `L/sc796-r2-tablet.png` (820 px, touch), `L/sc796-r2-png-wide-table.png` (disciple-of-the-green at 1280 px), and a new `L/sc796-r2-hover-dark.png` like the first one.

Return the new commit shas, the gate numbers, the exact diff against the round 1 patches, and the paths. Same final-text rules as before.
