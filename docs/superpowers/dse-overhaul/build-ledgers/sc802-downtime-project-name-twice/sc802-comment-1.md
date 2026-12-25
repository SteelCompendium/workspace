**Can the v2 patch for this ticket go live, together with SC-796's?** It shows each downtime project's name once, on the card. Pushing v2 deploys the site, so nothing has been pushed yet.

Before:

{{IMG:sc802-r1-desktop-before.png}}

After:

{{IMG:sc802-r1-desktop-after.png}}

## What you're approving

1. **The page title and the divider under it are gone on all 16 project pages.** Ability, trait, kit and stat block pages already work this way.
2. **A long goal now shares the row with the card's title instead of squeezing it.** This is SC-799, and I put its fix in the same patch. On Hone Career Skills the card's title was one letter per line, so without the page title you could not have read the name.

Hone Career Skills before:

{{IMG:sc802-r2-hone-desktop-before.png}}

After:

{{IMG:sc802-r3-hone-desktop-after.png}}

Discover Lore changes in the same way in narrower windows. In windows about 480 to 500 px wide, the goal on four other project cards now takes two lines instead of one.

**SC-796 has to go live first or at the same time.** Without it, the page's link and pin buttons would lie on top of the card.

**If you say yes,** an agent pushes both patches to v2 and adds the CHANGELOG and DESIGN.md text. That finishes SC-799 too. **If you say no,** nothing changes on the site.

## Details

An independent reviewer checked all 16 pages from phone to desktop width, in dark, light and print. No other page loses its title. I had one small point fixed after the review, and all tests pass (121 unit, 20 page title and 418 button bar checks).

I filed SC-804 for an older fault: in narrow windows some project card titles break in the middle of a word.

The patches are `sc802-v2.patch` (v2 commits `c2429abde6` and `cd3a0a3da5`) and `sc802-workspace.patch` (`6e3500af`), in this ticket's ledger folder. They go on top of SC-796's, and also apply together with the v2 patches waiting for SC-345, SC-346, SC-782 and SC-791. steel-etl needed no change.
