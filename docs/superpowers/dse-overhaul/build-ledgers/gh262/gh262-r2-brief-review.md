# gh262 r2 — independent adversarial review

Read `gh262-brief-common.md`, `gh262-decisions.md` and `gh262-r1-report.md` (same dir). You wrote none of this. Review the branch head against `origin/develop`. Execute and probe in real Obsidian; do not only read. Fix nothing; commit nothing on the branch.

## Aim at these first
r1 did NOT drive: popout window, sidebar card, hover preview, print preview on, Live Preview, Canvas. Drive a real wheel on a focused box in each that can hold a live number box, with the page unable to scroll that way (r1 found the box only steps then, on Chromium 150). First show the step on the base stylesheet in the same place, or the check proves nothing.
r1 says a scrollable note scrolled without stepping before the fix. Confirm, because the CHANGELOG bullet rests on it ("for example, when the note could not scroll any further"). Look also at the notch that starts scrollable and reaches the end, and at Live Preview.

## Try to break it
1. **Any number box the rule misses.** Enumerate them in the RUNNING plugin, not by grep alone: every card, window, form editor, popout, sidebar, hover preview, Canvas, embed, Live Preview, print preview on, and a card with a theme other than steel. For each, computed `display` of `::-webkit-inner-spin-button`, and a real wheel on the focused box for at least one per group.
2. **Anything outside the plugin that the rule touches** (Obsidian's settings, a properties number field, another plugin's input in the same note).
3. **The wheel really scrolls** with the pointer on the focused box: note, Live Preview, a scrolling window. Focus kept, typed draft kept, nothing written.
4. **What must not change:** ArrowUp / ArrowDown, typed values, min / max / step, focus ring, box width and text position (to the pixel, dark and light, narrow pane), and print bytes.
5. **Community themes:** a snippet that shows the spinner again (`display: block` or `appearance: auto` on it) — what happens, and is it worth handling?
6. **Chromium versions:** does the behaviour hold on every Obsidian/Electron in the local cache, down to `minAppVersion` 1.13.0 if available?
7. **Tests:** break the CSS (delete the rule; restrict it to the counter; drop one input class; drop the print or modal arm) and say which tests catch each. A test that stays green without the fix is a finding. The converted `CTR-N01` must be as strict as the marker was. Existing wheel tests CTR-F02 and STAM-SF03 must not have become vacuous.
8. **CHANGELOG bullet** true for the shipped set, and comments true.

Gates: rebuild and compare the `main.js` / `styles.css` hashes with r1's; run tsc, lint, `lint:review` and jest yourself; check r1's logs and exit codes for lifecycle, e2e, shots, freeze and parity against its claims. Do not repeat those full runs.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh262/gh262-r2-review.md`. Verdict LAND or FIX; findings by severity with file:line, failure scenario, prescribed fix; gate numbers; what you did not verify.
