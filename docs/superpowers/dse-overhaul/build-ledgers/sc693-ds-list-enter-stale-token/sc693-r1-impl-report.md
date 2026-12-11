# SC-693 r1 implementation report

**Executive summary**
- VERDICT: DONE. Plugin `7a466514` (branch `sc693-ds-list-enter-stale-token`, base `e783b068`; fix commit `34905b10`, red tests `e19f6f82`), superproject `0b3446ee` (base `694281bb`). `origin/develop` was still `e783b068` at dispatch (fetched).
- O1 (provisional policy) implemented in ONE pure function, `decideStalePick` in `src/authoring/stalePick.ts`; switching to "(b) close, write nothing when the token changed" is the single `if (changed)` block marked in that file. Both suggesters call it: `DsElementSuggest.selectSuggestion` and (O4 red, so fixed) `DsSchemaSuggest.selectSuggestion`. `close()` is in a `finally` in both.
- Red on `e783b068` src: 11 of 12 new e2e tests red (S24, the settled case, is green on both by design); jsdom 10 red + the stalePick suite fails to import on base. Green on the branch: 12/12 e2e, all jsdom.
- O4 measured RED: `max_sta` + `m` + Enter in one burst wrote `max_staminam` on base. Fixed with the same guard.
- One addition beyond the brief's list, needed to meet "no list on screen incl. the field-name list": the key list opens over the new block ~52 ms after the pick because the last typed letter leaves a trigger run pending (measured, section 3). `markPicked` / `isPickLeftover` (same file) suppress a trigger run on a note and cursor exactly as a STALE pick left them. A settled pick marks nothing, so SC-679's pinned `onTrigger` behaviour is unchanged.
- Gates: tsc (incl. `tsc -p e2e`) clean, lint clean, jest `15016 passed, 2 skipped` (no shots cache; base without cache 14990 + 26 new), lifecycle 64/64 (21+16+9+4+7+4+3), e2e full `OBSIDIAN-E2E done: 941/962 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs`, shots/freeze/parity CARRIED (styles.css sha256 identical to a clean `e783b068` build: `50436d6ba738d5cf7411181f3305c861e321abed761e7168206b0d4c50e37e98`; no CSS/rendering file touched).
- No co-author or AI trailers in any commit. Nothing pushed, no tag.

## 1. What changed

| File | Change |
|---|---|
| `src/authoring/stalePick.ts` (new) | `decideStalePick(stored, fresh, picked, freshItems, same?)` -> `{item, start, end, stale}` or `null`; `markPicked(editor)` / `isPickLeftover(editor, cursor)` |
| `src/authoring/suggest.ts` | `selectSuggestion` re-runs `this.onTrigger(editor.getCursor(), editor, file)`, computes `getSuggestions` for the fresh query, asks `decideStalePick`, writes via the unchanged `insertBlock(editor, buildScaffold(item), {start, end})` over the FRESH range; `finally { this.close() }` |
| `src/authoring/schemaSuggest.ts` | same guard around the existing write (moved into a private `write()` unchanged); a list that changed kind/mode between draw and pick writes nothing; `onTrigger` returns null for a stale-pick leftover; `finally { this.close() }` |
| `e2e/driver/authoring.ts` | `typeThenEnter(text, credit?)`: one `browser.performActions` key action (keyDown/keyUp per letter, then Enter), credits `press:Enter` on the selected row and `type` on the trigger |
| `e2e/specs/authoring/ds-suggest-stale.e2e.ts` (new) | AUTH-S18..S28 |
| `e2e/specs/authoring/schema-suggest.e2e.ts` | AUTH-K17 (O4) |
| `test/dom/authoring/` | new `stalePick.test.ts` (12); `dsSuggestMatrix` +7; `schemaSuggestMatrix` +7; existing helpers fixed (below) |
| `CHANGELOG.md` (plugin) and `CHANGELOG.md` (workspace, in the worktree) | `## Unreleased` / 7.0.0 bullets in plain language |
| `e2e/README.md` | one sentence on `typeThenEnter` and the two-command outside-edit shape |

Policy as implemented (O1): unchanged token (same start, end, query) -> picked row over the stored range, bytes identical to before (`stale:false`); changed and picked row still in the fresh rows (compared by `def.id`) -> picked over the FRESH range; changed and not -> the first fresh row over the fresh range; no token at the cursor, or no fresh rows -> nothing. Because the fresh trigger is derived from the live line at the cursor, the token text at the written range always equals `/ds` + query; I therefore did not add a separate `editor.getRange(start,end)` check (it would be dead code: `getRange` is also absent from the jsdom editors). O2 holds: the stored range is never written when the token changed, so a stored range past the end of the note never reaches the editor.

## 2. Tests and the red-on-base evidence

e2e (real Obsidian 1.14.4), exact note text asserted, text asserted BEFORE the 2 s no-list sampling so a text failure surfaces first, `clearNotices` + "nothing was inserted" Notice absent, page errors fail via the invariants:

| Id | Shape | base `e783b068` | branch |
|---|---|---|---|
| AUTH-S18 / S19 | LP / Source `/dssta`, list up, `m`+Enter one burst | red: stray `m` line below the block | green |
| AUTH-S20 / S21 | LP / Source `/ds`, list up, `stam`+Enter one burst | red: Horizontal rule inserted, stray `stam` | green |
| AUTH-S22 / S23 | LP / Source `/ds`, `zzzq`+Enter one burst | red: Horizontal rule inserted, stray `zzzq` | green (note = `/dszzzq`, no list, no Notice) |
| AUTH-S24 | settled: `/dssta`, `m`, pause 1.5 s, Enter | green (pin) | green |
| AUTH-S25 | LP, page-side `replaceRange` removes the line above the token, `browser.keys('Enter')` the next command | red: `Outro l` (7 chars) deleted | green |
| AUTH-S26 | Source, page-side `replaceRange` adds a line above | red: block lands on the wrong line, `\`\`\`m` | green |
| AUTH-S27 | LP, `vault.process` (`dse.externalEdit`) removes the line above, Enter | red: 7 chars deleted | green |
| AUTH-S28 | Source, second pane on the same note edits and saves, Enter in pane 1 | red: 7 chars deleted | green |
| AUTH-K17 | key list `max_sta`, `m`+Enter one burst (O4) | red: `max_staminam` | green |

Red logs (base src, the 12 tests): `.../scratchpad/sc693-r1-impl/red4-e2e-base-final.log` (final, 11 failed / 1 ok, `OBSIDIAN-E2E done: 1/12 ok, 11 failed`); earlier runs `red1-e2e.log`, `red3-e2e-base.log` (assertion order differed). jsdom red: `red-jest-base.log` (`Tests: 10 failed, 149 passed`, plus `stalePick.test.ts` fails to import on base). Branch green: `green2-e2e.log` (11/12; S28 was my test's setup bug, fixed), `green3-e2e.log` (S28 ok); the full run below includes all 12.

Two shapes in the brief could not be done literally:
- "Edit in the same keydown": a page-side `keydown` capture handler on `window` runs AFTER Obsidian's list takes the Enter (the edit landed after the pick; S25/S26 passed vacuously on base). The shipped tests send the page-side edit and `browser.keys('Enter')` as two back-to-back commands; red on base in all 3 base runs.
- S28's second pane is opened before the token is typed (switching panes closes the list); the first pane is saved and the second pane is waited on to show the token before the second pane edits.

Stale-guard decision unit tests (`stalePick.test.ts`, 12): unchanged; changed + picked still matches; changed + picked not; moved line same query; moved + new query; no token; no match; `same` vs identity; and 4 for `markPicked`/`isPickLeftover`. Through `selectSuggestion` (dsSuggestMatrix +7): one letter more, whole word typed after `/ds`, no match, no token, token moved up, token moved down, unchanged = one `replaceRange` over the stored range. schemaSuggestMatrix +7: key one letter, key no longer matches, key no match, value, a write that throws still closes once, leftover trigger null after a stale key pick, same after a stale `/ds` pick.

Pre-existing tests changed (a pick now reads the cursor, so a test must put the cursor where the list would have been): `dsSuggestMatrix` `pick()` and `schemaSuggestMatrix` `accept()` set the cursor at the token end; `insertMatrix` "every element" and `suggest.test.ts` (2 tests) set the cursor; `insertOwnLines` `runSuggest` pins `onTrigger` to the stored context with `jest.spyOn` (its cases put `/ds` straight behind text, `abc/ds`, `- item/ds`, which the trigger never offers; the layout is what they assert); `insertRefusal`: the SC-676 "block the suggester did not see" note used a TWO-space fence, which the fence scan DOES see (no list opens there; INFO-4 of the SC-682 r2 review), so it never reached the refusal through a real trigger. It now uses the four-space form (cursor at ch 15) and the two properties/fence cases got the real line end (ch 11). Their assertions are unchanged.

## 3. The leftover trigger (the addition) and the O4 measurement

Probe (temporary spec, not committed; log `.../scratchpad/sc693-r1-impl/probe1.json`; LP, `/dssta`, `m`+Enter burst, branch with the guard but before the suppression): pick at t=9 ms (stored ctx `sta`, fresh `stam`, block written, `close()` at t=19); at t=61 ms (about 52 ms after the keystroke) Obsidian runs every suggester's `onTrigger` at the new cursor (line 3 ch 0, the first body line); the key suggester answers an empty-prefix trigger, a 9-row list is on screen at t=65. The reviewer measured "1.2-1.5 s later"; I measured about 50 ms on the same shape. Either way a stale pick leaves one trigger run pending, which lands after the pick.

`isPickLeftover(editor, cursor)` is true only while the note text AND the cursor are exactly what a STALE pick left; the first call that sees anything different deletes the mark (typing the same text back does not revive it). Used by `DsSchemaSuggest.onTrigger` only. K09 / K14 / S14 (letter then Backspace, pick, type on a body line) are in the full e2e run, green. SC-679's `onTrigger answers as it does for the same text and cursor without one` test is unchanged and green, because a settled (unchanged) pick marks nothing.

O4: the in-block key list HAS the window (K17 red: `max_staminam`, list stuck). Same policy applied. For a value (enum) list the existing mid-word extension (SC-688) still applies over the fresh range; the value-list jsdom case is green on base too (the extension already covers a one-letter-short prefix), kept as a pin.

## 4. Gates (measured, my worktree `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token/draw-steel-elements`)

| Gate | Result | Log |
|---|---|---|
| `npm run tsc` (incl. `tsc -p e2e`) | clean (`g2.rc`: tsc rc=0, lint rc=0, run after the last src change) | `g2.tsc.log` |
| `npm run lint` | clean, exit 0 | `g2.lint.log` |
| jest, full | `Tests: 2 skipped, 15016 passed, 15018 total`; `Test Suites: 1 skipped, 322 passed` (no shots cache here: 2 skipped and one fewer passed than with it; baseline without cache is 14990 + 26 new = 15016; with the cache expect 15017 passed / 1 skipped) | `full-jest.log` |
| lifecycle | 21/21 + 16/16 + 9/9 + 4/4 + 7/7 + 4/4 + 3/3 = **64/64 ok, 0 failed** (the seven `--only=` parts of the skill) | `lc1.log`..`lc7.log` |
| e2e full | `OBSIDIAN-E2E done: 941/962 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs` (base 929/950 plus the 12 new) | `e2efull.log` |
| shots 636 / freeze 280/280 / parity 0/0/24 | CARRIED: `git diff --stat e783b068 HEAD` touches no CSS, no `styles-source.css`, no rendering file (only `src/authoring/*`, tests, e2e, docs). styles.css sha256 of the branch build and of a clean `git archive e783b068` build are both `50436d6ba738d5cf7411181f3305c861e321abed761e7168206b0d4c50e37e98` | `build-base.log`, `build-head.log` |

## 5. Drive-by fixes

None.

## 6. Follow-ups

- The leftover-trigger suppression applies to STALE picks only (the case with an edit right behind it). A settled pick with an outside edit elsewhere in the note inside the same 50 ms would still have a pending trigger land on the new block's first body line and open the key list. Not measured, not reproduced here; rare.
- `DsElementSuggest` and `DsSchemaSuggest` are the only two EditorSuggests; if a third is added, `decideStalePick` is generic (any row type, `same` comparator).
- R2 is still pending Scott's choice: for (b) replace the `if (changed)` tail in `decideStalePick` with `return null` (and the "token changed" jsdom/e2e rows S18..S21, S25..S28 K17 then expect "nothing written, list closed, press Enter again"); (a) is what ships.
- Real Obsidian's pane switch closes the list, so a "second pane" edit can only be made from a pane that is not active (done in S28 by script); a person typing in pane 2 closes the list in pane 1 first.

## 7. Artifacts (all under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r1-impl/`)

`red4-e2e-base-final.log`, `red1-e2e.log`, `red2-e2e.log`, `red3-e2e-base.log`, `red-jest-base.log`, `green2-e2e.log`, `green3-e2e.log`, `green-jest-authoring5.log`, `full-jest.log`, `g2.tsc.log`, `g2.lint.log`, `lc1.log`..`lc7.log`, `e2efull.log`, `probe1.json`, `build-base.log`, `build-head.log`; scripts `e2e-only-sc693.sh`, `jest-sub.sh`, `tsc-lint.sh`, `lifecycle-part.sh`, `full-jest.sh`, `build-base.sh`, `build-head.sh`; clean base export `base-export/` (unused after the sha compare, safe to delete). Failing-test bundles of the base red runs: `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token/draw-steel-elements/e2e/.out/` (git-ignored).
