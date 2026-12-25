# gh334 r3 — fix round on r2's findings, rebase, short gates

Read `gh334-brief-common.md` and `gh334-decisions.md` again first (rulings on r2's findings are there). Out of scope by ruling: I1, I2, I3, I4.

## Part A: fixes
1. (ruling on your own follow-up) `isUnderPointer` in `adoptView.ts`: `[data-dse-element]:hover` becomes the only selector; drop the optional parameter and `CARD_HOVER`; one line of comment on why (a popout's document is in quirks mode). The stub at `view-adoption.test.ts:564` must answer the qualified selector; add one jest case. Show in real Obsidian, before and after: Reading view in a popout, and a hover preview in a popout.
2. r2's findings, verbatim:

> **M1. A pointer moving on the pencil loses the panel**
> Where: `src/framework/host/livePreviewChromeHold.ts:62-63`; the hold itself has the same gap at `adoptView.ts:136`, before the panel exists.
> Scenario: press `+` on an initiative tracker's Malice and move up onto the pencil. A `mousemove` lands between capture and claim, so the carry is dropped. Every later movement on the pencil hits the editor line, so the panel never comes back.
> Reproduced: pointer on the pencil, moving 1 px every 8 ms. Initiative with 4 `statblock:` references: 4/12 lost at 1x, 8/8 at 4x slower CPU (gap 33-60 ms). Plain counter 0/24 and 0/10. Counter in a Reading pane 0/12.
> Fix: while there is no panel, do not drop on `mousemove`; record the last pointer position from `mousemove` and `mouseover`. Right after `mountPipelineChrome(model)` (`pipeline.ts:894`), end the hold unless `elementFromPoint(last)` is inside the root. Keep dropping on wheel and on leaving the window. Once the panel exists, end on the first mouse event as now.
>
> **M2. The hold can reveal the wrong panel (violates D4)**
> Where: `livePreviewChromeHold.ts:97` and `adoptView.ts:139-141`.
> Scenario: the browser's one `mouseover` arrives before the panel and is ignored. The card then mounts shorter and the pointer is no longer on it. No further event comes, so the hold stays.
> Reproduced: `ds-project` going from 6 rolls to 1, with the goal lookup delayed 30, 60 or 100 ms. Panel still shown at 5 s with the pointer on blank editor; gone at 10.7 s. With a montage directly below: 2 panels shown at once, in 2 of 5 pointer positions.
> Fix: the same hit test as M1.
>
> **L1.** `test/dom/framework/livePreviewChromeHold.test.ts:246` (U01, "this editor only") still passes with the `u.view.dom.contains` filter removed, because the scope check hides it. Fix: also assert `claim(other.content) === false` after that update.
>
> **L2. An unclaimed carry has no timer.** Three document listeners and a reference to the pane stay until the next mouse move, the next capture or a plugin unload. Seen after a pane was closed in the window and after a redraw that ended in an error card. Fix: a `setTimeout(drop, CARRY_TTL_MS)` cleared in `stop`.
>
> **L3. Disabling the plugin during a running hold leaves its listeners and timer** for up to 10 s, because `registerFrameworkElements.ts:125` clears carries but not holds. Movement does not end it when the root is detached. #332 has the same gap. Fix: track running holds in a Set and end them on unload.
>
> **L4. Untrue or stale text.** `livePreviewChromeHold.ts:13-14` says Chromium's `mouseover` comes after the new panel is in the page. I measured it before the panel (project), and before the claim (initiative with references). `styles-source.css:17218` still describes only a moved card. `CHANGELOG.md:7`, "stays until you move the pointer off it", is false until M1 is fixed.

   r2's prototype of the M1/M2 fix is `gh334-r2-prototype-fix.diff` (marked not production-ready): use it as a pointer, write your own. Its probes are in `/tmp/claude-1000/s/281410877227/scratchpad/gh334-r2-opusrev/` (`probe1.mjs` to `probe10.mjs`); copy what you reuse into your own scratch folder. Think through: no pointer position recorded at all; a mount that ends in an error card; a card with no panel; the hold must not outlive the mount in either; behaviour of moved cards (#332) stays the same.
   Prove in real Obsidian: M1 initiative with 4 references, 12 trials at 1x and 8 at 4x slowdown, before and after; M2 project with the delayed lookup, before and after. jest cases for each fix, red without it.

## Part B: rebase and short gates
`git fetch`, rebase onto `origin/develop` (`e612bbf1` or later; keep every bullet in `CHANGELOG.md`; give the sha), squash to two commits (product + jest + changelog; harness + docs). On that head: tsc, lint, lint:review, full jest (15971 passed / 2 skipped plus this branch's tests), G-S83 x5, lifecycle part 5 (locked). NOT the full lifecycle, e2e, shots, freeze or parity yet: they follow the re-review and you will be resumed for them.

Keep the old tip as local branch `gh334-r1-tip` so the reviewer can compare. Report `gh334-r3-fix.md`, 10-line summary first, with base and head sha. If your harness forbids the file, return it inline.
