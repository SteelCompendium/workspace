# GH #358 decisions ledger

Ticket: SteelCompendium/draw-steel-elements #358, "Remove the leftover pre-framework element code and the comments that still describe it". Label Refactor.
Worktree: /home/scott/code/steelCompendium/worktrees/gh358 (branch `gh358` in every submodule). Base: dse origin/develop `bc8497dd`.
No Scott rulings on the issue (0 comments). Scott is unavailable this session (dispatcher, 2026-12-25). Everything below is an OWNER call he may veto.
Never deploy, tag, release, publish. The dispatcher lands.

## Owner calls (2026-12-25)

- **D1 (what replaces the initiative reference check):** recorded results. Before deletion, the old `parseEncounterData` at `bc8497dd` is run on every source the tests compare it on, and its output is committed as a fixture. The new parser is compared with the fixture. Reason: the old code goes away completely, and the check does not weaken (the old parser shared helpers with the new one, so a bug in a shared helper passed; a recorded result catches it). Cost: a new case needs a hand-written expectation. Rejected: keeping the old parser as a test-only file, because it keeps the code the ticket wants gone.
- **D2:** tests that used `parseEncounterData` only to BUILD a model use the live path (`parse` + `resolveInitiativeRefs`) through one shared test helper.
- **D3:** `extractFirstDsBlock` moves to its own file `src/utils/firstDsBlock.ts`; `src/utils/ReferenceResolver.ts` is deleted.
- **D4:** `static parseYaml` goes from all six models (Characteristics, ComponentWrapper, Counter, KeyValuePairs, Skills, StaminaBar); `JsonSchemaValidator.ts` is deleted with `initializeSchemas()` and `resetSchemaRegistry()` in `main.ts`. `ComponentWrapperSchema.yaml` stays (`dependencySchemas.ts` uses it).
- **D5:** behaviour coverage that only the deleted tests had is moved to the live path, not dropped.
- **D6:** comment scope = the issue's list, plus every comment in main.ts/src/test that names a deleted symbol or file as if it exists. No wider comment cleanup.
- **D7:** no CHANGELOG entry: nothing a plugin user sees changes.

## Authorship

(filled in as workers run)
- r1 (implementer A, `orchestration:implementer`): 9 commits, head `d4499ed6`. All production and test changes so far are A's.
- r2 (reviewer B, `orchestration:reviewer`): review + full battery on `d4499ed6`.

## Follow-up rulings
- r1 FU1, `elements/initiative/view.ts` `(legacy :31/:232/...)` line pointers into the long-deleted processor: FOLD into the next fix round (same kind of comment, same area).
- r1 FU2, `initiative.test.ts` `legacyBytes` name although it uses the live path: FOLD (rename) into the next fix round.
- r1 FU3, dse-verify CURRENT numbers: the dispatcher's landing entry; numbers go in the land-ready report.
- Dispatcher message (2026-12-25), verbatim: "draw-steel-elements `develop` moved to `2a920d51` (#366 landed: Sync/migration code, docs, CHANGELOG). Before reporting land-ready for #358, rebase `gh358` onto `origin/develop` `2a920d51` and re-run the gates on the rebased head. New base numbers as reported by the #366 owner: jest 16202 passed / 2 skipped, e2e 1039/1046 ok 0 failed 7 known-bug 564/564, lifecycle 65/65."
- Plan: reviewer B stops its long gates on `d4499ed6`; implementer A does the fix round and the rebase onto `2a920d51`; B re-reviews the delta and runs the full battery on the rebased head. Only `test/fakes/fakeObsidian.ts` is touched by both sides.

## r2 rulings (reviewer B on `d4499ed6`: 0 critical/high/medium, 3 LOW, 3 NIT; 50 mutants, 35/35 recorded results confirmed)
- LOW-1, LOW-2 (option b, a real key order check), LOW-3, NIT-1, NIT-2, FU1, FU2: FOLD into r3 (implementer A).
- Mutant survivors M25/M26 (a creature's own image/name wins over the statblock's; gap older than this change): FOLD, two assertions.
- NIT-3 `parseNegotiationData` (test-only old parser in `src/model/NegotiationData.ts`): SEPARATE ISSUE, filed as GitHub #371; not named by #358.
- r3 (implementer A, resumed): fix round + rebase onto `2a920d51`, brief `gh358-r3-fix-brief.md`. r4 (reviewer B, resumed) re-reviews the delta and runs the full battery, brief `gh358-r4-review-brief.md`. B authored no code, so author-independence holds.
- Gates seen on `d4499ed6` (superseded by the rebase, not landing evidence): tsc, lint, lint:review, jest 15980/2, shots 656, freeze 320/320, parity 0/0/24, lifecycle parts 1-4 green; parts 5-7 and e2e not finished.
- r3 done (A): head `9030f837` on `2a920d51`, no conflicts; jest 16186/2; main.js sha256 `b89b7cee...`, 1445611 bytes. r4 running (B). Comment draft: `gh358-comment-draft.md` (post at land-ready, with r4's numbers).
- Dispatcher message (2026-12-25), verbatim: "draw-steel-elements `develop` moved again, to `29829577` (#342/#365 landed: 12 commits in the card host/press code, new lifecycle scenario G-S342). Before reporting land-ready for #358, rebase `gh358` onto `origin/develop` `29829577` and re-run the gates on the rebased head. New base numbers as reported by the #342 owner: jest 16291 passed / 1 skipped (16290 / 2 in a fresh worktree), e2e 1039/1046 ok 0 failed 7 known-bug 564/564, lifecycle 66/66 (part 7 now has 5), shots 656, freeze 320/320, parity 0/0/24."
- r4 delta verdict on `9030f837` (B): PASS, 0 findings above NIT; its long gates were stopped because develop moved to `29829577`. NIT-1 (README sentence on `bytes`): FOLD into r5.
- r5 (A): rebase onto `29829577`, brief `gh358-r5-rebase-brief.md`; only `.repo-docs/architecture.md` overlaps, trial merge clean. r6 (B): range-diff check + full battery on the rebased head.
- Dispatcher relay (2026-12-25), verbatim: "from `29829577` on, lifecycle `G-S61` is no longer a known flake. Any G-S61 red is a real finding, including the lines that used to mean "rerun part 4". Lifecycle is 66/66 (new `G-S342`, part 7 has 5)." This supersedes the G-S61 rerun rule in the r2 and r4 briefs.
- r5 done (A): head `fa4dc3e2` on `29829577`, all 11 old commits `=` in range-diff, one README-only commit added; jest 16274/2; main.js `224c5897...` 1450837 bytes, styles.css unchanged. r6 battery started (B).
- r6 (B): PASS on `fa4dc3e2`, base `29829577`, 0 findings. Full battery, one run each, no red: tsc clean; lint 0/1; lint:review 0/42; jest 16274/2 (350+1 suites); lifecycle 66/66; e2e 1039/1046 ok, 0 failed, 7 known-bug, 564/564; shots 656; freeze 320/320; parity 0/0/24. Summary comment posted on #358. LAND-READY reported to the dispatcher.
- LANDED: dse develop `fa4dc3e2`, workspace main merge `3d9c8a79`. Closing comment posted, #358 closed. dse-verify paste: `gh358-dse-verify-paste.md`.
