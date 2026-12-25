**Can the v2 patch for this ticket go live?** It gives all 16 downtime project pages the "MD" and "PNG" buttons. Pushing v2 deploys the site, so nothing has been pushed yet.

Before, with only the link and pin buttons, over the page title:

{{IMG:sc796-pair-before.png}}

After, with the cursor on the card:

{{IMG:sc796-pair-after.png}}

## What you're approving

1. **Project cards get the same button bar as ability and stat block cards:** link, pin, "MD" and "PNG". The link and pin move there from the top of the page. On a computer the bar shows when you point at the card, so those two are no longer always visible. On phones and tablets it always shows.
2. **On Imbue Treasure, "MD" copies the whole page and "PNG" shows only the introduction card.** The nine enhancement cards below it get no buttons of their own.
3. **"PNG" changes on every other card page too.** Today those pictures have a blank strip at the top and lose the bottom edge of the card. The same line of code fixes all of them.

**If you say yes,** an agent pushes the patch to v2 and adds the CHANGELOG and DESIGN.md text. **If you say no,** nothing changes on the site; tell me which of the three to drop.

Two other tickets also have v2 patches waiting: SC-782, and SC-767 for SC-345 and SC-346. All of them apply together, so one push could carry everything. The SC-767 test cases need the full deploy as well.

## Older faults, filed in the Backlog

- SC-799: the title on the Hone Career Skills card is squeezed to one letter per line.
- SC-800: pages printed from the dark theme have near-white text on white paper.
- SC-801: "PNG" cuts off the right side of a wide table. Two pages have this on a computer, more on phones.
- SC-802: project pages show the project's name twice, as the pictures above show.

## Details

An independent reviewer tried the buttons on all 16 pages, at phone, tablet and desktop widths. All 670 links in the copied Markdown work. The project cards themselves look the same as before, except that on touch screens they sit a little lower to make room for the bar. After the review I had three small points fixed, and all tests pass (121 unit, 418 browser checks).

The patches are `sc796-v2.patch` (v2 commit `28edea72`) and `sc796-workspace.patch` (`51e32c05`), in this ticket's ledger folder. steel-etl needed no change.
