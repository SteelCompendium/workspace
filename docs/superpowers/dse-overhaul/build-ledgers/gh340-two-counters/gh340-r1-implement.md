# gh340 r1 implement report

**Executive summary**
1. DONE_WITH_CONCERNS. D1-D4 implemented; branch `gh340-two-counters`, head `4f78e6aa` (4 commits on `63ec9cfb`), not pushed.
2. Red on unfixed source: new jest file 25 red / 8 green of 33; G-S340 all 6 cells red (RV and LP), with the issue's own numbers.
3. Green: jest file 34/34, full jest 15805 passed / 2 skipped, G-S340 3/3, G-S115 1/1, tsc/lint/lint:review at base counts, 65 scenarios in 7 parts.
4. Mutations caught: D2 guard given part of now = 1 red; D3 = 2 red; D4 fallback removed = 1 red.
5. Concern A: an LF note converted to CRLF while hovered (1.15.1 part shape) refused on base, now saves. Follows from D1.
6. Concern B: two shapes the text cannot settle are written (see Concerns); base writes both when no sibling has saved.
7. Not run: e2e, shots, freeze, full lifecycle, lifecycle part 7 as a part, Obsidian 1.16.x.

## Commits
- `ac971e9a` test: red jest file, G-S340, part 7
- `598a0794` fix: `ReadingModeBlockHost.ts` (+ D3 test change)
- `5a83bfb8` test: D4 fallback
- `4f78e6aa` docs: CHANGELOG, 65 scenarios, G-S340 header paragraph

## The fix
- `drawn` holds `part: { text, line } | null`, read from the same `getSectionInfo` call at mount / re-bind; line from `findOwnFence`.
- `rebaseCardPin`: `mounted = drawn?.part ?? { sectionText, pin.lineStart }`, used by `drawnFrom` (both branches) and the hover-popover guard.
- Comments updated: `drawn` doc, hover guard, SC-619 CRLF/LF conversion paragraph.

## Red before (unfixed product file)
Jest, 33 cases at that time, 25 red (`gh340r1-jest-red-final.log`):
- heading link, `^id` callout link, heading with callout: Alpha-first and Beta-first, embed and hover (12)
- own write then sibling then own; line added above; sibling counter edited outside; prose edited outside; block form pin: embed and hover (10)
- D3 twins, upper and lower (2)
- CRLF hover (1)
Green on unfixed (controls): section deleted while an identical one takes its name (2), twins beside Alpha (4), D3 saved (1), D2 (1).

G-S340 (`gh340r1-lc-red2.log`): (a)-(d) note `[2,1]` shown `[2,3]`; (e) `[1,2]` shown `[3,2]`; (f) `[7,1]` shown `[7,2]`; one Notice each; card element kept in all six, Live Preview included. So every cell asserts identity. No cell is a control.
The first red run (`gh340r1-lc-red.log`) printed `null` in note values (my reader assumed a key order); fixed in the harness before `ac971e9a`.

## Green after
| Gate | Result |
|---|---|
| tsc | exit 0 |
| lint | 0 errors / 1 warning |
| lint:review | 0 errors / 42 warnings |
| jest full | 15805 passed / 2 skipped; 345 suites passed, 1 skipped |
| `reading-mode-host*` (14 suites) | 4554/4554 (before the D4 test was added) |
| `--check-parts` | ok, 7 parts, 65 scenarios |
| G-S340 | ok, ok, ok |
| G-S115 | ok (1 run) |

## Mutations (`gh340r1-mut-{d2,d3,d4}.log`)
- d2, `part = sectionText.trim()`: the popover-drawn-from-another-note test goes red (1).
- d3, `drawn.text === null` returns part of now: both D3 twin tests go red (2).
- d4, `mounted = drawn?.part!`: the no-section-at-mount test goes red (1).

## Deviation from the brief's test list
My first D3 safety case (section renamed, identical copy added under its name) was a wrong expectation: the resulting note equals "a copy pasted above, named Old", so the fix writes it. Replaced with: whole-note part, Alpha saved, one twin deleted and a section added ABOVE (both histories cost the same, so refused). Red on base, green on fix.

## Concerns
- **A. LF to CRLF while hovered.** Probe (`gh340r1-crlf-{fixed,base}.log`): base refused with 1 Notice with and without a sibling save; fix writes, 0 Notices. The old comment documented the refusal on 1.15 as expected. 1.16 already saved it. No committed test for it; jsdom model only, not measured in Obsidian.
- **B1. Section renamed + identical copy under its name.** After a sibling save, base refused (it refused everything); fix writes into the section the link now names. Without a sibling save base writes it too (probe `gh340r1-jest-host2.log` / `gh340r1-jest-host-base.log`, lines `PROBE`). Embed and hover.
- **B2. Whole-note part, twins, upper twin deleted + section appended BELOW.** Upper twin's card: fix writes the surviving twin (`placedUniquely` prices the upper reading cheaper). The text is the same whichever twin was deleted. Base writes it too (its D3 branch accepted anything). The lower twin's card was refused.
- The two "section deleted, `## Other` takes its name" shapes (other section above or below) stay refused, embed and hover.

## Drive-by fixes:
None. (`AGENTS.md` scenario count 64 -> 65 was not on the brief's list; same kind of total as the listed files.)

## Follow-ups:
- B1 and B2 above are limits of the SC-607 / SC-612 rules, if the owner wants them recorded (the dse-verify skill lists SC-607 residuals).
- The issue says Live Preview was not measured: it had the bug (cells c, d) and is fixed.
- The dse-verify skill's baselines (64 scenarios, 15771 jest) will need the new numbers at landing.

## Not verified
e2e, shots, freeze, full lifecycle, part 7 as a part, Obsidian 1.16.x, mobile, a hover of a `^id` link or a callout in real Obsidian (jsdom only), popout windows.

## Artifacts
Logs, all in `/tmp/claude-1000/s/064837149387/scratchpad/gh340-r1-impl-k7q2/` (`.log` + `.exit`): `gh340r1-jest-red-final`, `-jest-green`, `-jestfull`, `-jest-host3`, `-tsc`, `-lint`, `-lintreview`, `-checkparts`, `-lc-red`, `-lc-red2`, `-lc-green1`, `-lc-green2`, `-lc-green3`, `-lc-s115`, `-mut-d2`, `-mut-d3`, `-mut-d4`, `-crlf-fixed`, `-crlf-base`.
Red screenshots: `/tmp/dse-obsidian-lifecycle-R7Wl16/shots/G-S340-FAIL.png` (and `/tmp/dse-obsidian-lifecycle-47Uulv/shots/G-S340-FAIL.png` from the first red run).
Build output `main.js` / `styles.css` (ignored by git) is left in the plugin dir; remove before jest.
