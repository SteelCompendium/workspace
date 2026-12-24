# Text for the dispatcher at landing

## dse-verify CURRENT
**CURRENT — dse develop @ `bb88d9b0` (2026-12-24; GitHub #352 on `24f96596`; the old `roles:` key keeps Champion, Companion and Retainer as the organization):** tsc clean · lint 0 errors (1 warning) · `lint:review` 0 errors / 42 warnings · jest **15936 passed / 2 skipped** (347 suites passed + 1 skipped) · e2e **`OBSIDIAN-E2E done: 1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (one run, no reruns) · lifecycle part 7 **4/4** on this commit; parts 1 to 6 **57/57** before the rebase (on `ceb80e08`, without SC-740), not repeated · `main.js` sha256 `c5e5959818c40347a45803340734a1257a278473dde6a3a221b829a83389be9b`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (unchanged, so shots, freeze and parity were not run locally).

## Handoff entry
### 2026-12-24 — draw-steel-elements#352: old `roles:` blocks keep Retainer, Companion and Champion
- **Fix:** the legacy-key shim's organization set (`src/model/StatblockConfig.ts`) now has the SDK reader's nine names (SC-415). `[Retainer, Harrier]` in either order shows "Retainer Harrier". `docs/statblock.md` lists all nine.
- **Known, accepted:** a list with two organizations, one of them a new name (`[Minion, Champion]`), now shows only the last. One combined entry (`- Harrier Retainer`, the old compendium's form) is not split; the card shows both words as before.
- **Not verified:** an old `roles:` block in a real Obsidian; shots, freeze, parity.
- **Ledger:** `gh352-statblock-roles-organization/` (copy to `build-ledgers/`).
- **After landing:** fill the sha, gate line and CI link in `gh352-closing-comment-draft.md`, post it, close #352, remove its `in progress` label.
