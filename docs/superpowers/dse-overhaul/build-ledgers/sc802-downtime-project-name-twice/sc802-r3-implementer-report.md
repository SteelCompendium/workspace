# SC-802 round 3: implementer report (new split for the project card head)

**DONE_WITH_CONCERNS.** The rule is now `grid-template-columns: max-content auto auto`, in the SC-799 commit. v2 `c2429abde6` (SC-799), `cd3a0a3da5` (SC-802); workspace `6e3500af`.
Gates on the df253f3 build: unit 121/121; page-titles 20 PASS / 0 FAIL; chrome-panel 418 PASS / 0 FAIL.
Discover Lore fits one line again at the reviewer's widths, and "Discover" no longer breaks inside the word at any surveyed width.
**Differs from your expectation:** at 481 to 497 px, Build or Repair Road, Find a Cure and Learn From a Master also wrap their goal.
Fishing's band is 481 to 493 px, not 481 to 488. Only Fishing's head grows (110 to 131 px).
Workspace main moved to c277e136 during the run; not followed. The patch still applies there.

## What changed since round 2

- `v2/docs/stylesheets/steel-project.css`: the new rule, and its comment says what it does.
- SC-799 commit message and `DESIGN.md` sentence: rewritten; neither says "half" or names `fit-content(50%)`.
- `CHANGELOG.md`, SC-799 bullet: "the name and the goal now share the card's width, and whichever is shorter leaves its spare room to the other".
- `tests/e2e/page-titles.e2e.cjs`: Discover Lore's goal is on one line at 1440 px; the comment above the width loop now says what 1280 and 600 px are.

## Gates

`site-before-df253f3` is SC-796 alone; `site-after-df253f3` holds all three commits. All 66 scripts and stylesheets in each equal their commit.

| Gate | Result |
|---|---|
| `node --test tests/*.test.js` | 121 pass, 0 fail |
| `page-titles.e2e.cjs`, after | 20 PASS, 0 FAIL |
| `page-titles.e2e.cjs`, before | 14 PASS, 6 FAIL: the two project cases and the title check at 1280 and 600. The new 1440 check passes there |
| `page-titles.e2e.cjs`, after with round 2's 50% stylesheet swapped in | 19 PASS, 1 FAIL: the 1440 check, goal on 2 lines. File restored afterwards |
| `chrome-panel.e2e.cjs`, after | 418 PASS, 0 FAIL, first run |
| `node --check` on touched scripts | ok |

## Survey

"Changed" means the text lines of the head moved, or the line count or head size changed, by more than 0.6 px.
I compared text lines and not element boxes, because the new grid can stretch a box without moving any text.

Two passes, both `site-before` against `site-after`:
- The 22 pages (81 cards) at 1920, 1440, 1280, 1220, 820, 700, 600, 500, 481, 480 and 375 px, and in print at 1440, 1280, 794, 600, 481 and 480 px (1377 measurements).
- A sweep of the 16 project pages and the Downtime Projects chapter at every third width from 481 to 1920 px (24000 measurements).

Nothing changes at 480 or 375 px. No head overflows. No title or eyebrow has more lines than before.

| Card | Changes at (screen) | In print |
|---|---|---|
| Hone Career Skills | every width from 481 px up | 481, 600, 794, 1280, 1440 |
| Discover Lore | 481 to 823, 961 to 1066, 1222 to 1324 | 481, 600, 794 |
| Fishing | 481 to 493 | 481 |
| Build or Repair Road | 481 to 497 | 481 |
| Find a Cure | 481 to 497 | 481 |
| Learn From a Master | 481 to 497 | 481 |

The sweep's band edges are within 2 px; the last four rows' edges were then measured at every width.

### Goals with more lines than before

| Card | Where | What happens |
|---|---|---|
| Hone Career Skills | 481 to 1747 px | expected: the title was one letter per line and now takes 1 to 3 lines |
| Discover Lore | 481 to 823, 961 to 1066, 1222 to 1324 | the title was on two or more lines and now takes fewer; the head never grows |
| Fishing | 481 to 493 | title unchanged on 1 line, goal 1 to 2 lines, head 110.1 to 131.3 px |
| Build or Repair Road, Find a Cure, Learn From a Master | 481 to 497 | **not expected:** goal 1 to 2 lines; title unchanged on 2 or 3 lines; head height unchanged |

On Discover Lore, at about half of those widths the old title was wrapped between words rather than broken inside one (at 1280: title 2 lines to 1, goal 1 line to 2, head 121.5 to 113.3 px).
No card gains a goal line while its title sat on one line, apart from Fishing.

## Images

All dark, in this folder: `sc802-r3-hone-desktop-after.png`, `sc802-r3-discover-lore-1440-before.png`, `sc802-r3-discover-lore-1440-after.png`. I looked at all three.
`sc802-r2-hone-desktop-after.png` is replaced; I moved the old file to scratch (`superseded-sc802-r2-hone-desktop-after.png`).

## Patches and checks

- v2 on 86f1b88990: sc796-v2 then sc802-v2 apply with `git am`; the tree equals the branch's.
- v2 on b890d08a2a: sc345, sc346, sc782, sc791 (`git apply --index`, then commit), then sc796 and sc802, all apply.
- Workspace on db791e47: sc796 then sc802 apply with `git am -3`; bullets read SC-369, SC-803, SC-314, SC-342, SC-792, SC-796, SC-802, SC-799.
- Workspace on the newer c277e136: the same two apply with `git am -3`.

## State left behind

W at db791e47, v2 at 86f1b88990, steel-etl at df253f3; superproject and all eight submodules clean. Generated files restored, servers stopped, scratch worktrees removed.
In `/tmp/claude-1000/s/281410877227/scratchpad/sc802-r1-impl/`: `site-before-df253f3`, `site-after-df253f3`, the gate logs (`unit.log`, `titles-*.log`, `chrome-after.log`), `survey3.json`, `survey3-changes.txt`, `sweep3.json`, `sweep3-bands.txt`.

## Drive-by fixes

None.

## Follow-ups

1. **The 481 to 497 px wraps** on four cards. They follow from sharing the row evenly once the card is that narrow. I left the rule as the brief gave it.
2. **Workspace main is c277e136** (gh334 and verify docs; `CHANGELOG.md`, `DESIGN.md`, the pins for v2 and steel-etl unchanged by the diff I ran). steel-etl main is still df253f3.
3. **Long words still break** (your LOW-2 ticket): Craft Teleportation Platform at 481 to 556 px, the enhancement cards at 481 to 559 px. Unchanged by this work.
