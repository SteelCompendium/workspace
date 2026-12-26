# gh367 r2 — production version of the hand-over

Read `gh367-brief-common.md`, the ledger `gh367-decisions.md` and `gh367-r1-probe.md` first. The design is decided (D1 to D10). Start from the prototype; do not redesign it.

## Start
1. Worktree plugin dir, branch `gh367`: fetch, rebase onto `origin/develop` (`53d5ae53` now). `npm ci` only if node_modules is missing or `package.json` changed.
2. Bring in the net change of the prototype (`git -C <plugin dir> diff 5c15674e e634c550`) as one commit. One expected text conflict: a comment line in `viewRegistry.ts`; keep develop's line and `pressCarry.ts` untouched. Leave branch `gh367-r1-proto` alone.

## Make it production code
- Behaviour stays that of `e634c550`. If you find a case where it is wrong, fix it with a test and say so; if the fix is not small, stop with NEEDS_CONTEXT.
- Clean up: the repeated inline casts to `{ hasPendingWrite?: ... }`, the mis-indented `adoptEdit` line in `registerFrameworkElements.ts`, names or comments nobody could follow without r1's report. Comment style as in the neighbouring files: why, once.
- Check: every `leaving` entry is dropped once its write settles; no throw or unhandled rejection from the promise chains when the view unloads, the plugin unloads, or the file is deleted; the `setTimeout(leaveTwin)` in a popout or after unload; `redraw` on an element that left the page; a card with an error card on its block; nested read-only blocks and cards that cannot persist are never given an edit; cost of `hasStrayEdit` / `unsavedEdit` in a note with 50 cards and no pending edit (must be next to nothing).

## Tests
- jest (dom project): one test per numbered rule of r1 section 4 that jsdom can express, through the real `ViewRegistry`, `ReadingModeBlockHost`, `ReusedElementRemounter` and pipeline where possible. **Rule 9 first.** Each must fail when its rule is removed: break each rule in the source once, note which test went red, restore. A rule only real Obsidian can show: say so and check it there.
- Two more elements than the counter in at least one hand-over test (stamina bar, initiative tracker), and one undo toast pressed after its card moved.
- **New lifecycle scenario `G-S367`** in `visual-harness/obsidian-lifecycle.mjs` from r1 section 5 (`r1_gate.mjs`): gates, no timers. Layouts: 2 identical, 3 identical, 2 different in one callout, in Reading view and Live Preview, plus one card alone in Live Preview. It must fail if the write was not held or the redraw did not come between the clicks. Red on `22a84995`, green on your head: show both. Put it in one lifecycle part, update what `--check-parts` and the docs count (66 becomes 67).
- G-S64 (n) and (o): only the change in D9.
- Do not change any other scenario or existing assertion. If one goes red, report it.

## Docs
- Plugin `CHANGELOG.md`: one bullet under Unreleased, in the file's style, plain words for players.
- `.repo-docs/architecture.md`: a short current-state paragraph where redraw and adoption are described. `visual-harness/README.md` if it lists scenarios.
- Nothing in `dse-verify` (workspace level): give the owner the numbers.

## Gates, on your final head
tsc (also `tsc -p e2e`), lint, `lint:review`, jest, build, full lifecycle and full e2e (both under the host lock), shots, `npm run freeze`, parity last. Expected: the common brief's numbers plus your additions; freeze 320/320 with the baseline file untouched; `styles.css` unchanged. Give `sha256` of `main.js` and `styles.css`, and jest with the shots cache. A red gate is reported with its lines, never rerun away silently.

## Report
`gh367-r2-implement.md` in the ledger dir: head sha and base, files changed, rule-to-test table with the red proof, lifecycle proof red and green, gate table, differences from the prototype's behaviour, what you did not verify.
