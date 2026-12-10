# SC-387 R1a — workspace worktree inventory (read-only)

**Exec summary** (19 worktrees under `../worktrees/`, sc387 excluded; dse origin/develop `44bab481`, origin/main `e38d4de4`; workspace origin/main `5435c688`)
1. Buckets (one per worktree): LANDED 6 (dse-hotfix-6.0.2, sc191, sc-201, sc201-finish, sc-277, sc-300) · EMPTY 6 (sc201-project-cards, sc367, sc368, sc486, sc571, sc653) · ACTIVE 4 (sc393, sc441, sc538, sc691) · ORPHAN-WORK 3 · SUPERSEDED 0 · UNKNOWN 0.
2. ORPHAN-WORK **SC-471** `sc471-sidebar-hotkey-fence`: dse 7 commits, +456/-15, LAND-READY 2026-10-21, then parked. Does **not** apply to develop (conflicts in registration.ts, obsidian-lifecycle.mjs; SC-487 semantic merge needed). Superproject CHANGELOG commit `2dc6d8b6`.
3. ORPHAN-WORK **SC-663** `sc663-sidebar-add-hero-width`: dse 2 commits, +109/-2, parked on Scott: (a) land, or (b) close as working as designed (the owner recommends b). Applies cleanly.
4. ORPHAN-WORK **SC-667** `sc667-lp-callout-montage-focus`: dse 3 commits, +193/-1. Stalled after the r3 independent review was dispatched (2026-11-15); no review report exists. HANDOFF still says "in flight". Applies cleanly to dse; the superproject CHANGELOG commit `3ae5a601` has 1 conflict hunk against workspace main.
5. Unlanded dse tips for SC-471/663/667/691/441 exist ONLY in their worktree clones (absent from main-checkout dse and origin). Copies now sit under `refs/sc387/<wt>/*` in the sc387 clone.
6. Uncommitted dirt: sc471 dse has an untracked reviewer probe `test/dom/framework/zzSc471RevProbeQ8z.test.ts` (7477 B, "THROWAWAY probe"). sc-201 v2 has 482 modified generated files (`docs/Browse/**`) plus ignored superproject scratch `.superpowers/sc201/` (review pngs, land-comment.md). Every other "dirt" is a submodule pointer drift (` M draw-steel-elements`, ` M v2`, ` M steel-etl`). No stashes anywhere.
7. Stale metadata: prunable nested-worktree registrations whose dirs are already gone. sc471 dse has 3 (`sc471-rev-r1-q8z/{base,headlc,r1}`), sc571 dse has 2 (`sc571-r1-impl-a7x/mockA,B`), sc667 dse has 2 (`sc667-r3-rev-q5z8/base,head`).
8. Non-DSE follow-up candidate: sc201-project-cards steel-etl `614026ca` (+70, parser probe test) and v2 `94d0d585` (+629, card prototypes) are not on origin/main. Both are SC-201 design-round evidence; SC-201 itself landed (workspace `79f94cd5`, v2 `fcf60d51`). sc-201 v2 branch `733a8be9` was superseded by `fcf60d51`.
9. Caveat: system git is 2.34, which has no `merge-tree --write-tree`. Test 3 and "applies cleanly" therefore use legacy `git merge-tree` conflict markers plus `git apply --cached --check` on a scratch index. Main-checkout dse status was byte-identical before and after this survey.

## Per-worktree table

| worktree | ticket | dse branch@sha | dse bucket + test | superproject bucket | dirt | other-submodule notes | fate evidence (path:line) |
|---|---|---|---|---|---|---|---|
| dse-hotfix-6.0.2 (git worktree of the **main-checkout dse repo**, not a superproject) | 6.0.2 hotfix (SC-328 merged it forward) | hotfix/6.0.2@e38d4de4 (= origin/main tip) | LANDED — T1, ancestor of develop (merge `b69ec1a`) | n/a | none (only ignored build outputs main.js/main.css/styles.css/package-lock.json) | n/a | docs/git-workflow.md:77; docs/superpowers/dse-overhaul/build-ledgers/sc328-fflate/sc328-report-impl-r1.md:261 |
| sc191-montage-design | SC-191 | sc191-montage-design@4ea585f1 (3 own commits) | LANDED — T2, `git cherry` 3/3 `-`: f39c064a=03f4a42c, b7bcfe9d=6ef4c1fc, 4ea585f1=72a15857 on develop (develop later has rounds 4–6 on the same files) | EMPTY (0 ahead, 1470 behind) | pointer drift only (pin 1acb7701 ≠ HEAD) | all clean, on tracked branches | docs/handoffs/HANDOFF.md:373 ("stale worktrees pre-existing … not ours"); develop log SC-191 rounds + fix 1–4 |
| sc-201 | SC-201 (site; downtime project cards) | detached HEAD d8bda061; branch sc-201@98d5bd38 (SC-202 commit) | LANDED — T1 (no SC-201 dse commits) | LANDED — content-equivalent: 02deec29/dfc9b4e0/merge 2c6d50d1 re-landed as `79f94cd5` "fix: complete SC-201 landing" (same 5 doc files; CHANGELOG.md:1873) | ` M v2` (482 generated `docs/Browse/**` files); ignored `.superpowers/sc201/` scratch (pngs, review/land comments, scripts) | v2 sc-201@733a8be9 NOT on origin/main (merge + e276bba3 + c6709967), superseded by landed v2 `fcf60d51` | HANDOFF.md:374; workspace origin/main `79f94cd5` |
| sc201-finish | SC-201 | dse not initialized | n/a | LANDED — T1 (HEAD 79f94cd5 on origin/main) | none | v2 fcf60d51 on main; others not initialized | HANDOFF.md:374 |
| sc201-project-cards | SC-201 (design round) | sc201-project-cards@bdd14e3e (SC-185 commit) | EMPTY (tip on develop, no own commits) | EMPTY (0 ahead) | ` M steel-etl`, ` M v2` (HEADs moved to the prototype commits) | **steel-etl 614026ca** (+70, `internal/parser/sc201_probe_test.go`) and **v2 94d0d585** (+629, `tests/design/sc201/*`, `tests/e2e/shoot-region.cjs`) NOT on origin/main: design probes, likely superseded | HANDOFF.md:374 |
| sc-277 | SC-277 | sc-277@d8bda061 | LANDED — T1 | LANDED — T1 (60ca44c1 "bump dse to d8bda06 (SC-277)") | none | v2 detached e2b6a972 (on main) | HANDOFF.md:374; workspace `60ca44c1` |
| sc-300 | SC-300 (v2 My Table) | dse not initialized | n/a | LANDED — T1 (021cf25a "docs: record SC-300 deployment") | none | v2 e2b6a972 on main | HANDOFF.md:374; CHANGELOG.md:1916-1918 |
| sc367-cardhead-title-scale | SC-367 | sc367-…@69b5c0d4 (SC-349 commit) | EMPTY (tip on develop; no code) | EMPTY | none | clean | HANDOFF.md:147; .superpowers/sdd/sc367-cardhead-title-scale/decisions.md:108 ("PARKED on Scott") |
| sc368-cardhead-name-accent | SC-368 | sc368-…@69b5c0d4 | EMPTY | EMPTY | none | clean | HANDOFF.md:148; .superpowers/sdd/sc368-cardhead-name-accent/decisions.md:93 |
| sc393-stamina-nan | SC-393 | sc393-…@772c3cda | ACTIVE (tip on develop, no code) | EMPTY | none | clean | HANDOFF.md:86; .superpowers/sdd/sc393-stamina-nan/decisions.md:51 ("no commits on branch") |
| sc441-e2e-sync-migration-modals | SC-441 | sc441-…@4b455727 (18 commits) | ACTIVE; +4668/-2, 24 files; applies cleanly (develop +7 since mb 4b233886) | EMPTY (0 ahead) | pointer drift only | clean | HANDOFF.md:49; .superpowers/sdd/sc441-e2e-sync-migration-modals/decisions.md:323-331 |
| sc471-sidebar-hotkey-fence | SC-471 | sc471-…@d7c3ad56 (7 commits) | **ORPHAN-WORK**: T1/T2/T3 all fail (cherry 7/7 `+`, 0 SC-471 commits on develop, develop still reserves G-S16 at obsidian-lifecycle.mjs:53) | **ORPHAN-WORK**: 1 ahead, 2dc6d8b6 CHANGELOG +6 (876 behind; legacy merge-tree 0 conflict hunks) | **untracked `test/dom/framework/zzSc471RevProbeQ8z.test.ts`** (reviewer throwaway); 3 prunable nested worktrees | clean | HANDOFF.md:101 ("parked; no longer land-ready"); .superpowers/sdd/sc471-sidebar-hotkey-fence/decisions.md:49-50 |
| sc486-encounter-computed-write | SC-486 | sc486-…@6270e84a (SC-526 commit) | EMPTY | EMPTY | none | clean | HANDOFF.md:244; .superpowers/sdd/sc486-encounter-computed-write/decisions.md:39 ("parked. No worker dispatched") |
| sc538-embed-stale-tracker | SC-538 | sc538-…@d689b719 | ACTIVE (tip on develop, no code) | EMPTY | pointer drift only (pin 88cb7db9) | clean | HANDOFF.md:145; .superpowers/sdd/sc538-embed-stale-tracker/decisions.md:76 |
| sc571-kit-print-target-cell | SC-571 | sc571-…@b1e4f027 (SC-568 commit) | EMPTY ("no code change") | EMPTY | 2 prunable nested worktrees (mockA/B) | clean | HANDOFF.md:196; .superpowers/sdd/sc571-kit-print-target-cell/decisions.md:57,78 |
| sc653-existing-folder-trash | SC-653 | sc653-…@7b9e82cf (SC-643 commit) | EMPTY | EMPTY | none | clean | HANDOFF.md:200; .superpowers/sdd/sc653-existing-folder-trash/decisions.md:64 |
| sc663-sidebar-add-hero-width | SC-663 | sc663-…@0fe92037 (2 commits) | **ORPHAN-WORK**: cherry 2/2 `+`, 0 SC-663 commits on develop | EMPTY (CHANGELOG bullet only in ledger file `sc663-changelog-bullet.md`, never committed) | pointer drift only | clean | HANDOFF.md:229; .superpowers/sdd/sc663-sidebar-add-hero-width/decisions.md:50-51 |
| sc667-lp-callout-montage-focus | SC-667 | sc667-…@f8f54362 (3 commits) | **ORPHAN-WORK**: cherry 3/3 `+`, 0 SC-667 commits on develop | **ORPHAN-WORK**: 1 ahead, 3ae5a601 CHANGELOG +2 (92 behind; legacy merge-tree 1 conflict hunk) | pointer drift; 2 prunable nested worktrees | clean | HANDOFF.md:224 ("in flight", spawned 2026-11-15); .superpowers/sdd/sc667-lp-callout-montage-focus/decisions.md:46-47 (last entry: r3 dispatched; no r3 report in dir) |
| sc691-montage-difficulty-by-heroes | SC-691 | sc691-…@34308f70 (1 commit) | ACTIVE; +321/-2, 7 files; applies cleanly | EMPTY | pointer drift only | clean | HANDOFF.md:48; .superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-decisions.md:108 |

Every clone's local `main` (0645aca4 old / e38d4de4) is an ancestor of develop. No clone has a stash. Every other submodule's local `data-sdk-npm main@fdbd75ce` is on data-sdk-npm origin/main (tracked branch is v3). data-gen, compendium, statblock-adapter-gl-pages and steelCompendium.github.io are clean and on their tracked branches in every worktree.

**Reflog sweep** (all reflogs in each worktree dse clone, checked against develop/main):
- sc471, sc667 and sc191: every unreached reflog commit is an earlier rebase iteration of a current tip commit (patch-id equal). The exceptions differ only in rebase context: sc471 946a3be/320b2b2/5d8dc6bc, the G-S16 test before the scenario-id/context change (ledger:45-49 records identical range-diffs), and sc191 be0ac12f, an earlier round-3 variant.
- The "Deployed … with ProperDocs/mike" entries are local gh-pages docs-deploy commits. They are noise, not work.
- sc663 and sc691 have no orphaned iterations.

## ORPHAN-WORK detail

### SC-471: `sc471-sidebar-hotkey-fence`, dse `d7c3ad56` on mb `0ce76dd3` (develop has moved 991 commits since)
- Files: `src/framework/sidebar/registration.ts` +72/-7 · `test/dom/framework/heroInSidebar.test.ts` +2/-3 · `test/dom/framework/registration.test.ts` +295/-0 · `visual-harness/obsidian-lifecycle.mjs` +87/-5. Total 4 files, +456/-15, 7 commits.
- Meaning: "Send block to sidebar" works on the opening fence line. It is only offered for registered DSE aliases. An unclosed block gets a Notice. The editor is saved when the buffer differs from disk. Lifecycle G-S16 pins it.
- Last commit: 2026-10-21 05:31 -0400. LAND-READY then (ledger:49). Parked 2026-10-23 pending a semantic merge with SC-487's `'unregistered'` result and Scott clearing the reviewer leftovers (ledger:50).
- Applies cleanly to develop: **NO**. Legacy merge-tree shows 4 conflict hunks; `apply --check` fails on registration.ts:209 and obsidian-lifecycle.mjs:43. registration.test.ts is also touched on both sides.
- Superproject: `2dc6d8b6` `docs(changelog): SC-471 …` (CHANGELOG.md +6), 876 commits behind workspace main, 0 conflict hunks.
- Leftovers: the untracked probe file, plus 3 prunable nested-worktree registrations in the sc471 dse clone.

### SC-663: `sc663-sidebar-add-hero-width`, dse `0fe92037` on mb `bab0dbb2` (develop has moved 145 commits since)
- Files: `e2e/manifest/montage.ts` +2/-2 · `e2e/specs/montage/sidebar.e2e.ts` +54/-0 · `styles-source.css` +22/-0 · `test/dom/elements/montage.test.ts` +31/-0. Total 4 files, +109/-2, 2 commits (the ledger says to squash them before land-ready, decisions.md:38).
- Meaning: the narrow (pinned-sidebar) montage layout keeps the board-corner "Add a hero" strip, screen only, so the print bytes are unchanged. This reverses part of SC-191's deliberate narrow design.
- Last commit: 2026-11-15 08:54 -0500. Parked on Scott: (a) land, or (b) close as working as designed (the owner recommends b) (HANDOFF.md:229).
- Applies cleanly to develop: **YES**. `apply --check` is clean and there are 0 conflict hunks. Develop has touched montage.ts, styles-source.css and montage.test.ts since the merge base, so a re-gate is still needed.
- Superproject: no commits. The CHANGELOG bullet exists only as `.superpowers/sdd/sc663-sidebar-add-hero-width/sc663-changelog-bullet.md`.

### SC-667: `sc667-lp-callout-montage-focus`, dse `f8f54362` on mb `129beb18` (develop has moved 117 commits since)
- Files: `e2e/specs/callout/callout-writes.e2e.ts` +40/-0 · `e2e/vaults/shipped/Callout/montages.md` +36/-0 · `src/framework/pipeline.ts` +25/-1 · `test/dom/framework/pipeline.test.ts` +92/-0. Total 4 files, +193/-1, 3 commits.
- Meaning: `armClickShield` marks the pressed node `interactive-child` for about 500 ms. Obsidian's deferred callout click-to-edit then cannot focus the editor after an in-place rebuild. e2e CALL-L05 covers it.
- Last commit: 2026-11-15 13:39 -0500. Ledger last entry: r3 independent review dispatched (decisions.md:47). No `sc667-r3-review-report.md` exists, so the work is unreviewed and stalled. It is not in the SC-387 ACTIVE list.
- Applies cleanly to develop: **YES**. `apply --check` is clean and there are 0 conflict hunks. pipeline.ts was touched on both sides.
- Superproject: `3ae5a601` `docs(changelog): SC-667 …` (CHANGELOG.md +2), 92 commits behind workspace main. Legacy merge-tree shows **1 conflict hunk** (Unreleased section), so it needs a trivial re-place.
- Leftovers: 2 prunable nested-worktree registrations in the sc667 dse clone.

## Method / artifacts
- Each worktree's dse heads (and HEAD as `__HEAD__`) were fetched into `/home/scott/code/steelCompendium/worktrees/sc387-cleanup-orphans/draw-steel-elements` under `refs/sc387/<worktree>/*`. dse-hotfix-6.0.2 contributed only `hotfix/6.0.2`. The `refs/sc387/main-local/*` refs are R1b's, not this round's.
- Scripts and raw outputs are in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc387-r1a/` (gather-out-1.txt, landed-out-1.txt, reflog-out-1.txt, patchid-out-1.txt, applies-out-1.txt, subs-out-1.txt). Ignore the `T3: merge-tree CONFLICT` lines in landed-out-1.txt: git 2.34 rejected `--write-tree`. applies-out-1.txt holds the valid test.
- Main-checkout dse `status --porcelain` matched before and after: ` M demo-vault/.obsidian/appearance.json`, ` M demo-vault/Welcome.md`, `?? compendium-manifest.json`, `?? "demo-vault/montage 1.md"`. That is expected (Scott's vault). Note that `appearance.json` and `montage 1.md` fall outside the brief's literal list. Both are demo-vault files.
