# gh332 r6 — review fix M1, final battery, confirmation probe

Rules: `gh332-brief-common.md`. Context: the 2026-12-22 part of `gh332-decisions.md`; `gh332-r3-product-fix.md` for how the arms and gates were run.
Checkout `/home/scott/code/steelCompendium/worktrees/gh332-gs83/draw-steel-elements`, branch `gh332-gs83` @ `bdc714fe` (fetch; rebase if origin/develop moved past `16d204f3`, keeping the CHANGELOG bullet under a `## Unreleased` that sits above the newest version section). Scratch `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r6-impl/`. Never push `gh332-gs83`.

## 1. The finding, verbatim
> **M1 (medium, regression against the old product): the hold ends only on `mousemove`, `mouseleave` or 10 s.** Two counters in one note. Press + on the first, leave the mouse still, wait for the redraw, then scroll with the wheel by one card (82 px). The first card reads `hover:false hold:true opacity:1 pointer-events:auto` at every sample, up to about 6.5 s after the wheel. The second card is hovered and shows its own panel too. Wheel scrolling fires no `mousemove`.
> Fix: register the existing `onMove` for `mouseover` as well (capture, on `doc`), and remove it in `end`. Chromium sends `mouseover` when it re-hovers after the layout, so the hold ends as soon as `:hover` is back.
> Also needed: a jest test that a `mouseover` with the root connected ends the hold and one while detached does not. Update the comments, the CSS comment "until the pointer next moves", and the `.repo-docs/architecture.md` row if it says the same.

Implement that. In the comment, say in one sentence why `mouseover` (scrolling moves the card from under a still pointer and fires no mousemove; the browser's own re-hover after the redraw fires it). Check the CHANGELOG bullet stays true. One commit, `fix: ... (#332)`. Show the new test red without the listener. Reviewer's probe code for the wheel case: `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r4-review/probe`; re-run its wheel probe once on your build (first card's panel hidden after the wheel). Add no lifecycle scenario for it.

## 2. Confirmation probe on GitHub (start it as soon as 1 is committed and jest is green)
One branch `gh332-probe-confirm` = `gh332-gs83` + a probe commit built like `origin/gh332-probe-arms`'s (cherry-pick it and adapt), one push, one run, never re-run. Cells, 5 G-S83 iterations each: F1 (old harness + lever, new product) delay 100, 150, 200 x 2; U1 (old harness + lever, old product) delay 150 x 1; U2 (new harness, old product) x 1; F2 (new, new) x 6; part5 x 15. Known, decided, not to investigate: `openHost` "link to the previewed note is drawn" on a job's first Obsidian start (#331).

## 3. Full battery at the branch tip, as the dse-verify skill lists it (expected numbers from r3's and r4's reports)
tsc (incl. `e2e`), build, `--check-parts`, lint, lint:review (0 errors / 42 warnings), full jest, the full lifecycle run (64/64, 0 failed) and e2e (`0 failed`, `coverage: Y/Y pairs`) under `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock`, strict shots + freeze (320/320) + parity (private HOME with the 1.15.1 asar, see r3). A red in a scenario other than G-S83/87/91/112: re-run that scenario alone, report both lines.

Report `gh332-r6-fix.md` in the ledger dir (≤10-line summary; write progress as you go). Final text: raw facts, shas, gate lines, run id and per-arm tally, evidence paths, not verified.
