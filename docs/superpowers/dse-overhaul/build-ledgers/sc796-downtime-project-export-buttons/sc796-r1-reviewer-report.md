# SC-796 round 1: reviewer report

**Summary**
- Verdict: READY. No blocking finding. Three Low findings; F1 and F2 are small CSS changes worth folding in, but neither has to hold the patches.
- F1 (new here): on touch tablets the always-visible plate covers the right end of the page's rule by 4 px; on phones it covers the diamond's lower tip. No text is covered anywhere.
- F2 (older, partly fixed here): a table wider than its box still gets a scrollbar in the PNG. On two trait pages that happens at desktop width too.
- F3: no test covers the rounded head (`clip-path`).
- Gates with the patch: unit 121/121, `chrome-panel.e2e.cjs` 394 PASS, 0 FAIL. Against the base: 120/121, and 309 PASS, 19 FAIL.
- The PNG fix is better or equal on every family at 1280, 768 and 375 px. The CHANGELOG bullet is true.
- Both older faults are confirmed at the base. The print one is wider than project pages.

## Findings

### F1. Low, new: the plate covers part of the page's rule on touch screens

- Where: `v2/docs/stylesheets/steel-chrome.css:269` and `:273` (patched file), `margin-top: 2.5em`.
- Case: any project page on a touch device wider than 480 px, such as an iPad. The plate is 44 px high, but 2.5em is only 40 px there because the text is 16 px, not the 19 px used on phones. The plate's top is 4.0 px above the rule's bottom edge at 768 and 1024 px, on all 16 pages (3 px above the line itself at 820 px). At 375 px the plate clears the line by 3.5 px but covers the lower tip of the diamond.
- With the Text size setting at 60% the overlap grows to 20 px (768) and 15.5 px (375). It then enters the H1's box, but not its letters on the two pages tried (Fishing and the longest title, Craft Teleportation Platform).
- The other families hide the rule, so only project pages show it. The implementer's "Nothing is covered" was measured at 1280 and 375 px only. The comment at `:264`, that 2.5em clears the plate "with margin to spare", holds only at 19 px text.
- Fix: in both touch blocks, after the existing rule, add `.md-typeset .pj.sc-chrome-anchor.sc-chrome-anchor { margin-top: max(3.1em, 58px); }`. Tried in the browser: the gap becomes 14.9 px at 375 and 14.0 px at 820, and the diamond is clear.
- Images: `sc796-r1-review-tablet-820.png`, `sc796-r1-review-margin-fix.png` (with the fix).

### F2. Low, older: a table wider than its box still gets a scrollbar in the PNG, and is cut off

- Where: `v2/docs/stylesheets/steel-export.css:25`. The new rule opens `.table-scroll-wrapper`, but Material's outer `.md-typeset__scrollwrap` still scrolls and grows the scrollbar instead.
- Case: `Browse/feature/elementalist/level-2/disciple-of-the-green/` and `.../2nd-level-specialization-feature/`, at 1280 px as well. The base PNG has the same scrollbar and the same cut-off column, so nothing got worse.
- Pages with a table wider than its box, of the 78 trait and project pages that have tables: 2 at 1280 and 768 px, 4 at 412 and 390, 5 at 375, 7 at 360, 64 at 320.
- Project pages: Fishing and Perfect New Recipe, at 360 and 320 px. The scrollbar shows in the Fishing PNG at 320; at 360 both PNGs are clean. No project page is affected at 375 px or wider.
- Fix: add `.sc-export-shooting .md-typeset__scrollwrap { overflow-x: clip; overflow-y: visible; }`. Tried on 5 page and width pairs: the scrollbar is gone. The column is still cut off, which needs a real fix of its own (follow-up). Also hide `.sc-export-shooting .table-scroll-wrapper.is-scrollable::after`, whose fade now falls across the text instead of at the edge (this second part is not tried).
- Otherwise shorten the comment at `:22-24`, which reads as if the scrollbar were solved.
- Image: `sc796-r1-review-png-wide-table.png` (base, patch, patch plus fix).

### F3. Low: the head's `clip-path` has no test

- Where: `v2/docs/stylesheets/steel-chrome.css:226`; tests in `v2/tests/e2e/chrome-panel.e2e.cjs`.
- Case: with that line removed, the project part of the e2e still passes 83 of 83, although the head's square corners would then paint over the card's round ones.
- Fix: one assertion on a project page that the head's computed `clip-path` is not `none`. Optional.

## Answers to the brief

1. **Toolbar.** Works on 16 of 16 pages.
   - One plate, no strip, four buttons that can be clicked, at 19 mouse widths from 320 to 1920 px and 3 touch widths. No horizontal scrolling.
   - Permalink equals the page's `scc-permalink`, "Copied" shows, the pin turns on, and the pins page lists Fishing and Imbue Treasure.
   - Tab reaches all four buttons, with the plate visible and a focus outline.
   - Site navigation stayed in the same document through index, Imbue Treasure, Fishing, back, index, a plain page and back: one plate or one strip each time, 0 page errors.
   - Print: identical to the base on all 16 pages, dark and light.
2. **Clip.** Nothing gets out. Full pages before and after at 1280 (dark, light) and 768 px (light): the cards differ by at most 6/255. Larger differences were only in the left navigation and the header, outside the card. Corners at 4x zoom look the same.
3. **Side effects.** None found.
   - The 5 rule pages and the Read chapter with project cards: no plate, strip still there, every card still clipped.
   - Five existing families at rest at 1280 px, dark, one page each: 0 differing pixels on four; on the stat block page the only differences above 8/255 are in the left navigation.
   - Rule page `crafting-project`: 606 pixels differ by at most 3/255; the other two rule and chapter pages compared show nothing in the content above 8/255.
   - No other script or stylesheet treats project pages as plain pages.
4. **Covering.** No text is covered at any width tested. At 1280 px the plate clears the rule by 0.4 px. See F1 for touch.
5. **Files for a reader.**
   - Markdown is clean on all 16 pages; 670 links, 0 dead.
   - It does not start with the page's name, so Craft Treasure copies as one unnamed paragraph. The stored Markdown of the ability, trait, malice and stat block pages I checked has no name either.
   - PNGs of Imbue Treasure and Fishing were opened: whole card, no buttons.
6. **Tests.** They fail without the fix. Removing one piece at a time: `overflow: visible` gives 4 FAIL, the prose clip 2, the frame offset 8, the head clip 0 (F3).
7. **Patches.** `git am` succeeds for v2 on 86f1b88990 and b890d08a2a, and for the workspace on 8dea3488 and on current origin/main 597694ee. No co-author trailer or AI attribution. No stale count of five; the two left in `steel-chrome.css` (`:60`, `:258`) are history and correct.
8. **PNG on other families.** Statblock, ability, featureblock, trait and minion pages: the blank strip on top is gone and the foot is whole. Pages with tables come out 1 px shorter per table. Kits have no PNG button.
9. **Older faults**, both at the base:
   - **Squeezed title.** Hone Career Skills: title box 0 px wide, 16 lines, at every width tested from 600 to 1920 px; fine at 480 and below. Also in `Browse/rule/downtime/research-project/` and `Read/heroes/downtime-projects/`. Discover Lore has a milder form (6 lines) at 600 px on its own page and on those two. No other page has a goal, cost or type text long enough. Cause: `steel-project.css:120` lets the title column shrink to nothing.
   - **Pale print in the dark scheme.** Confirmed in PDFs, not only in emulation. Affected: project cards (also inside rule pages), trait cards, class pages, and the H1 and breadcrumb on every page kind with a visible H1. Ability, kit, stat block and malice cards print a dark panel and stay readable. Worth a ticket for the whole site.

## Rulings

None turned out badly. R2 (the H1 stays) is what makes F1 visible.

## What else I ran

- `page-titles`, `cardhead-mobile`, `featureblock` and `pins-sections` e2e: exit 0 on base and patch.
- `pins-layout` e2e: exit 1 on both, at the same assertion (`pins-layout.e2e.cjs:26`). Older; not investigated.
- The author's sites: scripts and stylesheets equal the base and patched files, and the two sites differ only in 8 of the patched files.

## State

- W was never written to: clean, HEADs 8dea3488 and 86f1b88990. I did run `git fetch origin` there, which updates remote-tracking refs only.
- The author's sites are unchanged. My web servers are stopped.
- Scripts, logs and images: `/tmp/claude-1000/s/281410877227/scratchpad/sc796-r1-review/`.
