# SC-691 R2 implementation report

- STATUS: DONE_WITH_CONCERNS. No push. One concern: no single clean full `npm run e2e` line (see Gates); the union of the full run and its re-runs is 983/983 and 549/549.
- Plugin head `7d49e5aa` (4 commits) on base `1c7e9c73` (`origin/develop`; first rebased on `545a4804`, then moved as told). Superproject head `0c8bfdcb` (1 commit: changelog) on base `3e77ecd2` (`origin/main`; `ca49e16e` is its ancestor, main had moved one more doc commit). `v2` at `457b617f`, `steelCompendium.github.io` at `2e587120` (both fast-forwarded to the pinned shas); the `draw-steel-elements` pointer is not staged.
- Gates at `7d49e5aa`: tsc (incl. `tsc -p e2e`) clean; lint clean; jest 15136 passed / 1 skipped (base 15116 / 2 skipped; +19 new tests, +1 from the shots cache); shots 636, 0 shot files changed; freeze 280/280; parity 0 gaps / 0 undeclared / 24 declared.
- Lifecycle: 62/64 (union of the seven parts, G-S59 counted from its solo re-run). Red: G-S112 (SC-719, as at base) and G-S97, which fails the same way on a clean `1c7e9c73` checkout on this host (5 broken expectations "the pick did not land in the edited note"), so not caused by this change (the base's expected 63/64 would have only G-S112). G-S59 failed once under load ("not the geometry under test") and passed alone.
- e2e: full run `834/983 ok, 130 failed, 19 known-bug, coverage: 471/549 pairs`: all 130 "did not run" (session launch / `before all` hook timeouts; 5+ other e2e runs on the host, load 20-28). Re-runs of those tests passed; union of the five runs: 983/983 ok (964 plain + 19 known-bug), 0 failed, coverage 549/549, 0 missing, 0 unmanifested. Base was 951/970, 540/540: +13 tests (MONT-S08..S20), +9 pairs.
- Freeze/shots: all 636 non-Obsidian shot files byte-identical to a clean `545a4804` build (sha256 diff empty); freeze `OK (280/280)`.
- Evidence (real Obsidian): `.../evidence/sc691-r2-obsidian-limits-before.png`, `sc691-r2-obsidian-limits-after.png`, `sc691-r2-limits-3heroes-moderate-dark.png`, `sc691-r2-limits-3heroes-moderate-light.png`, `sc691-r2-limits-narrow-dark.png` (full paths below).

## Commits

Plugin (`/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/draw-steel-elements`, branch `sc691-montage-difficulty-by-heroes`):
- `6d7663c3` feat(SC-691): difficulty chips in the montage Set limits sheet, from the hero count (round 1, rebased)
- `b5e9a133` feat(SC-691): the Set limits sheet asks the board for the hero count on every press; one label column for the three rows
- `ce7a6900` test(SC-691): real-Obsidian e2e for the Difficulty buttons (MONT-S08..S20); register their click, Enter and Space pairs
- `7d49e5aa` docs(SC-691): Set limits difficulty buttons in gm-trackers and the plugin changelog

Superproject: `0c8bfdcb` docs(SC-691): changelog: Set limits difficulty buttons.

## Files changed (this round, on top of round 1)

- `src/elements/montage/ConfigModals.ts`: the hero count is a getter asked when the window opens and on every chip press; a press that finds a new count redraws the chips (numbers, accessible names) and the line first, then fills the fields with what the chips now show. The three rows carry `dse-mt__sheet-field--limits`.
- `styles-source.css`: `.dse-mt__sheet-field--limits > .dse-mt__sheet-label { flex: 0 0 9.4em; white-space: nowrap }` and, under 520 px window width, a stacked layout (label above its field). Tokens only; the Log an action sheet's rows do not carry the modifier.
- `e2e/specs/montage/limits-difficulty.e2e.ts` (new, MONT-S08..S20), `e2e/manifest/montage-limits-modal.ts` (each button: `click`, `press:Enter`, `press:Space`; rows S08, S10, S19; header comment).
- `test/dom/elements/montage-limits-difficulty.test.ts`: +3 tests (live count on press: hero added; heroes down to none; the label-column contract), `test/unit/model/montage-limits-for-heroes.test.ts` unchanged.
- `docs/gm-trackers.md` (new passage "Set limits… and the difficulty buttons"), plugin `CHANGELOG.md` (`[FEATURE]` bullet above SC-690's), workspace `CHANGELOG.md` (one bullet above SC-690's, `## Unreleased`).
- `.repo-docs/`: nothing describes the Set limits sheet or its census ids; `architecture.md` only lists Set limits among windows covered by the outside-edit hand-off. No change.
- `docs/Media/`: no picture of the Set limits sheet (only `montage-sheet-modal.png`, the Log an action sheet). Not regenerated.

## New e2e ids and pairs

MONT-S08 numbers and accessible names for four heroes; S09 empty board (five-hero numbers, hint, press + Save); S10 pressed state on open / press / typing; S11 press + Save writes only the two keys (one write); S12 press + Cancel; S13 press + Escape and the X; S14 one-time fill (add a hero, remove a hero, limits unchanged); S15 typed number wins over a button; S16 two blocks, text above/between/below byte for byte; S17 unknown keys survive (written after the montage's own keys, other keys keep order); S18 hero added from outside closes the window (Notice, nothing written), reopened it shows three-hero numbers; S19 keyboard (first control focused, Tab order, Enter and Space on every button, Save by keyboard, focus back on the menu item); S20 shared left edge and one-line labels.
Pairs: 9 new (`montage.limits.difficulty.{easy,moderate,hard}` x click, press:Enter, press:Space); gate total 540 -> 549.

## Shot files that moved

None. 636 files, sha256 identical to a clean `545a4804` build (that build and the final-head build differ by no shot file; `1c7e9c73` was not shot separately, my head is on it). Freeze 280/280. The Log an action sheet's harness shot `montage-sheet-log--steel-*.png` is among the unchanged files, and the rule that fixes the label column does not apply to its rows.

## What 3b found in real Obsidian (camera `modal-montage-limits`, `sc691-r2-obsidian-limits-before.png`)

1. Title too close to the first row: in real Obsidian the title sits normally above the first row (about 12 px from the title text to the row). Round 1's tightness was the harness's hand-rebuilt frame. Changed nothing; no CSS for it.
2. Labels and fields not lined up: real, in real Obsidian too ("SUCCESS / LIMIT" wrapped, fields at x 82 and 76 px). Fixed as above; after the fix the buttons, Success limit and Failure limit start at the same left edge and the labels are one line (`sc691-r2-obsidian-limits-after.png`, asserted by MONT-S20).

## Findings and choices where the brief was silent

- **An outside edit cannot leave the window open with a stale count.** In real Obsidian an edit to the same block closes the sheet (SC-650: Notice "The note changed outside, so this window closed without saving"), so the "hero added from outside, then a chip press" case cannot be reached in the running app. The live count on every press (3a) is pinned in jsdom (two tests mutate the live model while the window is open). The e2e (MONT-S18) pins what the user sees: the window closes, nothing is written, and reopening shows the numbers for the new count.
- Initial keyboard focus is on the first button (Easy), the kit rule ("first control", `managedModal` section 2.6), as in Remove a hero. Before round 1 it was the Success limit field. A Director who opens the sheet only to type must now Tab past three buttons. Focus ring on Easy next to the check on a pressed button is visible in the evidence PNGs; state never rests on colour alone (check glyph, bold name). Kept; raised in case Scott prefers focus on the field.
- Label column 9.4em, stacking under 520 px; at 390 px the three buttons stay on one row (`sc691-r2-limits-narrow-dark.png`).
- Evidence rendering is real Obsidian (private Xvfb). The 3-heroes and narrow pictures come from a one-off copy of the camera in the worktree (removed afterwards; copy kept at `.../sc691-r2-impl/sc691-oneoff-camera.mjs.txt`), narrow by CDP device-metrics override to 390 px.
- Round 1's `Easy` and `Moderate` both read pressed at one hero (accepted by the ruling); S16/S17 use that board and press Hard.

## Gate detail

- tsc / lint: `sc691-gate-tsc.log`, `sc691-gate-lint.log` (rc 0, no output).
- jest `Tests: 1 skipped, 15136 passed, 15137 total` (326 suites + 1 skipped). One earlier run on the previous base showed Jest's "worker process failed to exit gracefully" line; the montage test file alone with `--detectOpenHandles` has no open handle.
- Lifecycle parts at `7d49e5aa`: part 1 21/21, part 2 16/16, part 3 9/9, part 4 4/4, part 5 6/7 (G-S59 red under load; `--only=G-S97,G-S59` run: G-S59 ok), part 6 3/4 (G-S97 red), part 7 2/3 (G-S112 red). Union: 62 ok of 64 (G-S59 from its solo re-run); G-S97 and G-S112 red. G-S97 on a clean `1c7e9c73` checkout on this host: red with the same five expectations (`sc691-gate-lcS97base.log`).
- Before the second rebase the same parts ran on `545a4804`+mine: 21, 16, 9, 4, 7 ok, part 6 3/4 (G-S97 red). Logs in `.../sc691-r2-impl/old-base-gates/` and `sc691-gate-*.log` (overwritten for the final head where the names match).
- e2e: first full attempt (`sc691-gate-e2e-attempt1-overloaded.log`, killed by me at 26 min with host load 20-28 and `Failed to download and setup Obsidian` / `before all` timeouts); second full run `sc691-gate-e2e.log` (834/983, 130 "did not run"); re-runs `sc691-gate-e2emont.log`, `sc691-gate-e2erer2.log`, `sc691-gate-e2echrome.log`, `sc691-gate-e2erer3.log` (49/49 at shards=1); union script `sc691-union.mjs` -> `sc691-union.out`. My MONT-S08..S20 passed in the full run and again in the montage re-run (13/13 on the old base too).
- Not done: a single uninterrupted `npm run e2e` with 0 failed. The host had 4 to 5 other e2e runs at once. The reviewer should run it when the host is quiet; AUTH-C12 / AUTH-S14 did not fail in any of my runs.

## Drive-by fixes:

None.

## Follow-ups:

- G-S97 (`obsidian-lifecycle`, compendium insert "the pick did not land in the edited note") fails here on clean `1c7e9c73` too, 5 of 5 cells; baseline says it passes. Something about this host or its shared state, not this ticket. Worth a look by whoever owns lifecycle.
- The e2e runner has no guard against several runs starting at once on one host: with 5 concurrent runs 130 tests report "did not run" and the final line reads as a failure. A retry of only the sessions that failed to launch would make the gate usable under load.
- `npm run obsidian-shots` / the camera dirties the tracked file `demo-vault/.obsidian/appearance.json` (adds `"showRibbon": true`) in the worktree; I restored it each time with `git checkout`.
- Initial focus of the Set limits window is now on the Easy button (see choices); if Scott wants typing first, the sheet would need to focus the Success limit field on open.

## Paths

- Evidence: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/evidence/` (`sc691-r2-obsidian-limits-before.png`, `sc691-r2-obsidian-limits-after.png`, `sc691-r2-limits-3heroes-moderate-dark.png`, `sc691-r2-limits-3heroes-moderate-light.png`, `sc691-r2-limits-narrow-dark.png`). No Log an action before/after pair: its pixels did not move.
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r2-impl/` (`sc691-gate-*.log` and `.rc`, `sc691-freeze.log`, `sc691-head.sha`, `sc691-base.sha`, `sc691-union.out`, `sc691-evidence.log`, `sc691-camera-before.log`).
