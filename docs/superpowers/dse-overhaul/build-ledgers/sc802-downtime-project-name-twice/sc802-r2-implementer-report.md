# SC-802 round 2: implementer report (SC-799 title fix)

**DONE_WITH_CONCERNS.** The fix is in as its own commit: v2 `a27716e2f4` (SC-799), then `794f070999` (SC-802). Workspace is `3110d952`.
Hone Career Skills' title is readable at every width. Only that card and Discover Lore change.
Gates on the 02fc1e6 build: unit 121/121; page-titles 19 PASS / 0 FAIL; chrome-panel 418 PASS / 0 FAIL on the rerun.
The first chrome-panel run was 417 / 1, on a Read-chapter check that did not recur.
**Concerns:** origin moved during the run (workspace 23ce40b1, steel-etl 7142049); not rebuilt. "Discover" still breaks at 481 to 500 px.

## What changed since round 1

- `v2/docs/stylesheets/steel-project.css`: `.md-typeset .pj__head.sc-head { grid-template-columns: auto minmax(0, 1fr) fit-content(50%); }` with a comment.
  The query is `@media not all and (max-width: 30em)`, the literal complement of `steel-cardhead.css`'s `(max-width: 30em)`.
  My trial rule said `min-width: 30.0625em`, which left a gap between 480 and 481 px.
- `v2/tests/e2e/page-titles.e2e.cjs`: at 1280 and 600 px, no word of the Hone Career Skills card title breaks across lines.
- `CHANGELOG.md`: an SC-799 bullet directly below SC-802's, naming the three places (confirmed: own page, Research Project rule page, Downtime Projects chapter).
- `DESIGN.md`: **beyond the brief**, one sentence in the card header section recording the half-width cap. Drop it if you prefer.
- The workspace commit keeps its SC-802 subject; its body names SC-799.

## Gates

`site-before-02fc1e6` is SC-796 alone; `site-after-02fc1e6` holds SC-796, SC-799 and SC-802. All 66 scripts and stylesheets in each equal their commit.

| Gate | Result |
|---|---|
| `node --test tests/*.test.js` | 121 pass, 0 fail |
| `page-titles.e2e.cjs`, after | 19 PASS, 0 FAIL |
| `page-titles.e2e.cjs`, before | 13 PASS, 6 FAIL: the two project cases (H1 and rule) and the title check at 1280 and 600 |
| `chrome-panel.e2e.cjs`, after, run 1 | 417 PASS, 1 FAIL: `read-chapter keeps its own page-tier action strip (.sc-pageact present=false)` |
| `chrome-panel.e2e.cjs`, after, run 2 | 418 PASS, 0 FAIL |
| `chrome-panel.e2e.cjs`, before | 418 PASS, 0 FAIL |
| `node --check` on touched scripts | ok |

The failed check looks for an element that a script adds, so a stylesheet cannot change it. It reads the page a fixed 600 ms after load.

## Every card head that changes

Surveyed 22 pages, 81 cards, at 1920, 1280, 1220, 820, 700, 600, 500, 481, 480 and 375 px and in print at 1280, 794, 600, 481 and 480 px
(1215 measurements, `site-before` against `site-after`). The brief names four treasure rule pages; only three hold a project card.

Only Hone Career Skills and Discover Lore change, with the same numbers on all three of their pages. No other card's head moves by more than 0.2 px.
Nothing changes at 480 or 375 px, in screen or print. Widths are in px.

| Card | Width | Title width | Goal width | Head height |
|---|---|---|---|---|
| Hone | 1920 | 0 to 614 | 1254 to 640 | 550.5 to 138.6 |
| Hone | 1280 | 0 to 294 | 614 to 320 | 550.5 to 214.4 |
| Hone | 1220 | 0 to 264 | 554 to 290 | 550.5 to 214.4 |
| Hone | 820 | 0 to 314 | 654 to 340 | 550.5 to 189.1 |
| Hone | 700 | 0 to 254 | 534 to 280 | 550.5 to 214.4 |
| Hone | 600 | 0 to 213 | 452 to 239 | 550.5 to 264.9 |
| Hone | 500 | 0 to 163 | 352 to 189 | 550.5 to 358.7 |
| Hone | 481 | 0 to 153.5 | 333 to 179.5 | 550.5 to 358.7 |
| Hone | print 1280 | 0 to 544 | 1114 to 570 | 550.5 to 138.6 |
| Hone | print 794 | 0 to 301 | 628 to 327 | 550.5 to 214.4 |
| Hone | print 600 | 0 to 213 | 452 to 239 | 550.5 to 264.9 |
| Hone | print 481 | 0 to 153.5 | 333 to 179.5 | 550.5 to 358.7 |
| Discover Lore | 1280 | 213 to 294 | 401 to 320 | 121.5 to 113.3 |
| Discover Lore | 1220 | 153 to 264 | 401 to 290 | 139.5 to 113.3 |
| Discover Lore | 820 | 253 to 314 | 401 to 340 | 121.5 to 113.3 |
| Discover Lore | 700 | 133 to 254 | 401 to 280 | 168.9 to 121.5 |
| Discover Lore | 600 | 51 to 213 | 401 to 239 | 256.9 to 121.5 |
| Discover Lore | 500 | 0 to 163 | 352 to 189 | 433.1 to 156.6 |
| Discover Lore | 481 | 0 to 153.5 | 333 to 179.5 | 433.1 to 156.6 |
| Discover Lore | print 794 | 227 to 301 | 401 to 327 | 121.5 to 113.3 |
| Discover Lore | print 600 | 51 to 213 | 401 to 239 | 256.9 to 121.5 |
| Discover Lore | print 481 | 0 to 153.5 | 333 to 179.5 | 433.1 to 156.6 |

Discover Lore's title moves only where it was wrapped or squeezed, that is, where it needed more room than it had. It is unchanged at 1920 px and in print at 1280 px.

## Images

All dark, in this folder: `sc802-r2-hone-desktop-before.png`, `sc802-r2-hone-desktop-after.png`, `sc802-r2-hone-600-after.png`, `sc802-r2-discover-lore-600-after.png`. I looked at all four.
The round 1 Fishing images still hold: the survey shows no change to that card.

## Patches and checks

`sc802-v2.patch` holds both commits, SC-799 first. `sc802-workspace.patch` holds one.

- v2 on 86f1b88990: sc796-v2 then sc802-v2 apply with `git am`; the tree equals the branch's.
- v2 on b890d08a2a: sc345, sc346, sc782, sc791 (`git apply --index`, then commit), then sc796 and sc802 (`git am`), all apply.
- Workspace on c92cc433: sc796 then sc802 apply with `git am -3`; bullets read SC-314, SC-342, SC-792, SC-796, SC-802, SC-799.
- Workspace on the new origin/main 23ce40b1: the same two apply with `git am -3`, below SC-803's bullet.

## State left behind

W at c92cc433, v2 at 86f1b88990, steel-etl at 02fc1e6; superproject and all eight submodules clean. Servers stopped, scratch worktrees removed.
Site copies for the reviewer, in `/tmp/claude-1000/s/281410877227/scratchpad/sc802-r1-impl/`: `site-before-02fc1e6` and `site-after-02fc1e6`.
Logs and data there: `unit.log`, `titles-before.log`, `titles-after.log`, `chrome-before.log`, `chrome-after.log` (run 2), `r2-chrome-after-run1.log`, `survey.json`, `survey-changes.txt`.

## Drive-by fixes

None.

## Follow-ups

1. **Origin moved.** Workspace origin/main is 23ce40b1 and steel-etl is 7142049 (SC-803, a source table fix). v2 main is still b890d08a2a. Nothing was rebuilt or re-gated on them.
2. **"Discover" still breaks inside the word at 481 and 500 px** (and in print at 481). The title gets 153.5 to 163 px there. Before the fix it read one letter per line. I did not tune the split.
3. **Mid-word breaks reach more cards than your dropped item names.** The nine enhancement cards' titles also break at 500 px, and some at 481 px; Craft Teleportation Platform does at 500, 481 and 375 px. None of these is changed by this work.
4. **Intermittent gate:** `read-chapter keeps its own page-tier action strip` failed once in two runs on the same files.
