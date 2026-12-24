# SC-745 decisions ledger (sc745-dse-repo-docs-layout)

Worktree: /home/scott/code/steelCompendium/worktrees/sc745-dse-repo-docs-layout (branch sc745-dse-repo-docs-layout in every submodule)
DSE base: develop 76b5d63a. Workspace base: main 8445a3d7.

## Ticket ask (verbatim)
"Fix: rewrite the stack line and file tree from the current tree, and drop or update the Vue glossary entries."
Named files: `.repo-docs/index.md`, `.repo-docs/project.md`; "`.repo-docs/architecture.md` may need the same check."
Reason given: CONTRIBUTING.md now sends outside contributors to these docs, "so the stale parts will mislead them."

## Scott rulings
- 2026-12-24 (via dispatcher, session note, not a quote): he is at work and can answer few design questions; the owner makes
  the call wherever ticket and conventions allow. Never tag or release.
- Workspace-wide: no Co-Authored-By / AI attribution in commits (his global CLAUDE.md).

## Owner findings (2026-12-24, at 76b5d63a)
- No `.vue` file, no `src/drawSteelComponents/`, no `ComponentProcessor.ts`, no `CompendiumDownloader.ts` in the tree.
- The staleness is wider than the two named files: conventions.md (a "Vue Conventions" section, vue-tsc), development.md
  ("add an element" steps through RegisterElements.ts), architecture.md (says 7 element families are still on legacy
  processors; diagram and "how to extend" say the same), project.md ("No test suite", "No Live Preview mode support",
  "No dice rolling integration", SDK v2.1.5; package.json has 3.1.0), AGENTS.md ("Legacy processor pattern" bullet
  contradicts its own "every legacy processor is retired").
- decisions/README.md links a file that does not exist (2024-03-01-adopt-vue-3.md; the real one is 2025-08-22-adopt-vue-3.md).

## Owner rulings
- 2026-12-24: scope = every current-state page in `.repo-docs/` plus the contradicting AGENTS.md bullets. The ticket's reason
  covers all of them, and fixing two pages while the pages they link to still teach the old layout would not meet it.
- 2026-12-24: ADR files in `.repo-docs/decisions/` are dated history: bodies stay as written. Only the index table in
  decisions/README.md is corrected (dead link, statuses).
- 2026-12-24: file trees list directories and a few anchor files, no counts, so they go stale more slowly.
- 2026-12-24: no src/, test, CSS or config change. No CHANGELOG bullet (contributor docs, nothing a plugin user sees).
- 2026-12-24: gates = tsc, lint, lint:review, jest, build with main.js/styles.css sha256 equal to develop's. Lifecycle, e2e,
  shots and freeze: not run locally; taken from Plugin CI on the pushed commit at landing, as #288 did today. State this in
  the land-ready report so the dispatcher can object.

## Base moved (2026-12-24, dispatcher): ~~dse develop 76b5d63a~~ superseded by 480d0381 (GitHub #266)
- Workspace main is at 64eb73ce. #266 touched `.repo-docs/integration.md` (7 lines), which is in scope here.
- Expected at 480d0381 (dse-verify CURRENT): tsc clean; lint 0/1; lint:review 0/42; jest 15886 passed / 2 skipped;
  main.js sha256 40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9; styles.css unchanged from e3815d85.
- The round 1 implementer was told mid-run to commit, rebase onto 480d0381 and run all gates after the rebase.

## Round 1 (implementer, 2026-12-24): aa742516 on develop 480d0381
Interrupted by a usage limit after the last gate; report still to be written. Owner read the logs, all taken at aa742516:
tsc rc 0; lint 0/1; lint:review 0/42; jest 15886 passed / 2 skipped; main.js 40e687ad... equal to develop's recorded hash;
styles.css 9209e985... equal to the 76b5d63a build. Diff: 11 .md files, nothing else.
Independent review of aa742516 dispatched 2026-12-24 13:45, implementer resumed for the report only.

## Round 1 report read (2026-12-24). Owner rulings on its open points
- models sentence in architecture.md; bare vault path in integration.md "Reference syntax": FOLD into the fix round.
- "Codebase migration" row in index.md's reading guide: FOLD (remove; no migration is in progress).
- reading-mode-only marked `superseded` in the decision index, with the note under the table: KEEP.
- stale code comments and dead legacy code (RegisterElements.ts etc.): one GitHub issue (DSE items go to GitHub), after the review.
- font-size allowlist 28 against 26 recorded: DROP. The test gates it; the count is not a contract.
- .editorconfig CRLF and versions.json in the release steps: being checked before ruling.
- Checked: every release commit from 7.0.2 to 7.0.7 changes versions.json (7.0.7 also package.json, package-lock.json, manifest.json,
  CHANGELOG.md); ci-cd.md "Manual release" names neither versions.json nor package-lock.json: FOLD the doc fix.
- Checked: .editorconfig says CRLF, conventions.md repeats it, tracked files are LF: FOLD one line in conventions.md.
- The .editorconfig setting itself and the justfile release recipes: not docs, go in the GitHub follow-up issue.
- No existing GitHub issue covers the dead legacy code (searched 2026-12-24).

## Round 1 review (2026-12-24): CHANGES at aa742516. HIGH 0, MEDIUM 9, LOW 12 (sc745-r1-review.md)
Owner checked M2 against src/framework/pipeline.ts:430-438: correct. Develop is still 480d0381.
Rulings:
- M1 to M9 and L1 to L12: FOLD all, with the reviewer's text.
- Folds not in the review: none left (the ledger's earlier folds are M6, M7, M9, L1, L9).
- Out of scope for the fix round: justfile, .editorconfig, stale code comments, dead legacy code (GitHub issue).
Fix round goes to the implementer (amend, still one commit); scoped re-review of the delta goes to the reviewer.
- Filed: https://github.com/SteelCompendium/draw-steel-elements/issues/358 (dead legacy code and its comments) and https://github.com/SteelCompendium/draw-steel-elements/issues/359 (justfile release recipes, .editorconfig line endings).
  Two issues, not one: they are unrelated pieces of work. Both are out of scope for SC-745.
- 2026-12-24: added to M7 after reading version-bump.mjs: ci-cd.md should name `npm version <v> --no-git-tag-version` if the
  implementer confirms in a scratch clone that it updates all four version files.

## Round 2 (implementer, 2026-12-24): 12f21e31, amended from aa742516, on develop 480d0381
All 21 findings applied; M1, M3, M5, M6 worded differently from the review, with reasons (sc745-r2-report.md).
npm version --no-git-tag-version confirmed in a scratch clone. Scoped re-review of the delta sent to the round 1 reviewer.

## Round 2 re-review (2026-12-24): CHANGES at 12f21e31, N1 MEDIUM, N2 and N3 LOW (sc745-r2-review.md)
All 21 round 1 findings otherwise resolved; the four rewordings accepted. Owner checked N1 (resolveRefs.ts:220), N2
(GATE_ON_COMMANDS exists) and N3 (no commit step in the text).
Rulings: FOLD all three with the reviewer's exact text. No further review round (the reviewer said none is needed if the text is
used as written); the owner compares the final delta with that text.
Jest is not re-run after round 3: the delta is three .md files.

## Round 3 (2026-12-24): 1ca93051 on develop 480d0381. LAND-READY
Owner compared the delta from 12f21e31 with the reviewer's N1, N2, N3 text. Gates at 1ca93051: tsc rc 0; lint 0/1; lint:review 0/42;
build rc 0, both hashes equal develop's. Jest carried from 12f21e31 (15886 passed / 2 skipped): the delta is three .md files that no
jest test reads.
- Follow-up (captain errors also show `reference`): DROP. Rare, and the card's own message names the captain problem.
- Not run locally: lifecycle, e2e, shots, freeze, parity.
