# gh353 r3 — review fixes (if any), then the final gates

Common rules: `gh353-brief-common.md`. Ledger: `gh353-decisions.md`.

1. Apply the fixes the ticket-owner lists in the dispatch message (none if it lists none). Nothing else.
2. `git -C <plugin dir> fetch origin`, rebase onto `origin/develop`. Report the base sha.
3. Fold the test-fake commit and any source/test split so EVERY commit passes tsc: two commits, (a) fix + unit/dom tests + e2e, (b) docs + CHANGELOG. No attribution trailers. Verify the tree is unchanged by the re-ordering (`git diff <old head> <new head>` empty, apart from the rebase).
4. On that final head, in this order, each red reported with its lines, no rerun until green:
   - tsc, `npx tsc -p e2e`, lint, lint:review, jest (15966 passed / 2 skipped at `ca1fc7f0`), build with sha256 of `main.js` and `styles.css`.
   - full e2e under the lock: expected `1038/1045 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`.
   - lifecycle, all seven parts, one lock per part: 21, 16, 9, 4, 7, 4, 4. Only the known `G-S61` lines (#365) may be rerun, once, and both runs reported.
   - Record `uptime` before each.
5. Report `gh353-r3-final-gates.md` in the ledger dir, logs copied there with the prefix `gh353-r3-`. At most 10 lines of summary first.
