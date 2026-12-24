# gh352 r3: fold review findings (text, docs, test only)

`gh352-brief-common.md` and the ledger's r2 rulings are binding. Your lifecycle + e2e script is still running in this checkout: do NOT build, do NOT delete `main.js`/`styles.css`, do NOT touch `src/` or `e2e/`, do NOT run the full jest suite, do not rebase, until `heavy.done` exists.

1. `CHANGELOG.md`, the #352 bullet. Replace it with:
   - Title: **Statblocks with the old `roles:` key show both words when "Retainer", "Companion" or "Champion" is listed with a role** (#352).
   - Before: in a statblock written with the pre-7.0.0 `roles:` key, the card's header showed only the last of the two: `Retainer` then `Harrier` showed "Harrier".
   - Now: it shows "Retainer Harrier", in either order.
2. `docs/statblock.md` lines 122 and 385: add Champion, Companion and Retainer to the organization lists, keeping each line's own style.
3. `test/unit/model/statblockConfig.test.ts`: run the "alone is the organization" `test.each` over all nine names (keep the #352 comment true). The "listed with a role" one stays at three.

Run only the two touched/related test files now. One commit, no trailer, no push. Then END YOUR TURN with STATUS: R3_COMMITTED and the sha; the owner resumes you when the long gates are done, for the final checks and the report.
