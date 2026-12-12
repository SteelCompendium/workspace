# SC-11 r2 — CHANGELOG finalize report

## Executive summary
- STATUS: DONE. Rebased onto origin/develop `3a6b97e5` (confirmed equal after fetch).
- Commits after rebase: docs-shots `c354a291` (was eb7b4c5c), CHANGELOG `fd4b8ef7` (message `docs(changelog): finalize 7.0.0 — move to top, add missing entries (SC-11)`).
- 7.0.0 section moved above 6.0.2; heading is exactly `## 7.0.0`; first line under it `Previously numbered 6.0.0.`. `grep -c '^## 7.0.0$'` = 1; no "unreleased" in the heading (two other "unreleased" hits are unrelated body text at lines ~2200 and ~2397, pre-existing).
- Section size: 1606 content lines before (1607 incl. trailing blank) -> 2213 after (heading to last line); `sed -n '/^## 7.0.0$/,/^## 6.0.2$/p'` prints 2215 lines (incl. the 6.0.2 line) and stops at 6.0.2. File 1814 -> 2418 lines.
- 80 bullets added (Block A 5, B 35, C 30, D 10), verbatim, each anchor text re-checked before insert (lines 102, 115, 510 matched). A blank line separates each block from its neighbours.
- 2b fixes: line 18 "below" -> "above"; two "6.0.1" -> "6.0.2" (versions.json pin, "looked in 6.0.2 and earlier"); the nonexistent "Search compendium" command replaced with the two real commands registered in src/authoring/compendiumInsert.ts: "Insert Draw Steel: compendium reference" and "Insert Draw Steel: compendium block (snapshot)" (the bullet described both reference and inline copy, so both are named).
- 28 sidebar/edit-form lines untouched; no "no longer actively developed" line; workspace CHANGELOG untouched; battery not run.

## Verification
- diff of old vs new 7.0.0 section: only 7 old lines removed (heading + the 4 fixes); everything else is additions.
- 6.0.2 and 6.0.1 sections identical to before except the above/below fix; file ends with the original trailing blank line.
- Worktree clean after commit.
