# Text for the dispatcher at landing

## dse-verify CURRENT
**CURRENT — dse develop @ `ceb80e08` (2026-12-24; GitHub #339 on `1ca93051`; the migration report note and end-of-run Notice claim updated links only when the setting was on):** tsc clean · lint 0 errors (1 warning) · `lint:review` 0 errors / 42 warnings · jest **15913 passed / 2 skipped** (347 suites passed + 1 skipped) · e2e **`OBSIDIAN-E2E done: 1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (a run on `6b46a9f1`, same built files, had 3 load-time failures: INIT-W10, POOL-C08, POOL-E06; 9/9 alone; noted on #325) · lifecycle part 2 **16/16** on `6b46a9f1`; all seven parts 65/65 on `e1114099`, before #266 was under it; not repeated in full on this commit · `main.js` sha256 `226bc0f8cf0d0f181f4361d4d2f5ee9f27b86f4e2536c80ebee7d24b4e7c08c4`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (unchanged, so shots, freeze and parity were not run locally).

## Handoff entry
### 2026-12-24 — draw-steel-elements#339: the migration report note no longer claims links were updated when they may not have been
- **Fix:** the setting read in the Move click travels window -> `main.ts` -> `execute` -> report. Off or unreadable: how to fix a link, plus old and new path of every moved file. The end-of-run Notice and two docs pages made the same claim and are fixed.
- **Rule:** the plugin cannot see the user's answers to Obsidian's prompts, so the text never says more than "only if you told it to". `linksSentence` is shared by the window and the note.
- **Filed:** #353. Known: #269. **Not verified:** unreadable setting in real Obsidian, macOS, Windows, phones.
- **Ledger:** `gh339-migration-report-links/` (copy to `build-ledgers/`; leave out `gh339-bundles/`).
