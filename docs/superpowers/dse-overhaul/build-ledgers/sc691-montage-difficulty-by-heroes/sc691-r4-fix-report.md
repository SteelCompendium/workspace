# SC-691 R4 fix report

- STATUS: DONE. No push. Plugin head `c4e67a05` on `origin/develop` `48b4c2c5` (not moved). Superproject head `ab81ddeb` on `origin/main` `102fc581` (changelog commit only; `v2` and `steelCompendium.github.io` already at the pinned shas, nothing to fast-forward; the `draw-steel-elements` pointer is not staged).
- Gates on `c4e67a05`: tsc (incl. `tsc -p e2e`) and lint clean; jest 15171 passed / 1 skipped (baseline 15144 / 1; +27 = round 2's +19 and R4's +8); mkdocs build --strict 0 warnings, docs jest (`test/unit/docs`) 26/26.
- Lifecycle 63/64: parts 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 2/3. G-S112 is the only red (SC-719). G-S59 and G-S97 green (demo-vault folders aside for the run).
- e2e, one uninterrupted full run under the lock: `OBSIDIAN-E2E done: 965/984 ok, 0 failed, 19 known-bug, coverage: 549/549 pairs` (baseline 950/970; +14 = MONT-S08..S21; pairs 540 -> 549). Lock waited 37 min (`sc691-gate-e2e.lock.txt`; the lifecycle acquisitions waited 48 and 27 min), held 08:54:01Z to 09:02:54Z, load average 0.2 at start.
- shots 636, 0 changed (sha256 of all 636 non-Obsidian files identical to a clean `545a4804` build); freeze 280/280 `OK`; parity 0 gaps / 0 undeclared / 24 declared.
- Mutations: M8 red (jest, 1 failed), M11 red (MONT-S10), M14 red (MONT-S10), plus the focus mutation red (MONT-S19 and S21).
- Evidence (real Obsidian): `sc691-r4-obsidian-limits-open-3heroes-dark.png`, `...-light.png`, `sc691-r4-obsidian-limits-hard-pressed-dark.png` (paths below).

## Findings, one line each

- **MEDIUM-1** (commits `8887791b`, `923b6195`): `DseModal` gets `protected initialFocus(): HTMLElement | null` (default = the first-focusable query it used before, so no other window changes); `MontageSetLimitsModal` returns the Success limit field; null or an element that is not inside the window falls back to the default. jest: 4 new cases in `test/dom/kit/managedModal.test.ts` (default, override honoured, null, stray and detached element). MONT-S19 now: opens in Success limit; Tab goes Failure limit, Cancel, Save; Shift+Tab from Success goes Hard, Moderate, Easy (measured in real Obsidian). New MONT-S21: after a mouse open (click in the note text, hover, click Set limits…) focus is in Success limit, no Difficulty button matches `:focus-visible`, a stray Enter writes nothing and leaves 4 / 3. No `.repo-docs` page describes initial focus, so no kit doc to extend.
- **LOW-1** (`923b6195`): MONT-S10 asserts in real Obsidian that the pressed button's check is `visible` and the others' `hidden`, and the pressed name's weight is at least 600 and heavier than the others'. M11 (check never hidden) fails it on `["easy","hidden"] vs "visible"`; M14 (name not bold) fails it on `>= 600, received 400`.
- **LOW-2** (`8887791b`): new `savedLimit()` in `model.ts` is the one truncate-and-floor; `setMontageLimits` and the window's check both use it. jest pins `2.5` (Easy pressed on a 2-hero board, Save writes 2 / 2), `3.9` (Moderate), `-3`, empty and `1e3` (none).
- **LOW-3** (`8887791b`): jest case with a roster item that has no name (`- player: Sam`) between two named heroes: the board draws 2 rows and the buttons and line say two heroes. M8 (count the raw `participants` list) fails it (1 failed of 14).
- **INFO-6a** (`8887791b`): the Difficulty group has `aria-describedby` pointing at the hint line (`dse-mt-limits-hint-<n>`, a counter, unique per window); jest checks the id resolves to the line and differs between two windows.
- **INFO-6b** (`c4e67a05`): `gm-trackers.md` says that with one hero Easy and Moderate are the same numbers, so both show the check.
- **INFO-7** (`c4e67a05`, plus the rebased `659ef7e2` which is now the plugin CHANGELOG bullet only): develop's `docs/gm-trackers.md` taken whole on the conflict; the passage re-homed in "The montage menu" (a paragraph block after the table, same style as the Reset progress paragraph), the menu table row for Set limits… names the buttons, and the "3. Rounds and limits" paragraph points to it. The "doesn't know the difficulty" entry is now "**The tracker doesn't store a difficulty.**": nothing in the note records Easy, Moderate or Hard and nothing else is worked out from it; Set limits… can fill the limits for a difficulty once, when you press its button. `known-limitations.md` mirrors it. "A window closes if the note changes elsewhere" untouched. Neither changelog says where focus lands, so both bullets stay as they were.

## Commits new since `7d49e5aa` (after the rebase)

Range to review: `48b4c2c5..c4e67a05` is the whole ticket; the R4 delta is the three commits `8887791b`, `923b6195`, `c4e67a05`. The four older commits are rebased copies: `e1792b4a`, `1c9a15ce`, `4877e48b` are `=` per `git range-diff`; `659ef7e2` is the old docs commit with `docs/gm-trackers.md` dropped (conflict resolved by taking develop's file) so it carries the plugin CHANGELOG bullet only. Range-diff output: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r4-fix/sc691-range-diff.txt`. Superproject: `ab81ddeb` (the old changelog commit rebased onto `102fc581`).

## Files changed in R4

`src/framework/kit/managedModal.ts`, `src/elements/montage/ConfigModals.ts`, `src/elements/montage/model.ts`, `e2e/specs/montage/limits-difficulty.e2e.ts` (S10, S19 changed; S21 new), `e2e/manifest/montage-limits-modal.ts` (comment), `test/dom/kit/managedModal.test.ts`, `test/dom/elements/montage-limits-difficulty.test.ts`, `docs/gm-trackers.md`, `docs/known-limitations.md`. No CSS change, so shots did not move.

## Mutation runs (worktree files restored after each, `git status` clean; never committed)

- M8 `view.ts` count = raw `participants.length`: jest `Tests: 1 failed, 13 passed, 14 total` (`sc691-gate-mutM8.log`).
- M11 check never hidden: `MONT-S10 FAIL ... "easy","hidden" expected, "visible" received` (`sc691-gate-muteM11.log`).
- M14 pressed name weight 400: `MONT-S10 FAIL ... Expected >= 600, Received 400` (`sc691-gate-muteM14.log`).
- MF `initialFocus()` returns null: `MONT-S19` and `MONT-S21` fail ("expected montage.limits.success, received montage.limits.difficulty.easy") (`sc691-gate-muteMF.log`).
- Script: `sc691r4-mutate.py` in the scratch folder.

## Docs build

`mkdocs build --strict -f mkdocs.yml -d <scratch>` with the workspace venv: rc 0, 0 `WARNING` lines (only the roamlinks plugin's own deprecation INFO). `sc691-mkdocs.log`. Docs examples jest: `test/unit/docs` 26 passed.

## Notes

- SC-725 handling: `demo-vault/DS Compendium` and `demo-vault/Harness` were moved to `.../sc691-r4-fix/demo-vault-aside/` (record in `demo-vault-aside.record`) before lifecycle and moved back right after it; both are in place now. The lifecycle parts ran under the host lock (part 1 on its own acquisition, parts 2 to 7 on a second one), the full e2e on a third. Lock wait times: `sc691-gate-lc1.lock.txt`, `sc691-gate-lcrest.lock.txt`, `sc691-gate-e2e.lock.txt`.
- Evidence rendering: real Obsidian on a private Xvfb through a one-off copy of the camera (removed afterwards), 3-hero board with stored limits 4 / 2; the Hard shot uses a real CDP mouse click so focus moves as it does for a Director. In the open shots the caret and ring are in Success limit only; Moderate carries the check, no ring on any button. `appearance.json` restored.
- `git status --short` of the main checkout shows only ` m draw-steel-elements` (Scott's live vault dirt, as before); the plugin worktree is clean.

## Drive-by fixes:

None.

## Follow-ups:

None new. (SC-726, SC-723, SC-724, SC-725, SC-719 remain as ruled; the lock queue made the gates take about 3 h of wall time, about 1 h 50 min of that waiting for the lock.)

## Paths

- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-r4-fix-report.md`
- Evidence: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/evidence/sc691-r4-obsidian-limits-open-3heroes-dark.png`, `.../sc691-r4-obsidian-limits-open-3heroes-light.png`, `.../sc691-r4-obsidian-limits-hard-pressed-dark.png`
- Logs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r4-fix/` (`sc691-gate-tsc.log`, `-lint`, `-jest`, `-shots`, `-lc1` to `-lc7`, `-e2e`, `-parity`, `sc691-freeze.log`, `sc691-head.sha`, `sc691-mkdocs.log`, `sc691-gate-mut*.log`, `sc691-evidence.log`, each with `.rc` and `.lock.txt` where it applies).
