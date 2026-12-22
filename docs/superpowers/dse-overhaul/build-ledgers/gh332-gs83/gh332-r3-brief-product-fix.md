# gh332 r3 — product fix (panel held across an adoption), G-S83 made to pin it, GitHub proof

Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh332-gs83/gh332-brief-common.md` (rules, obey), then `gh332-decisions.md` (same dir; the "2026-12-22" section is the ruling you implement; `gh332-r2-brief-fix.md` is superseded), then sections 1, 3, 4, 6 of `gh332-r1a-investigate.md`.

Checkout: `/home/scott/code/steelCompendium/worktrees/gh332-gs83/draw-steel-elements`, branch `gh332-gs83` @ `5eca7d82` (clean; `git fetch`, rebase if origin/develop moved). Reference code on local branch `gh332-r1a-wip`: product prototype `d3ea7f31`; write-delay lever `72dfda39`; plain-pane trial `21c02527`. No `GH332_*` env read may land. Scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r3-impl/`. You do not push `gh332-gs83`.

## Commit 1 — product: `src/framework/host/adoptView.ts` + the reveal rule in `styles-source.css` (`:17207`)
Harden the prototype `d3ea7f31`:
- If `entry.root.matches(':hover')` just before the move, set `data-dse-chrome-hold` on the root after it; the reveal rule accepts it (same revealed state, same `:not([data-dse-print="on"])` Steel scope); it is dropped on the first real `mousemove` in the root's own document once the root is connected (moves while it is detached do not count), and also when the pointer leaves the window (`mouseleave` on documentElement or equivalent), with a timed backstop. A second adoption while a hold is active must not leak listeners or timers or end the new hold early. All window/document access through `root.ownerDocument` (popouts).
- Touch: `:hover` is sticky after a tap, so a tap on + must not leave the panel held up. Apply the hold only where the device really hovers (`matchMedia('(hover: hover)')`), after reading what the mobile/coarse-pointer chrome CSS does; say in the report what you found.
- Comment says why (moved element loses :hover; the panel is drawn outside the card's box and click-through until the card is hovered, so it can never re-hover from there), refs #332/#334, and that the Live Preview pane rebuilds the card instead and is not covered (#334). Keep it to what a reader needs.
- Jest tests in the existing adoption suite (`test/**/view-adoption.test.ts`): hovered root gets the hold after adoption; not hovered gets none; a move while detached does not end it; first move once connected ends it; backstop ends it; two adoptions in a row; no hold when `(hover: hover)` does not match. Plus the CSS arm in the chrome CSS test if that suite pins the reveal rule. Show the tests fail without the code.
- `CHANGELOG.md`, one `[FIX]` bullet under the existing `## Unreleased` in that file's Before/Now style (issue ref #332): after + or - the menu panel above a card in a hover preview or in Reading view no longer disappears from under the pointer, and a click on its pencil opens the form rather than going through to the text behind. Say Live Preview panes are not changed by this. Touch no version heading.

## Commit 2 — harness: `visual-harness/obsidian-lifecycle.mjs`, only `gs83Kit` / `gs83FormTrial` / the G-S83 scenario
- Split `clickRevealed(expr, label)` into `reveal(expr, label)` (the walk and hit test exactly as today, returns `p`) and `clickRevealed` = reveal + press. Walk, sleeps, 4 s limit and `elementFromPoint` test unchanged. Label at every caller (incl. the modal trial and G-S112).
- On give-up: best-effort screenshot at that moment (see how `origin/gh332-probe-diag` reaches `t.shot`), and the message keeps its beginning `the pointer never hits … at {…}` and appends `[label]` + compact state: card `:hover`, root same/rebuilt and same/other parent since the start of the walk, `elementFromPoint(p)` tag+classes, pencil rect, panel `pointer-events`/`opacity`.
- `gs83FormTrial`, first opening. Replace the 250 ms sleep after + with a fixed order: before the + press, wrap `app.vault.process` page-side so the write to the source note waits on a promise the harness releases (restore the original and release in `finally`, whatever failed; must not leak into later scenarios); press +; `reveal(pencil, '<mode> after +')`; assert the redraw has NOT happened yet (`viewRegistry.stats.claims` still at its pre-press value) so the trial cannot silently test the easy order; release the write; wait on the state r1a §5 item 1 gives (claims above, no pending write for the note, entry connected and not claiming; 8 s, clear message); then, WITHOUT any mouse event, require that `elementFromPoint(p)` is still the pencil (poll briefly for the frame, at most ~500 ms, no nudges), failing with a message that says the pencil vanished under the resting pointer when the card's own + redrew it, plus the same state; then press at `p`. Record it in `rec` and name it in the scenario's ok line.
- After Save: remember the root before pressing, wait for a different root with its pencil drawn before the second opening (r1a §5 item 2).
- One new cell `form pane rv`: a plain Reading pane, same + / rest / release / still-hit / press opens the form / Escape (port from `21c02527`, small). Not a Live Preview pane cell (#334).
- Update the helper's Footguns comment with the measured rule, short.
- No retries, no other scenario touched.

## Local checks (script files; summary line of each)
1. New harness, product commit reverted in the working tree, rebuilt: G-S83 must be RED in `form rv`, `form lp` and `form pane rv` with the vanished message; look at one screenshot. Restore.
2. With the fix: `--only=G-S83,G-S87,G-S91,G-S112` twice 4/4; `--only=G-S83` five more times 1/1.
3. OLD harness (`5eca7d82` file) + r1a's write-delay lever at 150 ms against the NEW product: 3 runs green; against the old product: 1 run red.
4. `node visual-harness/obsidian-lifecycle.mjs --check-parts`; `npm run lint`, `npm run lint:review` (0 errors, 42 warnings); full `npx jest` ; tsc/build as the dse-verify skill's battery names them; the freeze/parity/shots checks the skill requires for a CSS change (`grep` it for `freeze`; expected no drift: no static state changes).
5. `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock npm run obsidian-lifecycle -- --part=5/7` → 7/7. The full lifecycle run and e2e are the owner's later round.

## GitHub proof — ONE throwaway branch `gh332-probe-arms`, ONE run
Branch = `gh332-gs83` + one probe commit: `.github/workflows/plugin-ci.yml` replaced by a probe-only workflow (model: `origin/gh332-probe-diag`'s; `on: push` to that branch, `contents: read`, `fail-fast: false`, `timeout-minutes: 30`, artifact upload always) plus the arm inputs: a reverse patch that removes commit 1's `src`/CSS, and a copy of develop's harness with only the lever (`GH332_WRITE_DELAY`). Each cell prepares its arm, prints which product/harness files it runs (sha256), then loops 5 iterations of `--only=G-S83` (one part-5 run for `part5`):
| arm | harness | product | matrix | cells | expected |
|---|---|---|---|---|---|
| U1 | old + lever | old | delay 100,150,200 x 2 | 6 | red |
| F1 | old + lever | new | delay unset,100,150,200,250 x 2 | 10 | green |
| U2 | new | old | x 2 | 2 | red |
| F2 | new | new | x 10 | 10 | green |
| part5 | new | new | x 30 | 30 | 7/7 |
Do NOT re-run the workflow: GitHub drops the earlier attempt's artifacts. Poll with short calls (sleep ≤ 240 s), then collect all logs, and artifacts of every unexpected cell plus one U1 and one U2 red. Tally per arm and per delay: runs, reds, each distinct FAIL line. Any red in F1/F2/part5: full line + state + what its screenshot shows. Do not delete the branch.

## Report
`gh332-r3-product-fix.md` in the ledger dir, ≤10-line summary on top: shas, gate lines, run id, tally table, anything not verified; `Drive-by fixes:` / `Follow-ups:`. If a finding contradicts this brief (e.g. the hold does not work on some path), stop and return `STATUS: NEEDS_CONTEXT` rather than working around it. Append progress to the report file after each step, so a cut-off loses nothing.
