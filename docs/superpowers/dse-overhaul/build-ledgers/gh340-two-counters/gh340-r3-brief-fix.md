# gh340 r3 — review fix round
Read the ledger's r2 entry and "Owner rulings after r2" first. P as before.
1. Rebase the branch onto `origin/develop` (`c764bc5b`, the 7.0.5 prepare commit). In `CHANGELOG.md`: the 7.0.5 section stays exactly as on develop; add a new `## Unreleased` above it holding only the #340 entry. Fix it in the docs commit, not a separate one, if the rebase allows.
2. Reword the entry (D7): it applies to any two cards that save, e.g. two counters or a counter and a stamina bar. Keep Before/Now, plain words.
3. Review `/tmp/claude-1000/s/064837149387/scratchpad/gh340-r2-rev-w3f9/w3f9-proto.patch` critically; you did not write it. Look for: the retry accepting a part the base would have refused, `laid` being read by the hover guard before `drawnFrom()` has run, a case where the retry defeats D2's guard. If you find a defect, return NEEDS_CONTEXT with the sequence. Otherwise apply it, see its new test red without the source half and green with it, and commit `fix: ... (#340)`.
4. Gates: tsc, lint, lint:review, full jest (remove `main.js` and `styles.css` first), `--check-parts`, `--only=G-S340` twice, `--only=G-S92` once. Not e2e, not the seven parts: the ticket-owner runs those.
Do not push. Return inline: verdict on the patch with reasons, shas, numbers, log paths, and that `git status` is clean.
