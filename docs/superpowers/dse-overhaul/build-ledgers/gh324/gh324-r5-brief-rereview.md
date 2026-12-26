# gh324 r5 — scoped re-review of `3aa7d9e2..9e399530`

Only the delta. Read `gh324-r4-fix.md`. Update your own clone to `9e399530`.
1. Is each of your findings fixed as prescribed? Is anything else in the delta?
2. The MEDIUM fix was your proposal, so attack it: find a real sequence in the harness where `pick()` now drops the picture of the real failure, keeps a stale one as `<id>-FAIL.png`, or writes the same failing cell twice. Include a one-entry list plus the final assertion, a check that fails, is reported by a list, and fails again with the same words, and a swallowed wait before the real one.
3. LOW 4 tests: repeat your surviving breaks; which still survive, and does any matter?
4. Run tsc, lint, jest on `9e399530`. Read r4's lifecycle log for the rest.
Return inline (no file needed): LAND or FIX, findings, numbers.
