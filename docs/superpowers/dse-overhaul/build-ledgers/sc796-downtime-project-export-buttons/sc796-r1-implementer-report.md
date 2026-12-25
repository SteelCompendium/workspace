# SC-796 round 1: implementer report

**Summary**
- DONE_WITH_CONCERNS. `.pj` is the sixth card family; all 16 project pages have one plate (permalink, pin, MD, PNG).
- Unit 121/121. `chrome-panel.e2e.cjs` 394 PASS, 0 FAIL (new tests on the base build: 309 PASS, 19 FAIL).
- Patches saved and apply-checked (v2 on 86f1b88990 and b890d08a2a, workspace on 8dea3488); all trees clean, on their bases.
- Owner check 1: `sc-export.js` had to change. Every family's PNG was cropped at the foot, and the one-line fix is global.
- Owner check 2: at rest the card is not byte-identical: at most 6/255 (dark), 2/255 (light), from relaxing the clip.
- Follow-up worth a ticket: Hone Career Skills' card title renders one letter per line at 1280 px (same on base).

## Commits (saved as patches; branches reset to base)

- v2 `8faa1369be2b137961430790eecd147530270e55` -> `sc796-v2.patch` (11 files, +140 -25)
- workspace `8238df37a0555fe3ca0d342d37bb1b040f03a51d` -> `sc796-workspace.patch` (CHANGELOG, DESIGN.md)

No co-author or AI attribution lines. No steel-etl change.

## What changed beyond the brief's list

1. **PNG crop (`sc-export.js`, `style: { margin: "0" }`).** The export clone kept the card's margin, so the image had a blank strip on top and lost the same height at the foot. The base fails the new edge check on statblock, ability, featureblock, trait and the three retainer minion pages, so this predates the ticket. It is global; narrowing it to `.pj` would leave the others cropped. The CHANGELOG bullet says so.
2. **Scrollbar in PNGs (`steel-export.css`).** The fishing export showed a vertical scrollbar beside its second table (`.table-scroll-wrapper`, added by `ability-cards.js`). Its overflow is now visible while shooting. A montage of the 8 table pages shows none. No permanent test: it depends on which fonts the image falls back to.
3. **Card CSS needs two child rules, not only `overflow: visible`.**
   - Head: `clip-path`, not `border-radius`. `border-radius` changed about 51,000 pixels (max 3) by re-dithering the gradient; `clip-path` changed 41.
   - Prose: `overflow-x: clip`. Without it, Material's full-bleed table wrapper paints 1 px past the card on phones.

## Gates

| Gate | Base build with the new tests | Fixed |
|---|---|---|
| `node --test tests/*.test.js` | 120/121 (new `cardKind` test fails) | 121/121 |
| `chrome-panel.e2e.cjs` | 309 PASS, 19 FAIL (12 project: no plate; 7 PNG edge) | 394 PASS, 0 FAIL |
| `node --check` (4 scripts, 2 test files) | n/a | all exit 0 |

Build at steel-etl 58a0654: `go build`, `gen --all`, `site`, `mkdocs build` all exit 0.

New e2e pages are Fishing (one card, with tables) and Imbue Treasure. New per-page assertions: one plate on the page, no page strip, plate not clipped (hit test), PNG edges, no table past the card on phones.

## Browser evidence (Brave; final run 137 PASS, 1 FAIL, the FAIL is a flake)

- 16/16: one plate on the main card holding permalink, pin, MD, PNG; no strip; other `.pj` still clip.
- Console: 0 errors apart from licensed-font 404s (not in the repo; 12 or 16 per page, same count on base).
- MD 16/16: clipboard equals the stored copy with links absolutized independently. 670 links, 94 unique, 0 broken (none carries an anchor).
- Permalink 16/16: equals `<meta name="scc-permalink">`, and the `/scc/` path serves 200 locally.
- The 6 other pages holding project cards (5 rule pages, the Read chapter): no plate, all clipped.
- No main card paints past its frame at 320, 375, 768 or 1280 px.
- PNG: Imbue Treasure 1496x1788, Fishing 1496x5164, Craft Treasure 1496x420, whole card, no buttons. A PNG click logs 2 console errors (html-to-image cannot read the Google Fonts stylesheet), the same on a base ability page.
- Pins: a pin made on the base build (page strip) shows pressed on the plate; `/pins/` shows the right names.
- Instant navigation: 4 project-to-project moves in the same document, one plate each, 0 errors. The build was served at `https://steelcompendium.io/v2/` by request interception, because localhost does full page loads.
- Plate and text (1280 px): H1 bottom 280.6, rule bottom 287.6, plate top 288.0. At 375 px: 177.9, 184.9, 188.4. Nothing is covered.

### At rest, before and after

| Comparison | Differing pixels | Max channel difference |
|---|---|---|
| 16 main cards, dark, 1280 | 509 to 1320 | 6 |
| 16 main cards, light, 1280 | 473 to 536 | 2 |
| Fishing, Build or Repair Road, Craft Treasure at 375 and 320 | 491 to 572 | 3 |
| Imbue enhancement card #1 | 0 | 0 |
| Print (2 pages, 2 schemes) | 0 | 0 |

- Cause: the card no longer clips. Putting the old clip back on the fixed build gives 0 differing pixels (2 pages, 3 loads each). The pixels are corner anti-aliasing and, on some pages, gradient dithering in the crest.
- Phones: the card sits 9.5 px lower, by design (room for the always-visible plate). The narrow rows compare the card with its old margin restored and the plate hidden.
- The one FAIL was dark enhancement card #1 (1,575,512 pixels). Base against base gives the same difference in 2 of 4 loads; base against fix was 0 in 8 of 8.

## Artifacts

In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc796-downtime-project-export-buttons/`:
`sc796-v2.patch`, `sc796-workspace.patch`, `sc796-r1-png-imbue-treasure.png`, `sc796-r1-png-fishing.png`, `sc796-r1-png-craft-treasure.png`, `sc796-r1-hover-dark.png`, `sc796-r1-hover-light.png`, `sc796-r1-mobile.png`, this report.

For the reviewer, in `/tmp/claude-1000/s/281410877227/scratchpad/sc796-r1-impl/`: `site-fix/` (fixed build), `site-base/` (base build), `evidence.cjs` with `pwlib.cjs` (expects base on port 8796, fix on 8797; its fixed-build path is `W/v2/site`, which still holds the fixed build), `logs/`.

## Drive-by fixes

- `scc-card-copy.js` header said card pages hide their H1; project pages do not.
- `steel-copylink.css` listed three of the families; it now points at `FAMILIES`.
- The `sc-chrome.js` and `steel-chrome.css` rollout notes said two edits; `cardKind` is a third.

(The two PNG fixes above are not comment-level drive-bys; they are listed under "beyond the brief's list".)

## Follow-ups

1. **Hone Career Skills head is unreadable** at 1280 px: the long goal text takes the right column, the title box is 0 px wide and wraps per letter. Same on base; its PNG shows it too.
2. `v2/docs/javascripts/scc-card-copy-core.test.js` is a stale second copy: not run by the gate, and published with the site. Left unchanged (it never matched the `tests/` copy for kit or trait).
3. R2: the name stands twice (H1 and card title); see the hover screenshots.
4. Seen in print emulation only, same on base: a dark-scheme print of a project page shows very pale body text.
