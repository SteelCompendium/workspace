# SC-691 R1 mock report

- STATUS: DONE (mock round; no push; lifecycle, e2e, parity, docs and changelog not run or written, per brief)
- Branch `sc691-montage-difficulty-by-heroes` head: `34308f70` (one commit on `a0e55f6b`; `origin/develop` still `a0e55f6b`, no rebase)
- tsc (incl. `tsc -p e2e`): clean (rc 0). lint: clean (rc 0).
- jest: 14732 passed / 1 skipped (317 of 318 suites). Baseline 14716 / 1, delta +16 = 9 unit + 7 dom.
- shots: 592. Shot files changed vs a clean `a0e55f6b` build: 0 (sha256 of all 592 PNGs identical between the base build and the branch build). The Set limits sheet is not a saved harness PNG.
- freeze: `freeze OK (280/280 frozen print PNGs byte-identical)`, exit 0. No frozen file moved. Baseline file untouched.
- Evidence PNGs (dir `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/evidence/`): `sc691-r1-limits-open-dark.png`, `sc691-r1-limits-open-light.png`, `sc691-r1-limits-hard-pressed-dark.png`, `sc691-r1-limits-noheroes-dark.png`, `sc691-r1-limits-before-dark.png`, plus extras `sc691-r1-limits-narrow-dark.png`, `sc691-r1-limits-narrow-pressed-dark.png` (360 px window).
- Logs (dir `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r1-impl/`): `sc691-gate-tsc.log`, `sc691-gate-lint.log`, `sc691-gate-jest.log`, `sc691-shots-base.log`, `sc691-shots-head.log`, `sc691-freeze.log`, `sc691-base.sha`, `sc691-head.sha`, capture script `sc691-capture.mjs`.

## Files changed (commit 34308f70)

- `src/elements/montage/model.ts`: exported `montageLimitsForHeroes(heroCount)` returning `{easy, moderate, hard}` each `{success, failure}`; types `MontageDifficulty`, `MontageLimitPair`. Five-hero table, shift by `count - 5`, each limit floored at 2 on its own; a count that is not a positive integer gives the five-hero numbers.
- `src/elements/montage/ConfigModals.ts`: `MontageSetLimitsModal` gains a `heroCount: () => number` constructor argument (before `onSave`), a Difficulty row of three chips above the two fields, and a hint line. Exported `difficultyHint(count)`.
- `src/elements/montage/view.ts`: passes `() => montageRoster(this.model).length` (live, read when the sheet opens; the same roster list Remove a hero uses).
- `styles-source.css`: `.dse-mt__sheet-difficulty`, `.dse-mt__sheet-diffchip`, `-diffname`, `-diffnums`; tokens only; reuses `.dse-mt__sheet-chipglyph` and `.dse-mt__sheet-hint`.
- `e2e/manifest/montage-limits-modal.ts`: registered the three chip ids (kinds `click`, no scenario rows) so the census test is green.
- `test/unit/model/montage-limits-for-heroes.test.ts` (9 tests), `test/dom/elements/montage-limits-difficulty.test.ts` (7 tests).

## Control ids added

`montage.limits.difficulty.easy`, `montage.limits.difficulty.moderate`, `montage.limits.difficulty.hard` (suffix carries the value, as `montage.log.result.<value>` does). Existing ids unchanged. The e2e exercised-set gate will want `click` pairs for these 3 ids when e2e specs are written (not this round).

## Choices where the brief was silent

- Chip content: name (with the check glyph beside it, slot reserved when unpressed so nothing shifts) over `5 / 5`. Pressed = accent border + check + bold name (same grammar as the hero chips).
- Chip row wraps in a narrow window: at 360 px the three chips go to two lines (Easy + Moderate, then Hard alone at full width; see the narrow PNGs). Readable, not clipped; a tidier narrow layout (label above the chips) is possible if Scott wants it.
- An empty field reads as 0 and matches no chip (no chip sets a 0).
- Hero count function is passed like the Remove modal's `heroes` function, so it is read at open and never cached.
- The `mid` fixture is 5 heroes with limits 6 / 3, which matches no chip, so nothing is pressed when the sheet opens in the evidence shot; a chip is pressed on open only when the note's limits already equal a row.
- Evidence rendering: the harness's mock Modal puts `modal-container dse-modal` straight on `<body>`, so Obsidian's `.modal` frame never applies and the existing sheet looks unframed. My capture script rebuilds Obsidian's real shape (`.modal-container.mod-dim > .modal-bg + .modal.dse-modal`) before shooting, so the pinned app.css frames it. This is the browser harness, not real Obsidian (the real-Obsidian camera `modal-montage-limits` was not run). The no-heroes shot was made by removing all five heroes through the real Remove a hero window in the harness. The "before" shot is the same script run against a clean `a0e55f6b` build.
- jest log contains `findDriftedTokens` TypeError stack traces on stderr; these are the existing negative-case tests of `obsidian-light-island.mjs` printing, suite green.

## Drive-by fixes:

None.

## Follow-ups:

- The harness's mock Modal does not reproduce Obsidian's `.modal` DOM shape, so every harness modal shot (`montage-sheet-log` included) renders unframed and stretched. Evidence for modals needs the real-Obsidian camera or surgery like `sc691-capture.mjs`.
- Pre-existing, visible in the before shot: the Success limit and Failure limit inputs do not left-align (their labels wrap to different widths: input left edges 212 vs 200 px in the 2x crop). Not touched.
