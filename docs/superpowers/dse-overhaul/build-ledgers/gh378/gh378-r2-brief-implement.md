# gh378 r2: production version

Read first, all in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh378/`: `gh378-brief-common.md`, the ledger `gh378-decisions.md`, `gh378-r1-probe.md`. The design is decided (D1 to D7). Do not redesign it. You did not write the prototype; read it critically.

## Start
1. Worktree plugin dir, branch `gh378`: `git -C ... fetch origin`, rebase onto `origin/develop` (`ebc24649` when this was written). `npm ci` only if `package.json` changed.
2. Bring in the prototype's net change as TWO commits: (a) = `diff fae3f94f ba50721f` (the record counts only on the block it was written on), (b) = `diff ba50721f c16fceae` (a card handed to a twin is drawn again). (b) must stay removable alone: its tests and lifecycle cells go in its own commit or in commits after it, never mixed into (a)'s. Leave the `gh378-r1-*` branches alone.

## Code
- Behaviour stays that of `c16fceae`. If you find it wrong somewhere, fix it with a test and say so; if that is not small, stop with NEEDS_CONTEXT.
- Comments: why, once, in the style of the file, understandable without r1's report. (b)'s comment names what it is for. Where existing comments now say something untrue (the header of `remountReused.ts`, `lastWrite`, `reconcile`: "a body other than the one the view knows"), correct them.
- Cost: `movedToTwin` runs per live view at every redraw and splits the note text twice. Measure 50 identical counters in one embedded note and in one embedded callout, head against base, time from save to last card drawn (`gh367/evidence/r5-scripts/r5_cost.mjs` does this outside embeds). If the head is more than about 50 ms slower at 50, find a cheap early exit or reuse the caller's line cache.
- `git grep` for other callers of `isSamePlace`, `lastWrite`.

## Tests (jest, dom project, `test/dom/framework`, through the real registry, host, remounter and pipeline)
- One per rule in r1 section 7, plus: the accepted cost of (b) is stated as a test (refused with the Notice, not written wrong).
- For each rule break the source once, note which test goes red, restore. Give the table.
- One element other than the counter in at least one test.

## Lifecycle scenario `G-S378`
r1 section 8, cells (a) to (e), plus (f): #376's own steps, plain counters in a heading embed, Live Preview, every click saved. Cells (e) and (f) belong to (b). Each cell asserts that the card really moved (r1 says how), checks the note after EACH click, no Notice, cards equal the note, text above and below the blocks unchanged. No timers beyond the harness's own waits. Follow the authoring rules in `visual-harness/README.md`. Put it in the shortest part that has room (`--check-parts` must pass; count 67 becomes 68 in the docs that name it).
Proof: red on `ebc24649`'s plugin code, cell by cell; green on your head 5 times in a row; and with (b) reverted, exactly (e) and (f) red.

## Docs
- Plugin `CHANGELOG.md` under Unreleased, plain words for players: one bullet for the wrong counter, and one for the heading embed (#376) in (b)'s commit.
- `.repo-docs/architecture.md`: only if it describes this mechanism, one or two sentences of current state.
- Nothing at workspace level; give the owner the numbers.

## Gates, on the final head
Order as in `dse-verify`: tsc (also `tsc -p e2e`), lint, `lint:review`, jest, build, full lifecycle and full e2e (both under the host lock), shots with `DSE_SHOTS_STRICT=1`, `npm run freeze`, parity last. One run each; a red gate is reported with its lines, never rerun away silently. Expected: the common brief's numbers for `ebc24649` plus your additions; the freeze baseline file untouched; `styles.css` unchanged. Give the `sha256` of `main.js` and `styles.css`, and jest with the shots cache.
**First finish code, tests and `G-S378` with proof; report READY_FOR_REVIEW with the quick gates (tsc, lint, `lint:review`, jest). Do not start the full lifecycle, e2e, shots, freeze and parity: the owner resumes you for them after the review.**

## Report
`gh378-r2-implement.md` in the ledger dir: head sha and base, commits, files, rule-to-test table with red proof, lifecycle proof, cost table, gate table, differences from the prototype, what you did not verify.
