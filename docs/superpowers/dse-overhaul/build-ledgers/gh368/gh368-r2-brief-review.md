# gh368 r2 — independent adversarial review

Read `gh368-brief-common.md`, the ledger `gh368-decisions.md` (D1 to D10 are the spec) and `gh368-r1-implement.md`. You wrote none of this code. Review the branch head against `origin/develop`. Execute and probe in real Obsidian with real key input; do not only read. Fix nothing, commit nothing on the branch.

## Try to break it
1. **Two actions for one press.** Any surface, any timing: key repeat across the redraw, a control with its own keydown handler (stamina bar, montage cell, tracker name, recoveries pips, steppers), a checkbox or `summary` that toggles twice, Enter, Space right after a mouse press, a mouse press while Space is down.
2. **A click on the wrong thing.** Identical counters in one callout; rows reordered or removed during the press; two panes on one note; the other pane changing the tracker's selection mid-press (#342's HIGH-1); typed boxes reset by the redraw (#342's r5 finding, project roll form and party award); a control that means something else after the redraw (Pause / Resume, collapse / expand).
3. **A click where the browser sends none.** Tab away, Shift+Tab, focus moved by script, Escape, a window or menu opened mid-press, switching note or app with Space down, key up never seen and Space pressed later elsewhere.
4. **Focus.** After the click: where is it, is the ring there, does a second Space work at once? Does accepting focus on `body` ever act after the user has moved on? A focus restore that comes after the click and lands on the wrong control.
5. **Modifiers and layouts.** Shift+Space, IME composition, `key` " " versus `code` Space.
6. **The mouse path is unchanged.** Any test of #342 edited or weakened is a finding. Repeat the forced mouse redraw, at least 24 presses, and the stalled write case.
7. **Lifecycle.** Listeners after plugin off/on, popouts (keyup goes to the popout's window), presses never released: anything left alive?
8. **Tests.** Break the source at least 8 ways, one per rule, and say which test catches each. A check that stays green without the fix is a finding.

## Gates
Rebuild and compare the `main.js` / `styles.css` hashes with r1's. Run tsc, lint and jest yourself. Check r1's logs and exit codes for the rest; do not repeat the full lifecycle, e2e, shots or parity. Run single lifecycle scenarios as you need them.

## Report
`gh368-r2-review.md` in the ledger dir. Verdict LAND or FIX; findings by severity with file:line, failure scenario, prescribed fix, and whether develop behaves the same; gate numbers; what you did not verify.

## Aim at these in particular (owner's reading of the diff at `6d4d7263`; suspicions, not findings)
- `cancels` count only before the release. In the wait after it (up to 500 ms) the user can press Tab, another key, a second Space, or the mouse, while focus is on `body`. Can the late click then land after the user has moved on, or on top of the browser's own click for a second Space?
- `aim` accepts focus on `body`. In Live Preview a redraw by ANOTHER card, a sync or an outside edit does not carry focus: click delivered, and where is the focus afterwards compared with develop?
- `focused.every(... || !n.isConnected)`: a control that had the focus and has since been removed is forgiven. Can that hide a real move of the focus?
- The mouse path was refactored into `track` / `Gesture`. Compare it rule by rule with `29829577`.
- `later: true` puts the attempt in a task of its own. Does a steady stream of page changes push it back until the deadline?

## Head, checkout, extra questions
- Head `e7cba191` on develop `b16117e2`. r1's final battery is running in the worktree NOW: do not build, install, write or switch branches there. Make your own checkout: `git clone /home/scott/code/steelCompendium/worktrees/gh368/draw-steel-elements <your scratch folder>/dse`, then `git -C <that> checkout --detach e7cba191`, `npm ci` there. A second clone at `b16117e2` for the base. Never push, never re-point a remote.
- r1's final gate logs may not exist yet (`gh368-r1-implement.md`, "Gates", pending). Its logs under `gates2` are from the OLD base `fa4dc3e2`. Say what you could check; the owner checks the final ones.
- r1 did not measure in real Obsidian: checkbox, radio, `summary`, hover preview, popout window, a real switch of the window. Measure the checkbox, `summary`, hover preview and popout at least.
- r1's follow-ups, both older behaviour: (1) Live Preview, Enter on + while that card's save is in flight leaves focus on `body` (12/12), Space gets it back; (2) a neighbour's redraw drops the focus of the card next to it. Reproduce each once on the base and give exact steps a user would take. Do not fix them.
