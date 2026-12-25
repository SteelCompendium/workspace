# gh356 round 3: fix round

Read `gh356-brief-common.md`, the end of `gh356-decisions.md` (rulings on r2 findings), and `gh356-r2-review.md` "Findings" (:13-:67). Fix F1 to F4 on branch `gh356`. Nothing else.

## F1: no 4 + 1 rows
Use the fold widths the reviewer tested, in `evidence/gh356-r2-proposed-fix.css` (stats: `15.5em + 6rem`). Write them once each, not as six copies of the `clamp()`: a private custom property for the fold width set per row / preference pair, and ONE `flex` rule that uses it. If a test forbids a new custom property name, keep separate rules and say so.
- `var(--dse-fs-small-scale)` needs a fallback, `var(--dse-fs-small-scale, 1)`: where it is undefined the whole `flex` declaration would be invalid. Check the Legacy theme.
- Update the comment block: why `em` plus `rem`, why a width per preference pair, which bands are knowingly left (Large text 120%, Stamina "SPECIAL"). Keep it short.
- Measure again yourself, in 1 px steps from 200 to 700 px: default, companion and longest values; all `sbCharLine` x `sbCharBox` pairs; fonts 12, 15, 16, 20, 24 px; Text size 80% and 120%. Report every state that still shows 4 + 1 (or any row with one cell alone on the last line, unless every line has one cell) and every cut-off.
- Above the new fold widths the card must be pixel-identical to base (500, 700, 900 px; for one line with "Letter and word", 700 and 900).

## F2: ledger value with a large note font
`min-width: 0; overflow-wrap: anywhere` on the ledger's `.dse-sb__kv-v`, inside the same screen-only block.

## F3: the e2e test
Compare each cell and its text with its ROW's rectangle (`.dse-sb__items`, `.dse-sb__chars`, `.dse-sb__grid`), not the card edge. Also assert the shape: no line with a single cell under a fuller line. Add one companion ("= yours", "1 + M") at a card of about 374 px, the default hover-preview size. Prove the companion check is red at `f06726ab`'s stylesheet and green now, and that N01 and N03 are still red on the base stylesheet.

## F4: CHANGELOG
Every sentence must be true after the fix. Keep the entry short, in its neighbours' style.

## Gates
tsc, lint, lint:review, jest, full strict shots (private HOME as in your round 1), freeze, parity, your own e2e tests by id. NOT the full e2e and NOT lifecycle: the next reviewer runs those on your final commit. First fetch and rebase if `origin/develop` moved past `b16117e2`.

## Evidence
`evidence/gh356-r3-*.png`: companion and default statblock at 374 and 300 px, dark and light; the hover preview in real Obsidian with the companion.
Report: `gh356-r3-fix.md`, executive summary of at most 10 lines first.

Out of scope: #375 (ability Target cell, header chip, villain band and plain Grid words at 200-260 px). Do not touch.
