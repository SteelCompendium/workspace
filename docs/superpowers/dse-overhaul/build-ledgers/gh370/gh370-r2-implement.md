# gh370 r2 — final commits, tests, full battery

## Executive summary
1. DONE. Branch `gh370` head `1742fb23`, 3 commits on develop `e79bb5b1` (#379; rebased mid-round on the owner's message, no conflicts). Not pushed.
2. Product source is r1's prototype unchanged; no fault found that needed a change. `styles.css` identical to base.
3. Jest: 25 new tests, 16584 passed / 1 skipped. Mutations: 36 of 37 turn tests red; the 1 left is an unreachable language guard.
4. `G-S370`: points 1-5 red on `beae1017`'s bundle (Reading view and Live Preview), 6-7 green there; green 3 times in a row on the branch.
5. Full battery on `1742fb23`: every gate green, no reruns (lifecycle 67/67, e2e 1055/1061 with 6 known-bug, freeze 320/320, parity 0/0/24).

## Commits
| sha | subject |
|---|---|
| `780d7ea4` | fix(party, project): keep what is typed in the boxes when the card is drawn again (#370) — source + jest |
| `aead870e` | test(lifecycle): G-S370, typed boxes over a redraw in a real Obsidian; 67 scenarios (#370) |
| `1742fb23` | docs: draftBoxes.ts in the host helper table (#370) |

Base `e79bb5b1`. `origin/develop` was still `e79bb5b1` after the battery. `gh370-r1-proto` left in place.

## Gates on `1742fb23` (base `e79bb5b1`)
Logs: `/tmp/claude-1000/s/281410877227/scratchpad/gh370-r2-impl-5q/bat2/<name>.log` and `.exit`; order and end times in `status.txt`.

| gate | result | expected | log |
|---|---|---|---|
| tsc (incl. `-p e2e`) | clean | clean | `tsc` |
| lint | 0 errors, 1 warning | same | `lint` |
| lint:review | 0 errors, 42 warnings | same | `lintreview` |
| jest (no root `main.js` / `styles.css`; shots cache present) | 354 suites passed + 1 skipped; 16584 passed / 1 skipped | 16559 / 1 + 25 new | `jest` |
| build, sha256 | `main.js` `91fc4fa15a55fdadfb147974389372233ee2f3cb495b0d60b445f69a8576c4c9`; `styles.css` `9c205eba3dfaa2d504bfc993ca13afaf425aeae07fd900f85196fc661eeade25` | css = base | `sha` |
| base build at `e79bb5b1` (git archive copy) | `main.js` `42d25e6f96bb3d7eb20bc507db46485edac80391e85b243c2148580f43325c9f`; `styles.css` `9c205eba...` | — | `basebuild` |
| `--check-parts` | 7 parts, 67 scenarios | ok | `checkparts` |
| lifecycle, 7 parts, each behind the lock | 22/22, 16/16, 9/9, 4/4, 7/7, 4/4, 5/5 = **67/67**, 0 failed, no reruns | 66 + G-S370 | `lifecycle1`..`lifecycle7` |
| e2e (behind the lock) | `1055/1061 ok, 0 failed, 6 known-bug, coverage: 564/564 pairs` | same | `e2e` |
| shots, `DSE_SHOTS_STRICT=1` | 656 PNGs, `shots strict: OK (0 skipped gates...)` | same | `shots` |
| freeze | 320/320 byte-identical | same | `freeze` |
| parity | 0 gaps, 0 undeclared warnings, 24 declared deferrals | 0/0/24 | `parity` |
| `git status --short` after | empty | — | `gitstatus` |

- Lifecycle was run as 7 `--part=N/7` calls (what CI does), not as one invocation.
- Load was high at times (up to 38 at the parity step, other efforts). Nothing failed.
- Part 1, which now holds G-S370, took 225 s wall (07:32:54 to 07:36:39).
- The built `main.js` / `styles.css` at the plugin root were removed afterwards.
- Superseded earlier run, on `e8293acd` (same commits on `beae1017`), in `.../bat/`: tsc, lint, lint:review green, jest 16559 / 2 skipped (no shots cache), lifecycle parts 1-3 22/22, 16/16, 9/9. Stopped for the rebase.

## G-S370
Scenario in `visual-harness/obsidian-lifecycle.mjs` (`gs370Kit`), in part 1 (the shortest part). Real CDP mouse presses and key events; failures through `t.problems()` / `t.fail()`.

Fixed waits left: 1200 ms after the held Add is released (it proves no second row), 100 ms between delete and put-back (r1's condition), and polling intervals.

Base bundle = `beae1017` source (`main.js` `a609a3632965dcc495ff35678bd4a47dd15ae44c50a1b690c275b08101188ae6`), harness = the final one. All four logs are headed `e8293acd`; `visual-harness/` is identical at `1742fb23`.

| run | result | log in `.../gh370-r2-impl-5q/` |
|---|---|---|
| base | 0/1, FAIL; cells 1-4 rv and lp and 5 lp red, 6 and 7 rv and lp passed | `final-base.log` |
| branch 1, 2, 3 | 1/1 ok each | `final-branch1.log`, `final-branch2.log`, `final-branch3.log` |
| branch, inside part 1 on `1742fb23` | ok | `bat2/lifecycle1.log` |

What base showed, the same in both modes:
1. neighbour's save: boxes `["","",false,"0",false]`, Add logs `0/0` (want `15/37`).
2. other pane's save: party box `1` (want 5), victories 2 (want 6).
3. Add held over the redraw: no row (want one `15/37`).
4. plain twins: Roll boxes `["","15"]` — the 15 is in the LOWER card.
5. (Live Preview) own save: Roll box `""` (want `15`).

The red run stays on `beae1017` (allowed by the owner: #379 touches no party, project or host file). It was not repeated on an `e79bb5b1` bundle.

## Jest
- New `test/dom/framework/draftBoxes.test.ts` (real ViewRegistry + ReadingModeBlockHost; `modify` is collected and fired by the test, BEFORE the sections show the change, as Obsidian does).
- 1 test in `pressCarry.test.ts` (click delivered after a hand-over). The existing "never a button whose typed boxes the redraw has reset" tests are unchanged and green.
- 1 D3 test in `project.test.ts`, 2 in `party.test.ts` (one is `refreshFromOutside` on a fake non-section host).

## Mutations (one per rule; 4 jest files, 242 tests each run)
Script `.../gh370-r2-impl-5q/mutate.py`, output `mutate.log`, per-mutation JSON `M01.json`..`M37.json`. Short names: DB = draftBoxes.test.

| # | mutation | red | tests that went red (short) |
|---|---|---|---|
| M01 | drop note-path check | 1 | another note with the same text |
| M02 | surface compare -> false | 2 | another view; embed inside the view |
| M03 | docId compare -> false | 1 | off the page, another document id |
| M04 | embed not its own surface | 1 | embed inside the view |
| M05 | drop second-copy check | 1 | second copy while the old stands |
| M06 | allow 2+ candidates | 1 | two cards that both qualify |
| M07 | drop `typed.size > 0` | 2 | second redraw before release; successor not built yet |
| M08 | old draft not cleared | 2 | same two |
| M09 | old boxes not put back | 1 | RV hand-over (old boxes as built) |
| M10 | no "moved" rule | 1 | two blocks swapped |
| M11 | no `readsOnce(before)` | 1 | upper of two identical deleted |
| M12 | no `readsOnce(now)` | 1 | identical block added |
| M13 | no `isDrawnFrom` | 3 | edited in place; own write + outside edit (both rows) |
| M14 | written body null at hand-over | 1 | own write + outside edit, "before reported" |
| M15 | written body null at modify | 1 | own write + outside edit, "after it" |
| M16 | doubtful place kept | 1 | identical added, typed one deleted |
| M17 | no `modify` follow | 1 | same |
| M18 | never let go after the task | 2 | one task later; off the page (stale holders) |
| M19 | let go at once | 8 | LP hand-over and 7 more DB |
| M20 | successor does not record itself | 2 | second redraw; successor not built yet |
| M21 | draft not put in the box | 15 | DB, project D3, both party, pressCarry #370 |
| M22 | emptied box is no draft | 1 | a box emptied by hand |
| M23 | tick not recorded | 11 | DB, project D3 |
| M24 | no take-over | 12 | DB, pressCarry #370 |
| M25 | `reset` does nothing | 2 | party award; project D3 |
| M26 | party `keep` removed | 4 | DB emptied box, both party, pressCarry #370 |
| M27 | party `reset` removed | 1 | party award |
| M28 | party reset before the `amount === 0` return | 1 | party award |
| M29-M33 | project `keep` removed (each of 5 boxes) | 11 each | DB, project D3 |
| M34 | Add resets nothing | 1 | project D3 |
| M35 | Add does not reset breakthrough | 1 | project D3 |
| M36 | Roll resets nothing | 1 | project D3 |
| M37 | drop `before.language === now.language` in "moved" | **0** | unguarded: each element has one alias and no draft name is shared, so no behaviour shows it |

## Differences from r1's prototype
| difference | reason |
|---|---|
| `src/`: none (squash of `136a7950`, including the `pressCarry.ts` comment) | read critically; nothing needed a change |
| 3 commits reorganised: fix + jest, lifecycle, docs | brief |
| Jest tests, `G-S370`, count 66 -> 67 (AGENTS.md, CONTRIBUTING.md, `.repo-docs/development.md`, `visual-harness/README.md`, `lifecycle-parts.mjs`, `.pin.mjs`, harness usage line) | brief |
| One row for `host/draftBoxes.ts` in `.repo-docs/architecture.md` | brief |

The line `obsidian-lifecycle.mjs` "GitHub #342 appends G-S342 (66 scenarios in all...)" keeps 66: it is history.

## Notes for r3 (inferred from the code, not measured)
- The hand-over happens in the view's constructor. If the new card then fails to mount, the draft is lost (never moved to another block).
- A view constructed but never loaded would stay in `holders`. The pipeline reaches `registry.own` / `host.addChild` right after `createView`, so only a throw in between could do it.

## Not verified
Popout window, mobile; hover preview, embeds and the pinned sidebar in real Obsidian (r1 covered them, `G-S370` does not; jest covers the embed-surface rule and a fake sidebar refresh); GitHub CI.

Drive-by fixes: none.
Follow-ups: none new (#256, focus, as r1 said).
