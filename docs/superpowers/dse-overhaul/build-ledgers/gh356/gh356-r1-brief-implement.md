# gh356 round 1: implement

Read `gh356-brief-common.md` in this directory first, then `gh356-decisions.md`.

## Task
At sidebar width (card about 200 to 340 px) every stat (Size, Speed, Stamina, Stability, Free Strike) and every characteristic (Might, Agility, Reason, Intuition, Presence) of a `ds-statblock` must be fully inside the card and readable. Do it by wrapping both rows into 3 + 2.

Relevant code (at `29829577`): `styles-source.css` :3170 `.dse-sb__items` / :3186 `.dse-sb__item`, :3223 `.dse-sb__chars` / :3231 `.dse-sb__char`, the characteristics pref arms :3418-3530, Steel dressing :10931-10960 and :11063-11112, the `.dse-sb` containment warning :8050-8075, `src/elements/statblock/view.ts`, `src/framework/kit/CharacteristicsGrid.ts`. The site's version: `v2/docs/stylesheets/steel-statblock.css` :632, :663.

### Step 1: reproduce and measure on the unchanged base
In the browser harness (`?element=statblock&width=<n>`; see `visual-harness/README.md`), script a measurement, not only a picture. For widths 200, 240, 276, 300, 340, 400, 480, 900 and for the preference values `sbCharLine` one/two x `sbCharBox` off/on/onword, `sbStats` grid/gridc/ledger, `sbDensity` comfortable/compact, dark and light: record every cell's rect and text against the card's content box, plus `scrollWidth - clientWidth` of the card and of any descendant that overflows. Use the default fixture and the longest realistic values you can find (a 3-digit Stamina, a size such as `1M`, long immunity/weakness lists, With Captain). Find the width at which each row stops fitting.

### Step 2: fix
Suggested mechanism (use it unless measurement shows a problem, and say so if it does): no containment at all. `flex-wrap: wrap` on the two rows, and on the cells a basis that is 0 above a threshold T and about 30% below it, e.g. `flex: 1 1 clamp(0px, (T - 100%) * 999, 30%)`. Above T the used layout is exactly today's; below T it is 3 + 2; and because lines still break on min-content, a large note font or a long value wraps further instead of overflowing. Choose one T for both rows, in a font-relative unit if the rows' own width scales with the font, just above the widest width where the five cells of the DEFAULT preferences stop fitting. Check the row gap (vertical too) reads well in both rows.
- Constraints: Chromium 106 floor (`cssSupportFloor.test.ts`); tokens only, no new color literals; `.dse-sb` never gets `container-type`; `ds-char` and the hero sheet, which share `.dse-sb__chars`/`.dse-sb__char`, must render exactly as before (D3), so scope to the statblock element; the look above T is unchanged; frozen print bytes unchanged (D5).
- If step 1 shows OTHER parts of the statblock card overflowing at these widths (the Immunity/Weakness/Movement/With Captain cells in any `sbStats` mode, feature rows, the sticky mini-header): fix the stat cells of the secondary grid if they are cut off (the issue says ledger is affected too), and report anything beyond that as a follow-up with the numbers.

### Step 3: tests
- A new narrow harness shot `statblock-narrow` (NARROW_SHOTS in `visual-harness/entry.ts`, width 300), with its freeze additions per "Freeze semantics" (widening) in dse-verify. If any test pins the shot count or the freeze line count, update it.
- One automated layout check that FAILS on the base and passes now: every stat and characteristic cell, and its text, lies inside the card at sidebar width. A real-Obsidian e2e test in `e2e/specs/sidebar/` (a statblock pinned to the sidebar, sidebar at about 275 to 300 px; follow `e2e/README.md` and neighbouring specs for ids and coverage manifest) is the preferred home, since that is the reported case. Prove red on base, green with the fix.
- A jest check only if it tests something real (e.g. the scope: no ds-char / hero selector is affected); do not grep CSS for its own sake.

### Step 4: docs
`draw-steel-elements/CHANGELOG.md`: a user-facing bullet in the unreleased section, matching the neighbours' style, with (#356). Any repo doc that states the shot count, freeze count or e2e id list and is enforced or maintained per change. Not the workspace `dse-verify` skill (I handle that): list the new numbers in your report.

### Step 5: gates, in this order
tsc, `tsc -p e2e` (part of `npm run tsc`, check), lint, lint:review, jest, full `npm run shots`, `npm run freeze`, parity, full e2e (lock), lifecycle `--part=1/7` to `--part=7/7` (lock, one call each). Report exact summary lines and exit codes, and the sha256 of `main.js` and `styles.css` built at your final commit.

### Evidence
Before and after PNGs at 276 or 300 px, dark and light, default preferences, plus an after contact sheet of the other preference values, plus one real-Obsidian sidebar screenshot after the fix, into `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/evidence/` with `gh356-` prefixed names. Look at them yourself first.

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/gh356-r1-implement.md`. Include the measured table (width x preference -> overflow in px, before and after), the T you chose and why.
