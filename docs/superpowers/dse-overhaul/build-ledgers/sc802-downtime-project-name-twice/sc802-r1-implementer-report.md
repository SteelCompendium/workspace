# SC-802 round 1: implementer report

**DONE_WITH_CONCERNS.** The 16 project pages now show the name once, on the card. Gated at workspace c92cc433, steel-etl 02fc1e6, v2 86f1b88990.
Patches: `sc802-v2.patch` (0438435e64) and `sc802-workspace.patch` (ba4c5dfe), one commit each on top of SC-796's. Trees are clean at their bases.
Gates at 02fc1e6: unit 121/121; page-titles all pass on after, only the two project cases fail on before; chrome-panel 418 PASS / 0 FAIL.
**Concern (older fault, not fixed):** on Hone Career Skills above 480 px the card title has zero width and reads one letter per line.
With the page title gone, that page shows no readable horizontal name. A tested two-line fix is under Follow-ups; it is your call.
Four of the older v2 patches are plain diffs, so `git am` rejects them; `git apply` works.

## What changed

v2 (on top of SC-796):
- `docs/stylesheets/steel-project.css`: the two adjacency selectors that hide the H1 and the rule, with a comment.
- `docs/stylesheets/steel-chrome.css`: the two `margin-top: max(3.1em, 58px)` rules and their comment paragraph removed.
- `docs/javascripts/scc-card-copy.js`: header comment back to its wording before SC-796.
- `tests/e2e/chrome-panel.e2e.cjs`: comments restored; the rule-diamond measurement removed, since no listed page shows a rule above its card. Tablet run and all checks kept.
- `tests/e2e/page-titles.e2e.cjs`: Fishing and Imbue Treasure (hidden) and the four guard pages. One addition beyond the brief: the two project cases also check that the rule is hidden.

Workspace:
- `DESIGN.md`: the copy-link row has its plain sentence back.
- `CHANGELOG.md`: one bullet directly below SC-796's. Order is SC-314, SC-342, SC-792, SC-796, SC-802.

I searched `docs/javascripts`, `docs/stylesheets`, `tests`, `.repo-docs` and `DESIGN.md` for other claims that project pages keep their title or rule, and found none.

## Gates

All on a fresh build at steel-etl 02fc1e6 (`gen`, `site`, `mkdocs build` in 201 s).
`site-before-02fc1e6` is that build with SC-796's versions of the three changed assets. All 66 scripts and stylesheets in `site-after-02fc1e6` equal v2 HEAD.
The same gates gave the same numbers on the earlier c0c9fb6 build.

| Gate | Result |
|---|---|
| `node --test tests/*.test.js` | 121 pass, 0 fail |
| `page-titles.e2e.cjs`, after | all pass (17 lines) |
| `page-titles.e2e.cjs`, before | exit 1; 4 FAIL lines, H1 and rule for Fishing and Imbue Treasure; nothing else |
| `chrome-panel.e2e.cjs`, after | 418 PASS, 0 FAIL |
| `node --check` on the three touched scripts | ok |

## Browser evidence

Measurements and images were taken on the c0c9fb6 build. All 16 `Browse/project/*/index.html` files are byte-identical in the 02fc1e6 build,
as are `javascripts/`, `stylesheets/` and `assets/`, so they stand. Other pages (families, guard pages) were not re-measured; page-titles re-checked four guards.

- **Name count:** before 2, after 1, on every page and width. The exception is Hone Career Skills at 1280 and 820: before 1, after 0, because the card title has zero width (Follow-ups). The table below has every page.
- **Gap, breadcrumb to card (px), projects after against the other families:**

| Width | Project | Kit (Cloak and Dagger, Panther) | Ability (Dragon Breath) |
|---|---|---|---|
| 1280 | 54.0 | 54.0 | 44.0 |
| 820 touch | 60.0 | 60.0 | 60.0 |
| 375 touch | 67.5 | 67.5 | 67.5 |

  Projects match kits at all three widths. On desktop they sit 10 px lower than ability pages.
- **Plate on touch:** overlaps nothing. It clears the breadcrumb by 16.0 px at 820 and 23.5 px at 375, the same as kit and ability pages.
- **Browser tab title:** unchanged on all 48 page and width pairs.
- **Card appearance:** 48 of 48 pairs have the same size and the same offsets, colors and fonts for every rendered element (crest entries differ only by rounding; raw offsets are equal).
  Pixels, with both cards moved to the same spot and everything else hidden: 47 of 48 are byte-identical. Discover Lore at 820 never matched as one tall picture (same-site renders also varied), but all six 400 px bands are byte-identical.
- **Print, Fishing:** H1 and rule hidden, "FISHING" visible on the card, plate absent.
- **Titles that stay:** Projects index, Downtime Projects chapter, Crafting Project, Research Project, Imbue Armor, Imbue Implement and Imbue Weapon show their H1 before and after at all three widths.
- **Site-wide:** 22 built pages hold a project card. The selector matches exactly the 16 under Browse > Projects.
- **Images** (in this folder): `sc802-r1-desktop-before.png`, `-desktop-after.png`, `-desktop-after-light.png`, `-phone-before.png`, `-phone-after.png`. I looked at all five.

## Patch checks

- v2, scratch worktree at origin/main b890d08a2a: sc345, sc346, sc782 and sc791 are plain diffs and `git am` stops on them ("Patch format detection failed"). With `git apply --index` and a commit for each, then `git am` of sc796-v2 and sc802-v2, all six apply in order.
- v2: sc796-v2 then sc802-v2 apply alone with `git am`, at b890d08a2a and at 86f1b88990.
- Workspace, scratch worktree at c92cc433: sc796-workspace then the regenerated sc802-workspace apply with `git am -3`; bullet order is SC-314, SC-342, SC-792, SC-796, SC-802.
- Scratch worktrees removed.

## State left behind

- W at c92cc433, v2 at 86f1b88990, steel-etl at 02fc1e6; superproject and all eight submodules clean. Generated files restored. Web servers stopped.
- Ignored build leftovers remain in W (`v2/site`, `.venv`).
- For the reviewer, in `/tmp/claude-1000/s/281410877227/scratchpad/sc802-r1-impl/`: `site-before-02fc1e6` and `site-after-02fc1e6`; the gate logs (`unit.log`, `titles-before.log`, `titles-after.log`, `chrome-after.log`, all from 02fc1e6); the measuring script and its data (`evidence2.cjs`, `evidence.json`, from c0c9fb6).
  `site-before` and `site-after` there are the older c0c9fb6 copies.

## Drive-by fixes

None.

## Follow-ups

1. **Project card title squeezed by a long goal** (older fault, in the before build too). The goal column is `auto`, so a long goal takes the whole row.
   Hone Career Skills: title width 0 at every width tested from 500 to 1920 px. Discover Lore: narrower than its longest word, so it breaks mid-word, at 1220, 700, 601, 600 and 500 px (width 0 at 500).
   Trial fix, injected in the browser and not committed:
   ```css
   @media (min-width: 30.0625em) {
     .md-typeset .pj__head.sc-head { grid-template-columns: auto minmax(0, 1fr) fit-content(50%); }
   }
   ```
   At 1280, 820, 601 and 500 px it changed only those two pages (Hone title 0 to 214-314 px).
   Images: `sc802-r1-hone-title-squeezed.png`, `sc802-r1-hone-candidate-fix.png`. It involves a layout choice (how the goal shares the row), so I did not take it.
2. **Mid-word breaks in narrow titles:** Craft Teleportation Platform at 500 and 320 px, and Go Undercover at 320 px, take one line more than they have words. The trial fix does not address this.
3. **Ledger fact:** six other pages carry project cards further down, not five. Imbue Weapon (`Browse/rule/treasure/imbue-weapon/`) is the sixth. It is unaffected.
4. **Landing note:** sc345, sc346, sc782 and sc791 need `git apply`, not `git am`.
5. **Weak check:** on project pages (as on other families with a hidden H1 and rule) chrome-panel's "panel clears the last rendered element above" now has nothing to measure and passes by default. It could measure against the breadcrumb.

## Per-page table

Each cell reads `H1 / rule / times the name shows as title text; gap in px from what is last above the card; plate clearance on touch`.
Before, "what is last above" is the rule. After, it is the breadcrumb.

| Page | 1280 before | 1280 after | 820 before | 820 after | 375 before | 375 after |
|---|---|---|---|---|---|---|
| build-airship | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| build-or-repair-road | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| community-service | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| craft-teleportation-platform | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| craft-treasure | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| discover-lore | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| find-a-cure | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| fishing | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| go-undercover | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| hone-career-skills | yes / yes / 1; 34.0 | no / no / 0; 54.0 | yes / yes / 1; 58.0; 14.0 | no / no / 0; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| imbue-treasure | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| learn-from-a-master | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| learn-new-language | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| learn-new-skill | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| perfect-new-recipe | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
| spend-time-with-loved-ones | yes / yes / 2; 34.0 | no / no / 1; 54.0 | yes / yes / 2; 58.0; 14.0 | no / no / 1; 60.0; 16.0 | yes / yes / 2; 58.9; 14.9 | no / no / 1; 67.5; 23.5 |
