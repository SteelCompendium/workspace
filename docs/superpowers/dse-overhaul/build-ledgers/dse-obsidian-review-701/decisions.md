# SC-736 decisions ledger — Obsidian's automated review rejected DSE 7.0.0

Ticket: **SC-736** (project DSE 7.0.0, related SC-11). Owner: ticket-owner (Opus 5.5),
session e255a3cd-5cdb-4dc4-83be-b58e80eb1057.
Worktree: `/home/scott/code/steelCompendium/worktrees/dse-obsidian-review-701` (branch
`dse-obsidian-review-701` in every submodule). Cut from dse develop `2822d4ab` (= main = tag 7.0.0).

Baseline at `2822d4ab` (dse-verify CURRENT): tsc (incl. `tsc -p e2e`) and lint clean · jest 15471 passed /
1 skipped (after a shots run) · e2e `1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs` ·
lifecycle 63/64 (G-S112 = SC-719, known) · shots 656 · freeze 280/280 · parity 0 / 0 / 24.

Scott's verbatim report (the review output): `scott-report-2026-12-13.md` in this dir.

## Scott rulings (verbatim, dated)

None yet on SC-736.

## Dispatcher notes (2026-12-13, relayed facts — not Scott rulings)

> Scott has low energy for text, so keep anything for him to one or two lines. Fix what the review blocks on, and
> use your judgment on the warnings. A follow-up release (likely 7.0.1) needs Scott's explicit in-session go:
> prepare the release commands and notes the SC-11 way (see
> `docs/superpowers/dse-overhaul/build-ledgers/sc11-release-7-0-0/`), but run no release step. Report land-ready
> to the dispatcher with the dse sha.

Standing orders (adapter §9): never create a tag or release on `draw-steel-elements`; never push dse `main`.

## Owner decisions (2026-12-13) — Scott may override

- **O1. The 5 blocking errors are fixed in code, never with a disable comment.**
  - `main.ts:889` — keep `this.app.vault.trash(root, false)` (SC-653 D2: the folder trash must never delete
    permanently; `fileManager.trashFile` follows the "Deleted files" option and can be `vault.delete`). Remove only
    the `eslint-disable-next-line` line; keep the explanation as a plain comment. `prefer-file-manager-trash-file`
    is `"warn"` in eslint-plugin-obsidianmd 0.3.0 `recommended`, so this becomes one non-blocking warning.
  - `src/authoring/CompendiumSearchModal.ts:33` — `instanceof TFile`/`TFolder` narrowing instead of a cast.
  - `src/data/CompendiumSyncService.ts:268, :471` — window timers (`window.setTimeout` / `activeWindow.setTimeout`,
    whichever the rule accepts) with the matching clear call; no behavior change.
  - `src/utils/ReferenceResolver.ts:66` — a real type (or `unknown` + narrowing) instead of `any`.
  - `visual-harness/shim/obsidian.ts:42` — no `innerHTML`/`outerHTML` write; harness output byte-identical.
- **O2. Guard against a repeat.** Remove every remaining disable comment, anywhere in the repo, for an `obsidianmd/*`
  rule or `@typescript-eslint/no-explicit-any`. Make `npm run lint` fail on such a disable and on an undescribed
  directive (`@eslint-community/eslint-plugin-eslint-comments`: `no-restricted-disable`, `require-description`).
  Add `npm run lint:review`: a mirror of the review (obsidianmd `recommended` + typescript-eslint
  `recommendedTypeChecked`, the eslint-comments rules, over `src`, `main.ts`, `e2e`, `visual-harness`,
  `jest.config.ts`) that ignores the repo's own per-dir rule offs. Target: **0 errors**. Not a CI gate.
- **O3. Warnings in shipped code (`src/`, `main.ts`) are all fixed**: `prefer-create-el` (16 sites), both kinds of
  unnecessary assertion, the undescribed directive at `src/prefs/fontStacks.ts:56`. Behavior and DOM identical
  (freeze 280/280). The only `src`/`main.ts` warning left is the O1 trash call.
- **O4. Dependencies.** `builtin-modules` → `builtinModules` from `node:module` in `esbuild.config.mjs`; drop the
  dep; confirm the bundle's externals are unchanged. `js-yaml`: remove if nothing imports it; if only tests/tools
  use it, switch them to `yaml` (already a dependency) when trivial; otherwise report and leave.
- **O5. Test-tooling warnings: fix the cheap behavior-neutral ones, leave Node-side false positives.**
  Fix: `jest.config.ts` (any, assertions); `visual-harness/` (any, assertions, bare `setTimeout` /
  `requestAnimationFrame` → `window.*`, `document.createElement` → `createEl` where the harness has it — shots 656
  and freeze 280/280 must hold); e2e "await of a non-Promise" sites that are genuinely non-thenable.
  Leave (the e2e driver is Node code run by WebdriverIO, never bundled into the plugin): `node:*` imports in
  `e2e/`, `.obsidian` paths in `e2e/` (host-side paths of the throwaway test vault), console logging in `e2e/`,
  bare timers in Node-side `e2e/` code, and the shim's own `document.createElement` (it implements `createEl`).
- **O6. Release prep for 7.0.1 rides on this branch:** version 7.0.1 in `manifest.json`, `package.json`,
  `package-lock.json`, `versions.json` (`"7.0.1": "1.13.0"`), plus the changelog entries (dse `CHANGELOG.md` if it
  has one, bare `## 7.0.1` heading like 7.0.0; workspace `CHANGELOG.md` under `## Unreleased`). Release notes and the
  commands script are owner-written into this ledger dir; no agent runs a release step.

## Rounds

- r1 — implementer (Sonnet): O1–O6. Report `sc736-r1-impl-report.md`.
- r1 result (implementer, Sonnet): DONE_WITH_CONCERNS. Plugin HEAD `2712e512` (commits 4b5fc68f, b3a6d0ad, e45f97ca,
  9551d0db, 2712e512); superproject worktree `b3420614` (CHANGELOG only). All gates at expected numbers; jest
  15477/1 (+6 new `reviewLintGuards` tests); `lint:review` 0 errors / 105 warnings (before: 6 / 159). js-yaml was
  replaced by `yaml` in e2e (`e2e/driver/loadYaml.ts`, keeps js-yaml's `undefined` for empty input).

## Owner rulings on r1 follow-ups (2026-12-13)

- **F1** trash rule set `off` for `main.ts` in `eslint.config.mjs` (config entry with the SC-653 reason): ACCEPTED.
- **F2** `previewScrollPin.ts` global `createEl('style')`: REJECTED — it dodges `no-forbidden-elements` by pattern
  rather than meeting it; a human reviewer would read it as gaming the linter. Revert to the 7.0.0 form
  (`doc.createElement('style')`, a known `prefer-create-el` warning) — unless eslint-plugin-obsidianmd 0.6.0
  (F3) makes that form an error too; then stop and report (NEEDS_CONTEXT) with the options.
- **F3** the review likely runs eslint-plugin-obsidianmd 0.6.0: FOLD. Bump the dev dependency to 0.6.0 for both
  `npm run lint` and `lint:review`. Any new 0.6.0 *error* in `src/`/`main.ts`/`visual-harness/`/`e2e/` is fixed in
  code (same O1 rules: no disable comments). New 0.6.0 warnings in `src/`/`main.ts` are fixed when behavior-neutral;
  list the rest. Test-tooling false positives stay per O5.
- **F4** `CompendiumSearchModal` union + type guard: ACCEPTED.
- **F5** delete legacy `.eslintignore` (ignores already live in `eslint.config.mjs`): FOLD.
- **F6** dse-verify skill (`lint:review` row, CURRENT numbers): not a worker task — goes to the dispatcher with the
  land-ready report (workspace bookkeeping in the main checkout).
- **F7** `test/setup/node-window.ts` note: DROP (informational; jest green, the one `typeof window` branch is dom-tested).
- **F8** mirror-only e2e `no-unsafe-*` and harness `prefer-active-doc` warnings: DROP (not in the review's output).
- r2 — implementer resume: F2, F3, F5. Report `sc736-r2-impl-report.md`.
- r2 partial (implementer): F2 + F5 committed `8a8c543d` (`previewScrollPin.ts` identical to `2822d4ab`; 0.6.0 flags
  neither `doc.createElement('style')` nor `no-forbidden-elements` on it). F3 stopped: under 0.6.0 the repo's own
  `obsidianmd/ui/sentence-case: error` override now checks `createSpan`/`createDiv` `text:` and fails on 18
  deliberate strings (hint texts, game terms). `lint:review` under 0.6.0: 0 errors, 41 warnings.
- **F3a (owner, 2026-12-13): option A.** Drop the repo's `sentence-case` override and take 0.6.0 `recommended`'s
  default (`off`). The review printed no sentence-case finding; changing 18 user-visible strings (and ~90
  test/docs references) in a lint-only patch release is out of scope. Rejected: B (visible text change), C (tuning the
  rule to the strings), D (lint no longer clean).
- r2 gates: implementer runs tsc / lint / lint:review / jest / build / shots+freeze / parity. The full lifecycle and
  full e2e on the final sha go to the r3 reviewer (independent run; adapter §4 requires both to land).
- r2 done (implementer): plugin HEAD `e0fbe811` (F2+F5 `8a8c543d`, F3+F3a `e0fbe811`); superproject `b3420614`.
  tsc/lint clean; lint:review 0 errors / 41 warnings (0.6.0); jest 15477/1; shots 656; freeze 280/280; parity
  0/0/24; main.js `eea54dfe…`, styles.css `cd9f2a2b…` (= 7.0.0).
- r3 — independent reviewer (Opus), brief `sc736-brief-r3-review.md`, incl. full lifecycle + full e2e on `e0fbe811`.
- **O7 (owner, 2026-12-13): no docs-screenshot refresh for 7.0.1.** The SC-11/SC-142 rule ("the release ships with a
  fresh screenshot set") was met by 7.0.0 the same day; 7.0.1 changes no rendering (freeze 280/280, styles.css
  byte-identical). Scott may override. Release kit: `sc736-release-notes-7.0.1.md`, `sc736-release-commands-7.0.1.sh`
  (sha + main.js hash filled in after landing; release first, then main — SC-11 step order).
- r3 done (reviewer, Opus): LAND-READY at `e0fbe811`; 0 BLOCKER / 0 HIGH / 1 MEDIUM / 4 LOW / 6 INFO. Full lifecycle
  63/64 (G-S112 only), full e2e `1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`, all other gates at
  expected. Report `sc736-r3-review-report.md`.

## Owner rulings on r3 findings (2026-12-14)

- **M1** (guard covers 2 rule names, 0.6.0 restricts 11; mirror downgrades restricted-disable to a warning): FOLD.
- **L1** (`loadYaml` returns `undefined` for comment/whitespace-only input; docstring wrong): FOLD — `undefined` only
  for `text === ''`, fix the docstring.
- **L2** (createEl nodes made in the main window's document): DROP — adopted on insert, renders the same, no
  `instanceof HTML*` checks in `src`; changing it now would re-open the rendering gates for no visible gain.
- **L3** (stray blank line in workspace CHANGELOG Unreleased list): FOLD.
- **L4** (HTML-string writes in `test/**`, `visual-harness/sc191`, `sc379`): DROP — 7.0.0 shipped them and the review
  flagged none; out of the review's scope.
- **INFO 2** legacy tracked `.eslintrc`: FOLD (delete; ESLint 9 flat config ignores it). **INFO 3** stale header
  comment in `eslint.review.config.mjs`: FOLD. **INFO 1/4/5/6**: DROP (informational / cosmetic).
- r4 — implementer resume (author of r1/r2): M1, L1, L3, INFO 2, INFO 3. Scoped re-review of the delta by the r3
  reviewer (did not author).
- r4 done (implementer): plugin HEAD `8a2771d6` (one commit on `e0fbe811`), superproject `221e04e6`. main.js unchanged
  (`eea54dfe…`). lint/tsc clean; lint:review 0 errors / 41 warnings; jest 15477/1 (−2 `.eslintrc` text tests in
  plugin-wiring, +1 loadYaml, +1 guard); e2e subsets reaching loadYaml 770 ok / 0 failed / 7 known-bug.
- r5 — scoped re-review of `e0fbe811..8a2771d6` by the r3 reviewer, plus a FULL e2e on `8a2771d6` (the e2e driver
  changed; adapter §4 requires a full e2e for the landing sha). Lifecycle carries from `e0fbe811` (no src/main.js change).
- r5 done (reviewer): LAND-READY at `8a2771d6`. Full e2e `1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560
  pairs` (first run). jest 15477/1, lint/tsc clean, lint:review 0/41, main.js `eea54dfe…`. 2 new INFO.
- **r5 INFO 1** (guard test misses a blanket `eslint-disable-next-line -- reason`; lint and lint:review catch it):
  DROP — covered by both lint runs; not a regression.
- **r5 INFO 2** (`.repo-docs/conventions.md:15-19` "Key rules" still describe the deleted `.eslintrc`): FOLD — a
  docs-only commit. The e2e and lifecycle runs carry from `8a2771d6`: the delta is one markdown file outside the build
  (main.js must stay `eea54dfe…`); jest + lint re-run. The r5 reviewer checks the docs diff.
- r6 done: plugin `1c7300bd` (docs-only, `.repo-docs/conventions.md`); jest 15477/1, lint clean, main.js `eea54dfe…`.
  Reviewer check: CORRECT, one file, every statement matches the configs. Nit (e2e `.mjs` files get JS recommended):
  DROP — accurate enough, cosmetic.
- **LAND-READY (2026-12-14):** dse `1c7300bdfa90b2a6eaa716c6100046aa143fdfd2` on develop `2822d4ab` (fast-forward),
  superproject worktree `221e04e6` (CHANGELOG), submodule pointer unstaged. Landing gates: full e2e `1008/1024 ok,
  0 failed, 16 known-bug, coverage: 560/560 pairs` at `8a2771d6` (delta to `1c7300bd` is one markdown file); full
  lifecycle 63/64 (G-S112 = SC-719) at `e0fbe811` (same main.js). Release kit filled with this sha + main.js hash.
- **LANDED (dispatcher, 2026-12-14):** dse develop `1c7300bd` (fast-forward, no rebase), workspace merge `ca6fd6b3`,
  bookkeeping `d5b27fa9` (dse-verify CURRENT + lint:review row; ledger copied to build-ledgers/dse-obsidian-review-701/).
  Worktree removed. dse main still `2822d4ab`. Commands file SHA= still correct. Ticket stays open (In Progress +
  Needs Review) until 7.0.1 is out; Scott's go is collected by the dispatcher.
- **RELEASED (dispatcher, 2026-12-14T13:40:29Z) on Scott's verbatim "go ahead and release 7.0.1":** GitHub release
  7.0.1 (Latest), tag at `1c7300bd`, assets cmp-identical to the clean build; dse main = develop = `1c7300bd`.
- Step 6 (owner research, 2026-12-14): Obsidian staff on the forum — "the automated process will only rescan
  automatically if it finds a new release" and "You can manually request a new scan for a new release with the
  'Check for new releases' button" (needs a community-site account). At 2026-12-14 the plugin page
  (community.obsidian.md/plugins/draw-steel-elements) still shows current version 7.0.0, Review "Risks".
  Sources: https://forum.obsidian.md/t/score-card-review-update-interval/114714
- Close-out: workspace CHANGELOG dated (`## 2026-12-14 — DSE plugin 7.0.1 released`) in worktree `sc736-changelog`
  (chore). SC-736 → Done with a 2-line closing comment.
- Close-out done (2026-12-14): workspace CHANGELOG dated in worktree `sc736-changelog`, commit `217fa407` (superproject
  only; 7.0.1 bullet moved from Unreleased to `## 2026-12-14 — DSE plugin 7.0.1 released (draw-steel-elements
  1c7300bd)`). Owner-reviewed (docs-only, 2 hunks). SC-736 → Done, Needs Review removed, closing comment posted.
