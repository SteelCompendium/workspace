# gh356 round 2: independent review

Read `gh356-brief-common.md` first, then `gh356-decisions.md`, then the executive summary of `gh356-r1-implement.md`. You did not write this code. Execute and probe; do not only read. Do not edit the branch: prescribe fixes.

Diff: `git -C <plugin dir> diff origin/develop...gh356`.

## Probe
1. Measure for yourself, with your own script, in the browser harness: every stat and characteristic cell and its TEXT inside the card at widths 200 to 480 (step 10), all `sbCharLine` x `sbCharBox` x `sbStats` x `sbDensity` values, dark and light. Any clipping, overlap, mid-word break or 4 + 1 row is a finding.
2. Threshold: one px either side of it, and whether it follows a larger note font and interface font. Repeat probe 1 at 300 px with the note font at 24 px.
3. Unchanged above the threshold: compare computed rects (or PNG bytes) of the statblock at 500, 700 and 900 px, base against branch.
4. Scope: `ds-char` and `ds-hero` at 300, 660 and 900 px are identical to base. Statblocks embedded in other elements, if any, still read well.
5. Shrink-to-fit parents (`width: fit-content`, a flex item, a hover preview, a canvas node): the card must not collapse, and no layout may oscillate while the pane is dragged.
6. Chromium 106 floor: every construct used is supported there. Print bytes: no existing freeze line changed; only additions.
7. Real Obsidian: run the new e2e test on the branch (green), and with the `styles-source.css` change reverted in a scratch clone (must be red for the right reason). Look at the real sidebar screenshot.
8. The sticky mini-header at sidebar width still works.

## Gates to re-run
tsc, lint, lint:review, jest, full shots, freeze, parity, one full e2e and lifecycle parts 1 to 7 (both under the lock). Lifecycle must be 66/66; a G-S61 red is a real finding.

Findings by severity (HIGH / MEDIUM / LOW / INFO) with file:line, failure scenario and prescribed fix. Verdict: APPROVE or CHANGES REQUESTED.
Report: `gh356-r2-review.md` in this directory, executive summary of at most 10 lines first.

## Added 2026-12-25
Your gate run is the FINAL battery for landing: the implementer did not run the full e2e or lifecycle on the final commit. All of it must run on `gh356` rebased onto `origin/develop` (`b16117e2` or later); check with `git -C <plugin dir> merge-base --is-ancestor origin/develop gh356` before starting and again at the end. Lifecycle all seven parts, no skips. Report the final sha and the sha256 of the built `main.js` and `styles.css`.

## Added after round 1 (branch head `f06726ab` on `b16117e2`)
- Out of scope, do not ask for a fix, but CONFIRM or correct the numbers (they become one GitHub issue): at 200 px the feature Target cell 30.8 px past the card, its value 14.8 px, the header's right chip 8.75 px; at 240 px the villain band's 30 px hidden scroll; plain Grid secondary words broken mid-word at 200-240 px. Say whether they exist on the base too. Also: does `.dse-feature__meta-key`'s 109 px hidden scroll hide anything a reader should see?
- Accepted, not findings: both rows share one fold point (V1), narrow print unchanged (V2), one-column ledger/centred stats when two do not fit (V3).
- Check the two `repeat(auto-fill, ...)` rules hard: at every width from 200 to 1200 px, with `sbColumns: wide`, With Captain or Skills present, and a 24 px note font, they must give exactly 2 columns or 1, never 3, and be identical to base where base was not cut off.
- Check `flex-wrap` in Legacy/other themes and on read-only (hover preview) cards.
- NOT verified by round 1, so yours: sticky mini-header scrolled at narrow width, a popout window, the Chromium 106 question.
- Strict shots: the installed Obsidian updated itself to 1.16.2, so the run needs the private HOME with the 1.15.1 asar (dse-verify :349-368; `HOST COPY DRIFTED` otherwise). Round 1's scratch `/tmp/claude-1000/s/281410877227/scratchpad/gh356-r1-impl-a7/` shows how (read only).
- Look at the CHANGELOG bullet: is every sentence true?
