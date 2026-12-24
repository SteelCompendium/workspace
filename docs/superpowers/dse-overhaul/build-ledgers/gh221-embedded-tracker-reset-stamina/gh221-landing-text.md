# Text for the dispatcher at landing

## dse-verify CURRENT
**CURRENT — dse develop @ `cd331874` (2026-12-24; GitHub #221 on `bb88d9b0`; tests only: e2e INIT-X08 and INIT-X09 reset an embedded initiative tracker, new fixture `Initiative/rich-embed.md`):** tsc clean (incl. `tsc -p e2e`) · jest **15936 passed / 2 skipped** (347 suites passed + 1 skipped) · lint 0 errors (1 warning) and `lint:review` 0 errors / 42 warnings on the original base `ceb80e08`, not repeated after the rebases · e2e **`OBSIDIAN-E2E done: 1033/1040 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** on `21e405cd` (same commit on `24f96596`, before #352), no reruns; on this commit only `reset-encounter.e2e.ts`, **9/9** · lifecycle parts 6 and 7 **4/4 · 4/4** on this commit; parts 1 to 5 **57/57** on `323512cb` (same commit on `ceb80e08`, before SC-740 and #352), not repeated · `main.js` sha256 `c5e5959818c40347a45803340734a1257a278473dde6a3a221b829a83389be9b` and `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a`, both identical to `bb88d9b0` (shots, freeze and parity not run).

## Handoff entry
### 2026-12-24 — draw-steel-elements#221: embedded tracker at 0/30 after Reset encounter was already fixed by SC-576; now tested
- **Finding:** never embed-specific. SC-576 (in 7.0.0) redraws from the written note. No product change, no CHANGELOG entry.
- **Tests:** INIT-X08 (Reading view), INIT-X09 (Live Preview). Red on the `97a9c93b` source, on Obsidian 1.14.4 and 1.15.1.
- **Not probed:** hover previews, canvas, pop-out windows, mobile.
- **Ledger:** `gh221-embedded-tracker-reset-stamina/` (copy to `build-ledgers/`).
