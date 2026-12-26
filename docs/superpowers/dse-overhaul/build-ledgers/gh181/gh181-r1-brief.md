# gh181 r1 — implement (read `gh181-brief-common.md` first, then `gh181-decisions.md`)

## Task
Fix #181 as decided in the ledger D1 to D8 (binding; quote them, do not reinterpret). Tests first.

1. `src/elements/hero/view.ts`
   - One private helper for "the max Stamina this sheet can use": the derived value when it is a finite number above 0, else null. Use it for the gate, for `respite()` (D6) and wherever `?? 0` fed the window. Do not edit `deriveHeroStats.ts` or the schema (#379 is changing them).
   - `renderStaminaRegion`: with no usable max, mount the bar with `canPersist: false` and no `onClick`, tooltip = the reason on a writable host, `READ_ONLY_TOOLTIP` on a read-only one, and add the visible reason line (D3) under the bar. Bar numbers: an unavailable (null) max goes in as NaN so the kit draws "?" (D4); a typed 0 stays 0.
   - `openStaminaModal`: return early with no usable max (defence, the click is not wired).
   - The Recoveries strip stays as it is: with an authored `recoveries_max` its markers keep working, and Catch Breath is already disabled with "Max Stamina unknown".
   - Correct doc comments that this change makes false.
2. `src/framework/kit/StaminaBarPanel.ts`: a max that is not a finite number is written "?" in all three texts (legacy track pill, cluster max, keyboard aria-label). `undefined` max: keep today's output. Geometry stays 0, state word stays empty as today. Do not touch the edit windows' own gauge.
3. `src/views/StaminaEditModal.ts`: the `NO_MAX_MESSAGE` refusal also for a max of 0 or less (D5). Update its comment. Check every caller (`grep -rn "StaminaEditModal("`) and say in the report which can still arrive there.
4. CSS: the reason line reuses the look of `.dse-hero-ref-issue` (add the new class to that selector, or an equivalent minimal rule, in `styles-source.css`). No hard-coded font size.
5. Tests (jest)
   - `test/dom/elements/stamina-entry-points-matrix.test.ts` `[E06]`: turn the `test.failing` into passing tests of the decided behaviour through the real pipeline: bar not clickable, no tab stop, click and Enter open no window, nothing written, reason text visible, numbers "(31/?)"; typed `max_stamina: 0` likewise with "(31/0)"; Respite keeps 31 in both; an unresolved class WITH an authored `max_stamina: 48` still opens the window and Damage 5 writes 26; a read-only host shows the normal read-only tooltip. Update `[Q14]` and `[Q16]` rows that opened the window on an unresolved class (keep their coverage: with an unresolved class plus authored `max_stamina`, or at modal level).
   - `test/dom/views/stamina-edit-modal-matrix.test.ts` `[Q05]`: same, at window level: max 0 and max -5 show the message, no Damage / Healing / Apply button, the model is untouched.
   - `test/dom/kit/staminaBarPanel.test.ts`: "?" for NaN and Infinity, "0" for 0.
   - Remove the "known bug SC-425" markers; no `test.failing` may remain for it.
   - Prove red first: run the new tests against the unfixed source and report which failed and why.
6. e2e: one shipped scenario in `e2e/specs/stamina-bar/` (a new small vault note, `max_stamina: 0`, `current_stamina: 31`): click the bar, the window shows the message and no Damage button, closing it writes nothing. And one hero scenario with the experimental switch on (pattern: `e2e/specs/authoring/gate-on.e2e.ts`, `dse.setPrefs({}, { experimental: true })`, restore afterwards as that file does): a hero with class `scc.v1:mcdm.heroes.v1/class/no-such-class` and `state.stamina.current: 31`; a real click on the bar opens no window, writes nothing, and the reason line is visible. Follow the id, manifest and census conventions in `e2e/README.md`; list new vault notes there. Do NOT edit `stamina-recoveries.e2e.ts`.
7. `CHANGELOG.md`, top of `## Unreleased`, house format (`- [FIX] **...** (#181).` then `Before:` / `Now:`), about the shipped stamina bar only (D8), plain words for non-technical users. `docs/stamina-bar.md` belongs to #379: do not edit it; put a suggested sentence in the report if the docs need one.

## Gates for this round
tsc (both), lint, `lint:review`, full jest, your new e2e specs plus the whole `stamina-bar` spec group in real Obsidian, `npm run build` hashes. Full lifecycle, e2e, shots, freeze and parity are run by the reviewer. Take two screenshots of the hero sheet's Stamina region in real Obsidian (or the harness if that is not practical): unresolved class, dark theme and light theme, saved in your scratch folder; look at them yourself and describe them in words.

## Commits
Small, coherent, messages in the repo's style (`fix(hero): ... (#181)`, `fix(stamina): ... (#181)`, `test...`). No attribution trailers.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh181/gh181-r1-report.md`, contract in the common brief.
