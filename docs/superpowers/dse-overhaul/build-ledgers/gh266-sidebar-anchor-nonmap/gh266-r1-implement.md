# gh266 r1: implementation report

## Executive summary
- DONE. Branch `gh266-sidebar-anchor-nonmap`, commits `87b5ca36`, `3949339e`, `f12a505c` on `76b5d63a` (origin/develop had not moved). Not pushed.
- A block that reads today but not once `_dse_anchor` is added is refused: D7 Notice, note not written, no panel (D1 to D5).
- tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings (all baseline).
- jest 15884 passed / 2 skipped (346 suites + 1 skipped) = baseline + 42. `--check-parts` ok (7 parts, 65 scenarios).
- e2e full `1031/1038 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, exit 0, under the host lock (load 17 to 27, no flake).
- New tests were red on the unfixed code: jest 34 failed / 8 passed; e2e SIDE-N01..N03 failed, N04 passed.
- Not run: lifecycle, shots, freeze, parity (brief).

## Change
- `src/framework/sidebar/registration.ts`: new `anchorBreaksBody(def, body, stamped, id)`. It returns false when `readBlockBody(def, body)` throws (D4), and true when the stamped body throws or is not a plain object (`[object Object]`) whose `_dse_anchor` equals the new id. New `BindResult` `'unanchorable'`, checked before the write and before the "multiple blocks" Notice. One constant `UNANCHORABLE_NOTICE`, used by `sendToSidebar` and `requestPinToSidebar`. `ensureAnchor` is unchanged; its doc comment is still right.
- No import cycle: `blockBody.ts` -> `chrome/collapsedKey` -> `prefOverrides` (type imports only beyond that).
- `.repo-docs/integration.md`: the `_dse_anchor` bullet says when a pin is refused.
- `e2e/README.md`: three fixture-table rows for the new notes.

## Tests
- `test/dom/framework/sidebarUnanchorable.test.ts` (sibling file, 42 tests): 17 refusal cases through each of the two entry points, 5 still-stamped bodies, already-anchored and `ds-scc` unwritten, unreadable-anchor Notice by exact text.
- `e2e/specs/sidebar/send-refused.e2e.ts`: SIDE-N01..N04 (ids were unused). N01, N02, N04 run the command from the command palette with real keys (not `executeCommandById`). N03 uses the card's Pin button: focus by script, then a real Enter.
- No coverage-manifest row for the palette command: the spec does not record a drive for it, so the pair count stays 564. If the owner wants `sidebar.cmd.send-block-to-sidebar` in a manifest, that is one new manifest file and pair count 565.

## Evidence (this folder)
- `gh266-r1-notice.png`: real Obsidian 1.14.4, the `hello` counter note after the command, with the Notice showing. The editor cursor is on the `hello` line, so Live Preview shows the block as source, not as the error card. Taken with a temporary screenshot line in the spec, removed afterwards (not committed).
- `gh266-r1-jest-red.log`, `gh266-r1-e2e-red.log`: red runs on the unfixed `registration.ts`. The e2e red output shows `_dse_anchor: ...` added under `hello` for counter and montage. The e2e red run was made before the `f12a505c` test edit (which only moves the "before" read ahead of the command).
- `gh266-r1-jest.log`, `gh266-r1-e2e-full.log`: green gate logs. The full e2e ran at `f12a505c`.

## Not verified
- Lifecycle scenarios, shots, freeze, parity.
- In real Obsidian: callout and CRLF refusals (jsdom only). The "Send initiative tracker to sidebar" command and the encounter hand-off have no refusal test of their own; both call `sendToSidebar`.
- Any Obsidian other than the e2e pin 1.14.4; mobile.
- `main.js` / `styles.css` left by the e2e build were removed from the worktree.

Drive-by fixes: none.

Follow-ups: none new. A reference-only block is now refused, not made pinnable; that stays #215 (D3).

## r3
- DONE. Commit `480d0381bb0376e87832864d6bb2e9981a7c0a83` (on `f12a505c`), one jest row (LOW-1): `['a block scalar at the left edge', 'ds-counter', '|\nhello']`. No product code change. Not pushed. origin/develop still `76b5d63a`, so no rebase and no full e2e rerun.
- Mutant check: with the "reads as a map holding the id" test in `anchorBreaksBody` replaced by "still reads", the file ran 2 failed / 42 passed (only the new row, once per entry point). Source restored; `git diff HEAD -- src` empty. Log `gh266-r3-jest-mutant.log`.
- Gates at `480d0381`: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15886 passed / 2 skipped (346 suites + 1 skipped), `gh266-r3-jest.log`; production build ok.
- `main.js` sha256 `40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9`; `styles.css` sha256 `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` (the expected develop value). `gh266-r3-sha256.txt`.
- Lifecycle at `480d0381`, one run per part, each under the host lock, every part exit 0, no rerun: **65/65**.

| Part | Result | Lock taken (EST) | 1-min load at start / end | Log |
|---|---|---|---|---|
| 1/7 | 21/21 | 10:49:48 | 16.6 / 4.8 | `gh266-r3-lifecycle-part1.log` |
| 2/7 | 16/16 | 11:08:37 | 8.8 / 9.9 | `gh266-r3-lifecycle-part2.log` |
| 3/7 | 9/9 | 11:21:19 | 2.9 / 3.7 | `gh266-r3-lifecycle-part3.log` |
| 4/7 | 4/4 | 11:42:23 | 15.3 / 11.0 | `gh266-r3-lifecycle-part4.log` |
| 5/7 | 7/7 | 11:56:38 | 4.1 / 4.3 | `gh266-r3-lifecycle-part5.log` |
| 6/7 | 4/4 | 12:13:08 | 14.2 / 11.3 | `gh266-r3-lifecycle-part6.log` |
| 7/7 | 4/4 | 12:40:40 | 8.4 / 3.5 | `gh266-r3-lifecycle-part7.log` |

- Not run at `480d0381`: full e2e (last full run `f12a505c`), shots, freeze, parity.
