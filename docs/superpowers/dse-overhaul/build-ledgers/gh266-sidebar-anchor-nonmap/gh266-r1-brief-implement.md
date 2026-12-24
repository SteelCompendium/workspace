# gh266 r1: implement

Read `gh266-brief-common.md` and `gh266-decisions.md` in this folder first. They are binding.

- Plugin checkout: `/home/scott/code/steelCompendium/worktrees/gh266-sidebar-anchor-nonmap/draw-steel-elements`, branch `gh266-sidebar-anchor-nonmap`, at origin/develop `76b5d63a`. Fetch; if origin/develop moved, rebase onto it and say so. Run `npm ci` first (no node_modules yet).
- Baselines: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15842 passed / 2 skipped (345 suites + 1 skipped); e2e `1027/1034 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`. (Measured at `e3815d85`; `76b5d63a` only adds a docs screenshot.)

## Code (`src/framework/sidebar/registration.ts`)
In `bindBlockToSidebar`, after `ensureAnchor` returned a body that differs from the original (a line would be added) and before anything is written:
- read the original body with `readBlockBody(def, body)` (`src/framework/blockBody.ts`; `def` = the registry entry already looked up there). If it throws: stamp as today (D4).
- if it does not throw, read the stamped body the same way. If that throws, or its `rawData` is not a plain map with its own `_dse_anchor` key equal to the new id: refuse. New `BindResult` (`'unanchorable'`), nothing written, no panel, `report.wrote` stays false.
- `sendToSidebar` and `requestPinToSidebar` both show the D7 Notice for it, exact text, once, from one constant.
`ensureAnchor` stays a pure string function; update its and the callers' doc comments only where they are now wrong. Check there is no import cycle problem (`blockBody.ts` imports `chrome/collapsedKey`; `pipeline.ts` imports `registration.ts`). Comments short, citing `#266`.

## Tests (write first; show them red on the unfixed code and record the red output)
- `test/dom/framework/registration.test.ts` (or a sibling file if it reads better): through the real registry, for `sendToSidebar` AND `requestPinToSidebar`: note byte-identical, exactly one Notice with the D7 text, no sidebar panel, `sendToSidebar` resolves false / `requestPinToSidebar` false. Bodies: `hello`, `42`, a `- a` / `- b` list, `null`, `~`, `{current_value: 1}`, an indented map, a map ending in `...` (on `ds-counter`; `hello` on `ds-montage` too); `scc.v1:...`, `[[Goblin]]`, `@Ref.md` and `collapsed: true` + `@Ref.md` on `ds-feature`. Also one inside a callout (`> ` prefix), one CRLF note, and one with two blocks where the cursor is in the bad one (no "multiple blocks" Notice, the good block untouched).
- Still pinned as before: empty body, comment-only body, a normal map, a map whose last value is a block scalar, an already anchored block, a YAML error body without the key (SC-360), `ds-scc` (strictBody, unstamped).
- The unreadable-anchor Notice is unchanged.
- e2e: new spec `e2e/specs/sidebar/send-refused.e2e.ts` + fixtures in the e2e vault's `Sidebar/` folder, following `pending-saves.e2e.ts` and `counter/counter-wrong-block.e2e.ts`. In a real Obsidian with `experimental: true`: open the note in the editor, put the cursor on the `hello` line, run "Send block to sidebar" from the command palette (see `e2e/driver/authoring.ts`; if the driver cannot run this command that way, use `executeCommandById` and say so), assert note file byte-identical after 1.5 s, one Notice with the exact text, no sidebar panel. Ids `SIDE-N01` counter `hello`, `SIDE-N02` montage `hello`, `SIDE-N03` a `ds-feature` that is an `@` reference to a note which exists (its card renders before and after, via the card's Pin item or the command), `SIDE-N04` a normal counter is still stamped and shows in the sidebar. Check those ids are unused. If the coverage manifest or the census wants a row for the command, follow `e2e/README.md` and report the new pair count.

## Docs
`.repo-docs/integration.md`, the `_dse_anchor` contract bullet: two or three sentences on when a pin is refused. No CHANGELOG, no `docs/` (D6).

## Gates, in order
tsc, lint, lint:review, jest (remove a stale `main.js`/`styles.css` first per dse-verify), `node visual-harness/obsidian-lifecycle.mjs --check-parts`, then the new e2e ids alone with `--only=`, then the FULL e2e under the host lock (0 failed, coverage Y/Y; expect 4 more ok than the baseline). Do NOT run lifecycle, shots, freeze or parity: the owner schedules lifecycle.
Commit code, tests and docs as coherent commits before the full e2e run. No push.

## Evidence
One screenshot from real Obsidian of the refused `hello` counter with the Notice showing, saved in this folder as `gh266-r1-notice.png`.
Report: `gh266-r1-implement.md` in this folder. End it with `Drive-by fixes:` and `Follow-ups:`.
