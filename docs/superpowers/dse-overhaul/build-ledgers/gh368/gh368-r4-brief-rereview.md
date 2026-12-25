# gh368 r4 — scoped re-review of the fix round

Only the delta from `e7cba191` to the new head (sha in the message that sent you here; `git range-diff` if it was rebased). Read the rulings at the end of `gh368-decisions.md`, `gh368-r3-brief-fix.md` and `gh368-r3-fix.md`. Not a fresh full pass.

1. **`aria-controls` left out of the signature.** Can a press now land on a different header or tab? Two tabs of one strip, two collapse headers with the same words in one card, a header whose region changed. Collapse headers and tabs with Space and with the mouse, redraw forced, both modes.
2. **The pressed summary's `open`.** The owner refused your `draftsOf` patch; reason in the ledger. Check the rule taken: closing never becomes opening; + with another `<details>` open still counts; the focus restore onto a summary is still accepted. Say so if you think the ruling is wrong.
3. **`:214`.** Is every wanted focus restore still accepted, and is each remaining clause pinned?
4. Mutate each new rule. Rebuild and compare the bundle hashes. tsc, lint, jest yourself; check r3's logs and exit codes for lifecycle, e2e, shots, freeze and parity.

Same rules as before: your own clone, nothing committed or pushed. Report inline, at most 40 lines: verdict LAND or FIX, findings with file:line, numbers, evidence paths.
