# SC-693 r9 rebase report

**Executive summary**
- VERDICT: DONE_WITH_CONCERNS (one lifecycle scenario red on the clean base too). Plugin rebased onto `origin/develop` = `545a4804`: new head `19add5b9` (old `9305c059`), 10 commits (9 rebased + 1 id-renumbering commit). Superproject rebased onto `origin/main` = `4726f091` (it moved twice while I worked, `ddda07ec` -> `a94537f8` -> `4726f091`, docs only after the first; final rebase was docs-only and re-ran no gate): new head `795906e0` (old `45f69e71`), 2 commits; submodule pointer `19add5b9`. No push, no tag, no AI trailers.
- Gates: tsc (+`-p e2e`) clean, lint clean, jest `2 skipped, 15135 passed, 15137 total` (base 15101 + 34 exactly), FULL e2e `OBSIDIAN-E2E done: 968/988 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs` (base 949/969 + 19), styles.css sha256 `50436d6ba738d5cf7411181f3305c861e321abed761e7168206b0d4c50e37e98` identical to a clean `545a4804` build (shots/freeze/parity carry).
- Lifecycle 63/64: parts 1-6 all green (21+16+9+4+7+4), part 7 `2/3 ok, 1 failed`: G-S112 (CRLF hover slice, "the hover's part does not start with the heading line's LF") fails the same way on a clean `545a4804` export (`lc7-base.log`: `0/1 ok`) and on my head alone (`lc7b.log`), so it is not caused by this branch; no lifecycle scenario touches the suggesters. Needs an owner call / ticket.
- Conflicts and resolutions: see below. One decision of mine (listKind) and two id renumberings.
- Safety branches: new `sc693-pre-rebase-r9` in plugin (at `9305c059`) and superproject (at `45f69e71`); `sc693-pre-rebase-r7` kept in both (I did not delete it).

## Conflicts (plugin)
1. `e2e/specs/authoring/schema-suggest.e2e.ts` (commit 1, tests): both sides appended after AUTH-K14. Kept SC-707's K17..K21 block and then my test; my AUTH-K17 renamed AUTH-K22 (SC-707 owns K17..K21).
2. `src/authoring/schemaSuggest.ts` imports (commit 2): kept SC-707's imports (`ElementDefinition`, `nodeFromSchemaYaml`, `scanOpenFence`, `resolveKeyScope`) and added `./stalePick`; same again in commits 6 (`pickLeftover` import replacing `isPickLeftover`) and 9.
3. `src/authoring/schemaSuggest.ts` `onTrigger` enum branch (commits 6 and 9): SC-707 changed the top-level enum branch to `if (enumCtx && enumCtx[1].length === 0)` (indented enum lines now go to its nested walk). Kept SC-707's condition; in commit 6 re-added my early-window enum line inside it, in commit 9 dropped that line again (final state: the early check is on the top-level key list only, as r5 ruled).
4. `e2e/README.md` (commit 4): SC-692/707 edited the same one-line paragraph; took theirs and re-applied my sentence. The id list in it now reads `AUTH-S18..S30, G23, G24, K22..K24, I51`.
- Auto-merged without conflict: `stalePick`-related edits in `suggest.ts`, the jsdom suites, `ds-suggest-stale.e2e.ts`, `gate-on.e2e.ts`, `insert-commands.e2e.ts`, `driver/authoring.ts`, CHANGELOGs.
- Judgment calls (small, both inside the resolution): (a) `selectSuggestion`'s "is it still the same list" test compared `JSON.stringify(this.mode)`; SC-707 added `props` (nested schema nodes) to the mode, so I replaced it with a cheap `listKind(mode)` = kind | element id | enum key | names of the keys the nested list offers. Same meaning, no serialising of schema nodes. (b) The 150 ms early window (`pickLeftover === 'early'`) is applied to the top-level key list only, as before; SC-707's NESTED key list is not covered by the early check (the exact-match leftover check at the top of `onTrigger` covers nested lists too). Not extended: no spec asked for it.
- ID collisions with the new base, fixed in a final commit `19add5b9`: AUTH-I43 (SC-692 owns I43..I50) -> AUTH-I51; AUTH-K18, K19 (SC-707 owns K17..K21) -> AUTH-K23, K24 (and K17 -> K22 inside the first conflict). `uniq -d` over all spec ids: none duplicated.

## Conflicts (superproject)
- `draw-steel-elements` pointer on both old pointer commits (resolved by staging the rebased plugin head); CHANGELOG.md merged cleanly (SC-692's bullet and mine both present). The old r5 pointer commit became empty and was dropped, so 2 commits. Unstaged working-tree drift in `steelCompendium.github.io` and `v2` (stale pins in the worktree) was left alone and is not in the commits.

## Measured
tsc/lint clean (`g.rc`); jest `full-jest.log`; lifecycle `lc1..lc7.log`, `lc7b.log`, `lc7-base.log`; e2e `e2efull.log`; range-diffs `range-diff-plugin.log` (9 commits `!`/`=`, expected after conflicts; id-renumber commit new) and `range-diff-superproject.log`.
Artifacts dir: /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r9-rebase
