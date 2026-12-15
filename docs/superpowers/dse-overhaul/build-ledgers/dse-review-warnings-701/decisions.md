# SC-737 decisions ledger — Obsidian's review passed DSE 7.0.1 with warnings

Ticket: **SC-737** (project DSE 7.0.0, related SC-736). Owner: ticket-owner, session
e255a3cd-5cdb-4dc4-83be-b58e80eb1057.
Worktree: `/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701` (branch
`dse-review-warnings-701` in every submodule). Cut from dse develop `1c7300bd` (= main = tag 7.0.1).
Superproject worktree base `589fdafe`.

Baseline at `1c7300bd` (dse-verify CURRENT): tsc and lint clean · `lint:review` 0 errors / 41 warnings ·
jest 15477 passed / 1 skipped (after a shots run) · e2e `1008/1024 ok, 0 failed, 16 known-bug, coverage:
560/560 pairs` · lifecycle 63/64 (G-S112 = SC-719, known) · shots 656 · freeze 280/280 · parity 0 / 0 / 24 ·
main.js `eea54dfe…` · styles.css `cd9f2a2b…`.

Scott's verbatim report (the review output): `scott-report-2026-12-14.md` in this dir.
Prior rulings that still bind: `docs/superpowers/dse-overhaul/build-ledgers/dse-obsidian-review-701/decisions.md`
(SC-736: O1 trash call stays, O5 e2e Node-side warnings stay, F2 previewScrollPin `doc.createElement('style')` stays).

## Scott rulings (verbatim, dated)

None yet on SC-737.

## Dispatcher notes (2026-12-14, relayed facts — not Scott rulings)

> Scott has low energy for text. He has standing approval to go with your recommended approach unless something
> desperately needs him. Anything you ask him must be one or two short lines. Anything that changes how releases are
> built or published, such as artifact attestations, is a release-process change: bring it to Scott as a one-line
> ask, and do not just do it. If a follow-up release (7.0.2) is needed, prepare its commands and notes the SC-736
> way, but run no release step. Report land-ready to the dispatcher with the dse sha.

Standing orders (adapter §9): never create a tag or release on `draw-steel-elements`; never push dse `main`.

## Owner trace (2026-12-14, against the 7.0.1 release asset main.js `eea54dfe…`)

- `require("fs")` ×1 and `eval(` ×1 are **gray-matter** (its `matter.read` and its `javascript` front-matter
  engine). DSE never calls it: steel-compendium-sdk 3.1.0 is CommonJS, DSE imports its root barrel, and the barrel
  re-exports `dist/io/markdown/MarkdownFeatureblockReader.js`, the only gray-matter user. esbuild cannot drop it.
- `new Function` ×3 = js-yaml 3.15 `!!js/function` (gray-matter's own js-yaml, 2 sites) + **ajv** code generation (1).
- `fast-uri` 3.1.3 comes through `ajv` (a runtime dependency, bundled). 3.1.4–3.1.9 exist; ajv's range allows them.
- Clipboard (`src/authoring/compendiumInsert.ts`) and vault enumeration are real features.
- No release workflow exists in `.github/workflows/` (ci.yml = docs deploy, plugin-ci.yml = tests); releases are
  built locally and uploaded with `gh release create` (SC-11 / SC-736 kit).

## Owner decisions (2026-12-14) — Scott may override

- **D1. Fix "Direct Filesystem Access" by keeping gray-matter out of the bundle.** esbuild `alias` maps
  `gray-matter` to a small DSE stub that throws a clear error if ever called. Prove first that no DSE runtime path
  reaches the SDK's markdown readers. Add a build-time guard: the production build fails if `main.js` contains
  `require("fs")`, `require("node:fs")` or `eval(`. Expected main.js: 0 `require("fs")`, 0 `eval(`, 1 `new Function`
  (ajv). Jest keeps resolving the real package (no test change needed).
- **D2. fast-uri:** lockfile-only update to the newest 3.1.x; `npm audit` shows no fast-uri advisory afterwards.
  Other advisories are listed, not chased.
- **D3. CSS duplicate declarations** (11 sites in `styles-source.css`: 433, 437, 10220, 10554, 10560, 10631, 10672,
  10678, 10726, 11088, 11252, 11257 at `1c7300bd`): delete the overridden earlier declaration of each pair. Freeze
  280/280 and parity 0/0/24 must hold. A pair that is not a plain override is reported and left.
- **D4. Left as they are, with reasons:**
  - e2e `node:*` imports, `.obsidian` paths, console logging, bare timers, "await of a non-Promise": Node-side
    WebdriverIO code, never bundled (SC-736 O5).
  - `main.ts` `vault.trash`: SC-653 D2, the folder trash must never delete permanently (SC-736 O1).
  - `prefer-create-el` at `previewScrollPin.ts` (SC-736 F2) and the harness shim (it implements `createEl`).
  - CSS "partially supported by Obsidian 1.11.4" features: Obsidian's Electron Chromium supports them all.
  - CSS `:has` (~60) and `!important` (13): deliberate design selectors; removing them re-opens rendering for a
    heuristic warning.
  - `visual-harness/sc191`, `sc379` CSS: dev-only design history, never shipped.
  - Clipboard, vault enumeration: features. ajv `new Function`: schema compilation (precompiling validators is a
    larger change for a "Recommendation").
- **D5. Artifact attestations: ask Scott** (release-process change). Recommended form: a workflow that runs when a
  release is published, rebuilds main.js and styles.css from the tag, checks they match the uploaded assets, and
  attests them. His release steps stay the same.
- **D6. 7.0.2 prep rides on this branch:** version 7.0.2 in `manifest.json`, `package.json`, `package-lock.json`,
  `versions.json` (`"7.0.2": "1.13.0"`); dse `CHANGELOG.md` bare `## 7.0.2`; workspace `CHANGELOG.md` bullet under
  `## Unreleased`. Release notes and the commands script are owner-written into this ledger dir. No agent runs a
  release step.

## Rounds

- Ticket SC-737 filed 2026-12-14 (owner). Comment `sc737-comment-r0-ask.md` posted: D5 attestation ask (yes/no) +
  plan. Ticket → In Progress + Needs Review.
- r1 — implementer (Sonnet): D1, D2, D3, D6. Brief `sc737-brief-r1-impl.md`, report `sc737-r1-impl-report.md`.
- r1 done (implementer, Sonnet): DONE_WITH_CONCERNS. Plugin HEAD `530cd7b5` (D1 `dc791253`, D2 `3cfb8d6f`, D6
  `530cd7b5`); superproject worktree `21936894` (CHANGELOG). main.js `53d6b11f…` (was `eea54dfe…`): `require("fs")`
  1→0, `eval(` 1→0, `new Function` 3→1, `esprima` 2→0; styles.css unchanged `cd9f2a2b…`. tsc/lint clean, lint:review
  0/41, jest 15481/1 (+4 guard tests), shots 656, freeze 280/280, parity 0/0/24. fast-uri 3.1.9 (hand-edited lock,
  3 fields). D3 NOT done: all 12 pairs (review lists 12, not 11) are static-then-`color-mix` fallbacks required by
  `test/unit/build/cssSupportFloor.test.ts`.

## Owner rulings on r1 (2026-12-14)

- **D3 → DROP.** ~~D3. CSS duplicate declarations … delete the overridden earlier declaration~~ superseded: the 12
  pairs are deliberate static fallbacks before `color-mix()`, enforced by the house CSS support-floor test. They are
  not accidental duplicates; the review's rule does not model the fallback. styles.css stays byte-identical to 7.0.1.
  Added to the D4 "left as is" list.
- Release notes: the "duplicate style rules are removed" line is deleted (owner edit).
- r1 follow-up 3 (68 remaining `npm audit` items, dev/test tooling, none bundled): DROP — the review reported only
  fast-uri, which was the one bundled.
- r2 — independent reviewer (Opus), brief `sc737-brief-r2-review.md` (D3 item replaced by: confirm styles.css
  unchanged), incl. full lifecycle + full e2e on `530cd7b5`.
- r2 dispatched (reviewer, Opus). Release kit drafted: `sc737-release-commands-7.0.2.sh` (SHA + main.js hash to fill
  after r2 / landing), `sc737-release-notes-7.0.2.md`. Ticket description patched (D3 → keep). The r0 comment said
  "11 duplicate CSS declarations: removed" — correct it in the land-ready comment.
- r2 done (reviewer, Opus): LAND-READY at `530cd7b5`; 0 BLOCKER / 0 HIGH / 0 MEDIUM / 1 LOW / 4 INFO. Full lifecycle
  63/64 (G-S112 = SC-719 only), full e2e `1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`, jest
  15481/1, shots 656, freeze 280/280, parity 0/0/24, lint:review 0/41. main.js `53d6b11f…` reproduced from a clean
  clone; styles.css `cd9f2a2b…` = 7.0.1. Report `sc737-r2-review-report.md`.

## Owner rulings on r2 findings (2026-12-14)

- **LOW-1** (guard misses `require("fs/promises")`, `node:fs/promises`, `original-fs`; `scripts/check-no-fs-eval.mjs:25`):
  FOLD — widen the pattern to `(?:(?:node:)?fs(?:\/promises)?|original-fs)` and add those test cases. main.js must
  stay `53d6b11f…`; lifecycle and e2e carry from `530cd7b5`.
- **INFO-1..4:** DROP (INFO-1 is D4; INFO-2 is covered by the stub's own error; INFO-3 cosmetic; INFO-4 confirms r1).
- r3 — implementer resume (r1 author): LOW-1. Scoped re-review of the delta by the r2 reviewer.
- r3 done (implementer): plugin HEAD `bd07269a` (one commit on `530cd7b5`, LOW-1). main.js `53d6b11f…` and styles.css
  unchanged; tsc/lint clean, lint:review 0/41, jest 15482/1 (+1); widened guard fails a build for each new form.
- r4 — scoped re-review of `530cd7b5..bd07269a` by the r2 reviewer.
- r4 done (reviewer): LAND-READY at `bd07269a`; 0 findings. Guard matrix 22/22; break probe rc 1; jest 15482/1;
  lint/tsc clean; lint:review 0/41; main.js `53d6b11f…`, styles.css `cd9f2a2b…` unchanged.
- **LAND-READY (2026-12-14):** dse `bd07269a58000a15063c12a0cee1e7db45b98297` on develop `1c7300bd` (fast-forward,
  4 commits), superproject worktree `21936894` (CHANGELOG), submodule pointer unstaged. Landing gates: full e2e
  `1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs` and full lifecycle 63/64 (G-S112 = SC-719) at
  `530cd7b5` (main.js identical to `bd07269a`). Release kit filled (SHA, main.js hash). Land-ready comment posted with
  two asks (release 7.0.2; attestations).
- **LANDED (dispatcher, 2026-12-14):** dse develop `bd07269a` (fast-forward from `1c7300bd`, no rebase), workspace
  merge `bd87deb0` (CHANGELOG auto-merged beside steel-etl #22). Bookkeeping: dse-verify CURRENT `bd07269a`; ledger
  copied to `docs/superpowers/dse-overhaul/build-ledgers/dse-review-warnings-701/`. Worktree removed. dse main still
  `1c7300bd`. Release kit SHA= correct. Dispatcher watching Plugin CI on `bd07269a` and has put both asks (release
  7.0.2? attestations?) to Scott. Ticket stays In Progress + Needs Review until he answers.
- **RELEASED (dispatcher, 2026-12-15)** on Scott's "…pull in what makes sense, then release 7.0.2": GitHub release
  7.0.2 (Latest), tag at `59292597` = `bd07269a` + nine community PRs (SC-738) + a docs commit; dse main `59292597`.
  Scott did not answer the attestation ask; dispatcher treats it as "not now".
- **D5 → Backlog SC-743** (owner, 2026-12-15): release attestations, needs Scott's yes before work starts.
- Close-out (2026-12-15): closing comment `sc737-comment-close.md` posted; SC-737 → Done, Needs Review removed.
  Workspace CHANGELOG left to SC-738's owner (dating it). The tracked copy in `build-ledgers/dse-review-warnings-701/`
  predates the LANDED/RELEASED/close-out entries — re-copy at the next bookkeeping pass.
