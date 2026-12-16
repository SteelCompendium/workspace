# SC-744 decisions ledger

Ticket: SC-744 — DSE: contributor setup in the repo (CONTRIBUTING + PR template, lint:review in CI, verify docs).
Worktree: `/home/scott/code/steelCompendium/worktrees/sc744-contributor-setup` (branch `sc744-contributor-setup` in every submodule).
Owner: Fable ticket-owner. Landing: dispatcher.

## Scott's rulings (verbatim, dated)

- **2026-12-15** (relayed by dispatcher; also recorded in the ticket description as "Scott said to go ahead with all three parts (2026-12-15)"):
  > "Go ahead with your recommendations"
  Scope: all three parts of SC-744 are approved. Do not ask per part.

## Ticket scope (from the SC-744 description, verbatim)

1. **CONTRIBUTING.md and a PR template.** GitHub's default branch is `main`, which holds released code only, so a fork's PR targets `main` unless the contributor changes it. #309 was opened that way. The doc should cover:
   * target `develop`, one commit per PR, linked to its issue
   * don't edit `CHANGELOG.md`: maintainers add entries at release
   * the checks to run before opening a PR: `tsc`, `lint`, `lint:review`, `jest`, `e2e`
2. **Run** `npm run lint:review` **in Plugin CI.** It mirrors Obsidian's automated review, the review that rejected 7.0.0. Plugin CI runs `tsc`, `lint`, `jest`, the build, parity and e2e, but not `lint:review`.
3. **Copy the contributor-relevant parts of the workspace** `dse-verify` **skill into the plugin's own docs.** These are the battery commands and what passing looks like, the stale `main.js` that breaks jest, the exit-code trap, and jest timeouts under load. Freeze, parity, camera, landing and workspace paths stay in the skill.

Out of scope: Scott's working preferences, the land-stack, linear-flow and orchestration skills, user hooks and plugins, and the third-party Obsidian skill (`lint:review` already enforces its rules).

Agent notes from the ticket: keep the default branch on `main`; README "Build"/Release sections may need a pointer to CONTRIBUTING (releases stay Scott-only); the dse `AGENTS.md` should point at CONTRIBUTING.

## Owner decisions (under Scott's "Go ahead with your recommendations")

- **D1 (2026-12-15) Base sha.** Dispatcher said branch from develop `59292597` and verify it is still the tip. It is not: origin/develop is `036f6fe0` (two community-PR commits #311, #312 landed on top; `59292597` is an ancestor). Decision: fast-forward the worktree's dse branch to `036f6fe0` before any edit.
- **D2 (2026-12-15) lint:review CI policy: fail on errors only.** No `--max-warnings` ratchet. Reasons: Obsidian's review rejected 7.0.0 on errors and passed 7.0.1 with warnings; a warning-count ratchet would fail contributor PRs on count drift unrelated to their change and force bump commits. The warning count stays visible in the CI log.
- **D3 (2026-12-15) Where things go.**
  - `CONTRIBUTING.md` at the dse repo root (GitHub links it from the PR and issue forms).
  - PR template at `.github/pull_request_template.md`.
  - Contributor copy of the battery + footguns goes into `.repo-docs/development.md` / `.repo-docs/troubleshooting.md` (the repo's existing contributor docs), NOT under `docs/` (that is the published user site).
  - `.repo-docs/ci-cd.md` documents the new CI step.
  - dse `AGENTS.md` and `README.md` point at `CONTRIBUTING.md`. Releases stay Scott-only (README says so).
  - Workspace `dse-verify` skill (in the WORKTREE superproject): step 2b changes from "Not a CI gate" to a CI gate (errors only, SC-744), and a one-line note that the contributor copy lives in dse `.repo-docs/` and must be kept in step when commands change.
  - No CHANGELOG entry (workspace or dse): contributor infra, not user-facing.
- **D4 (2026-12-15) Gates.** No runtime code changes, but the adapter makes lifecycle + e2e required for every dse change; run the full contributor battery (tsc, lint, lint:review, jest, lifecycle, e2e). Shots/freeze/parity not required (no CSS/TS/render change). The CI YAML is checked locally (YAML parse + actionlint if available); the live CI check happens on the first develop push after landing.

## Round log

- **Impl r1 (2026-12-15)**: DONE. dse HEAD `9987b824` (0e4c22c8, 9d569b8f, b575a014, b30f7ec6, 9987b824 on 036f6fe0); superproject `4cd71524`. tsc 0; lint 0 err / 1 warn; lint:review 0 err / 42 warn (error probe exit 1); jest 15547 passed / 2 skipped / 0 failed; lifecycle 63/64 (G-S112 = SC-719); e2e 1015/1029 ok, 0 failed, 14 known-bug, 564/564. Report: `sc744-impl-r1-report.md`.
- **Follow-up rulings (owner, 2026-12-15)**:
  - Drive-by `eslint.review.config.mjs` header comment ("NOT a CI gate" -> CI gate): KEEP (it would be wrong otherwise).
  - `hardcoded-config-path` lint warning at `src/model/CompendiumDestination.ts:85`: DROP — it fires on the word `.obsidian` inside user-facing Notice text (#311), not a config path; a warning, not an error.
  - Stale `.repo-docs/index.md` / `project.md` / `architecture.md` (Vue 3 era): FILED **SC-745** (Backlog, related to SC-744). Out of scope for SC-744 fix rounds.
  - dse-verify step 2b warning count (says 41 at `1c7300bd`): FOLD into the fix round — update to 42 at `036f6fe0`. The other stale expected-number blocks in dse-verify (e2e "today" line etc.): DROP for this ticket — numbers are re-baselined by landings, not by SC-744.
  - Two small doc-fix commits (b30f7ec6, 9987b824): leave as-is or squash in the fix round; not required.
- **Review r1**: dispatched (reviewer, Opus). Brief `sc744-brief-review-r1.md`; report `sc744-review-r1-report.md`.
- **Review r1 (2026-12-15)**: FIX FIRST. 0 BLOCKER / 0 HIGH / 4 MEDIUM / 9 LOW / 8 INFO. Report `sc744-review-r1-report.md`.
- **Review r1 rulings (owner, 2026-12-15)**:
  - M1-M4: FIX. My own read found M3 independently (package.json ban must be version fields only).
  - L1 (GitHub base-change steps; add compare-page base + `gh pr edit --base develop`), L2 (push commands), L3, L4, L5 (CI comment "whole repo" -> name what it covers; ci-cd.md drop the bare "Added in SC-744."), L6 (`npm i` -> `npm ci` in README:163 and `.repo-docs/index.md:23` only — the rest of index.md stays SC-745), L8, L9 (~1 GB locally): FOLD into fix round.
  - L7: FOLD — CONTRIBUTING asks contributors not to add new `lint:review` warnings in `src/` or `main.ts` (a request, not a CI rule; D2 errors-only CI stands).
  - I1: FOLD — rebase onto current origin/develop (`052e838a` at ruling time: #309, #310, changelog, 7.0.3 prep). Develop is moving for the 7.0.3 release; record the sha used.
  - I3: FOLD — dse-verify rows 2/2b: lint prints 1 warning, lint:review 42 warnings, at the rebased sha.
  - I7: FOLD — correct the now-false "0 warnings in src/" line in `eslint.review.config.mjs` to the measured fact, minimal edit.
  - I2, I4, I5, I6: no action (I6 may inform the stale-main.js wording). I8: main-checkout dirt is the dispatcher's 7.0.3 release work; mention in land-ready report, no action.
- **Fix r1**: implementer resumed (author of r1). Scoped re-review goes to a different identity (fresh reviewer).
- **Fix r1 (2026-12-16)**: DONE. Rebased onto develop `052e838a`, squashed: dse `6af15d12`, `7cabd664`, `b5b8ebce` (HEAD); superproject `4cd71524` + `29df2541`. tsc 0; lint 0 err / 1 warn; lint:review 0 err / 42 warn; jest 15560 passed / 2 skipped, suites 337 passed / 1 skipped, 0 failed; lifecycle 63/64 (G-S112); e2e 1017/1030 ok, 0 failed, 13 known-bug, 564/564. Report `sc744-impl-fix1-report.md`.
- **Re-review r2**: dispatched to a fresh reviewer identity. Report `sc744-rereview-r2-report.md`.
- **Re-review r2 (2026-12-16)**: LAND. 0/0/0 MEDIUM, 2 LOW, 4 INFO. Report `sc744-rereview-r2-report.md`.
- **Re-review r2 rulings (owner)**: FOLD N1 (skill rows 2/2b cite develop base `052e838a`, not `b5b8ebce`), N2 (troubleshooting.md:49 both summary lines), I-a (add "exit code 0" to CONTRIBUTING lint:review and e2e rows), I-b (skill row 2b "whole repo" -> what it actually covers), I-c (rebase the worktree superproject branch onto origin/main and make the CURRENT block's "tsc and lint clean" agree with row 2's 1 warning). I-d: no action. Fix r2 by the implementer; tiny delta re-checked by a fresh implementer identity.
- **Fix r2 (2026-12-16)**: dse `5e1b989e`, `601b53c6`, `fc741146` (HEAD) on develop `052e838a`; superproject rebased on main `3268a3e3`: `d2ee63b4`, `291d1da5`, `8d53c1c3`. lint rc 0. Re-check (fresh implementer identity): LAND, no findings. Report `sc744-recheck-fix2-report.md`.
- **LAND-READY (2026-12-16)** reported to dispatcher. Post-landing: confirm the first Plugin CI run on develop shows the new lint:review step green; then close SC-744 Done.
