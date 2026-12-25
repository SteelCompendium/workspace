# gh356 round 4: scoped re-review and final battery

Read `gh356-brief-common.md`, `gh356-decisions.md`, `gh356-r2-review.md` "Findings", then `gh356-r3-fix.md`. You wrote none of this. Review the DELTA from `f06726ab` to the branch head, not the whole change again. Do not edit the branch.

## Probe (your own scripts)
1. F1: card widths 200 to 700 in 1 px steps; default, companion ("= yours", "1 + M") and longest values; all `sbCharLine` x `sbCharBox` pairs; fonts 12, 15, 16, 24 px; Text size 80% and 120%. No row may leave one cell alone under a fuller line, except the leftovers accepted in the ledger. No cell or text outside its row.
2. The new custom property, if any: nothing leaks to `ds-char`, the hero sheet, print, or nested elements; the `flex` rule is valid in Legacy and in every place the property or `--dse-fs-small-scale` could be undefined.
3. Above the fold widths: pixel-identical to `origin/develop` at 500, 700, 900 px (one line with "Letter and word": 700, 900). Print identical.
4. F2: ledger at a 24 px note font, 200 to 500 px: nothing cut off; at 16 px no word newly broken.
5. F3: the e2e checks are red on the old stylesheets for the right reason and green on the branch.
6. F4: every CHANGELOG sentence is true.
7. Real Obsidian: hover preview of a companion at default settings, and the sidebar at 300 px.

Out of scope: #375.

## Final battery, all on the final head, rebased on current `origin/develop`
tsc, lint, lint:review, jest, full strict shots (private HOME, dse-verify :349-368), freeze, parity, full e2e and lifecycle parts 1 to 7 (both under the lock; 66/66; a G-S61 red is a real finding). Do not run your own probes while the full e2e runs, and start it below load 15. Report the head sha, the develop sha, exact summary lines, and sha256 of `main.js` and `styles.css`.

Verdict APPROVE or CHANGES REQUESTED, findings with file:line and prescribed fix. Report: `gh356-r4-review.md`, executive summary of at most 10 lines first.

## Head to review
`55718df9` on `origin/develop` `5c15674e` (the pre-rebase reviewed head was `f06726ab`; the round 1 pair is now `f1539df8`, `1ecb3f74`, the delta is `9ba7e552`, `22d9e32c`, `55718df9`: diff `1ecb3f74..55718df9`). Confirm by `git range-diff` or a stylesheet diff that the rebase changed nothing in the round 1 pair beyond context.
- Accepted leftovers are in the ledger (r2 rulings and D7); do not re-raise them, but correct any number that is wrong.
- Run one Chromium 106 check of the new rules (custom property inside `clamp()`, nested `max()`); round 2 describes how in its report, probe 6.
- If develop moves during your run, finish on `55718df9` and report it; do not rebase.
