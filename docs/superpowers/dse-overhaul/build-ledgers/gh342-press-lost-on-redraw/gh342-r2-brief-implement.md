# gh342 r2 — production version of the press tracker

Read `gh342-brief-common.md`, the ledger and `gh342-r1-probe.md` first. The design is decided (ledger D1 to D8). Start from the prototype, do not redesign it.

## Start
1. In the worktree's plugin dir, on branch `gh342-press-lost-on-redraw`: fetch, rebase onto `origin/develop` (`9117187e` at dispatch).
2. Bring in the net change of `gh342-r1-proto` (`git -C <plugin dir> diff 484c31e4 43ac865c`, three files) as one commit. Leave the prototype branch alone; do not merge its history.

## Make it production code
- Drop "PROTOTYPE" and the `stats` diagnostics unless your lifecycle check truly needs one; it can see an added click by `isTrusted === false`.
- Same comment style and density as the neighbouring files: say why, once. Style and lint as the repo has it. Keep `drawnPosition` / `isDrawnFrom` in the host.
- Check these and fix what is wrong: a second press while the first still waits for its card; a view that throws in its click handler; plugin off between release and the added click; every listener, observer and timer gone after each way a press can end; the observer runs only during a press.
- Do not hold or delay any write. Do not touch the sidebar, keyboard or touch paths.

## Tests
- jest (dom project), one test per rule in r1's "What the implementer must test" that jsdom can express. jsdom has no layout: stub `elementFromPoint` and `getClientRects` per test. Drive the real `ViewRegistry` and `ReadingModeBlockHost` where possible, not hand-made fakes. Port the pairs of `/tmp/claude-1000/s/281410877227/scratchpad/gh342-r1-probe-p7x/scripts/p7x_ident.mjs` as a table test of `isDrawnFrom`.
- Each test must fail when its rule is removed. Prove it: break each rule in the source once, note which test went red, restore.
- **One new lifecycle scenario for #342**, next free `G-S` id, in `visual-harness/obsidian-lifecycle.mjs`: real mouse input, redraw forced inside the press by the method at the end of r1's test list, in Reading view and Live Preview, a plain block and identical blocks in callouts. It checks the note's values: every press counted once, in its own block. It must also hold one negative: a release on another control changes nothing. It must PROVE per press that the redraw fell inside the press (the pressed node was taken out of the page), and fail if it did not, or the check is empty. It must be red on `9117187e` and green on your head; show both.
- Put it in a lifecycle part and update what `--check-parts` and the docs count (65 becomes 66).
- **Do not change G-S61.** Run it alone 3 times and report.

## Docs
- `CHANGELOG.md` of the plugin: one bullet under Unreleased, in the file's own style, plain words for players (a click on a card's button right after another click could do nothing; now it counts).
- `.repo-docs/`: a short paragraph where the redraw/adoption of cards is described (grep `adoptView`), current state only. `visual-harness/README.md` if it lists scenarios.
- Nothing in `dse-verify` (workspace level): give the ticket-owner the new numbers instead.

## Gates on your final head
tsc, lint, `lint:review`, jest, build, full lifecycle and full e2e (both under the host lock), shots, `npm run freeze`, parity. Expected: the common brief's numbers plus your own additions; no CSS change, so freeze 320/320 with the baseline file untouched. Give `sha256` of `main.js` and `styles.css`. Shots under Obsidian's 1.15.1 stylesheet cache: see dse-verify, `#332`, if the stylesheet differs.

## Report
`gh342-r2-implement.md` in the ledger dir: head sha and base, files changed, rule-to-test table with the red proof, lifecycle proof red and green, gate table, what you did not verify.
