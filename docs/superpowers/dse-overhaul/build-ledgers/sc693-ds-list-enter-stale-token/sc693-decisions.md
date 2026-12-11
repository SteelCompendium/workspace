# SC-693 decisions ledger

Effort: `sc693-ds-list-enter-stale-token` · worktree `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token`
· plugin branch `sc693-ds-list-enter-stale-token` cut from dse `develop` @ `e783b068` · workspace `origin/main` @ `694281bb`.
Owner: Opus 5.5 ticket-owner, dispatcher session `e255a3cd-5cdb-4dc4-83be-b58e80eb1057`. Workers read THIS file, never the tracker.

## Scott's rulings (verbatim, dated)

### R1 — the ticket text (SC-693, filed by the SC-682 owner from the SC-682 r2 review; Backlog, no comments as of 2026-11-27)

Title: "DSE: Enter pressed within about 60 ms of the last typed letter picks from the `/ds` list with the old token, leaving a stray letter or inserting the wrong block"

> Typing a `/ds…` token fast and pressing Enter right after the last letter picks with the token as it was one letter earlier. The block is written over the shorter token, and the last letter is left as a stray line below it.
>
> Repro in Obsidian 1.14.4 (same before and after SC-682):
>
> 1. On an empty line type `/dssta` and let the list show (Stamina bar, Statblock).
> 2. Type `m` and press Enter less than 50 ms after it.
> 3. The Stamina bar block is inserted, and a line holding only `m` is left below it. About a second later the field-name list opens over the new block, so the next Enter writes `collapsible` instead of a new line.
>
> A worse form: type `/ds`, then `stam` and Enter in one burst. The Horizontal rule block is inserted (the row selected before `stam` was typed) and `stam` is left as a stray line.
>
> With 50 ms or more between the last letter and Enter, the pick is correct.
>
> The same gap loses text when the note changes from somewhere else while the list is open (a second pane on the same note, a file change on disk, another plugin) and Enter follows within about 60 ms:
>
> * 7 characters of the user's text on the line below were deleted and the block landed on the wrong line, or
> * Obsidian threw `RangeError: Invalid change range`. Nothing was written. (SC-682 makes the list close in this case too.)
>
> Expected: a pick writes over the token as it is in the note at the moment of the pick, or writes nothing.
>
> Decision needed when this is picked up: when the token changed since the list was drawn, should the pick (a) use the new token if the selected row still matches it, or (b) close the list and write nothing, so the user presses Enter again on the refreshed list?

Agent notes (verbatim): see the ticket; the reviewer's prescribed guard and probe shapes are in
`docs/superpowers/dse-overhaul/build-ledgers/sc682-ds-list-picked-row/sc682-r2-review-report.md`
(MEDIUM-1, MEDIUM-2) — read those two findings in full.

### ~~R2 — the (a)/(b) decision: PENDING~~ superseded by R2 (2026-12-10) below

~~(asked on the ticket 2026-11-27, comment `sc693-comment-ask.md`; ticket In Progress + Needs Review). The ask names "Choice 1" = O1 below (recommended) and "Choice 2" = (b).

### R2 — Scott, 2026-12-10, in the dispatcher session (relayed verbatim by the dispatcher): "sc-693: 1"

Choice 1 of the ask comment = O1 below (the built policy). O1 is now Scott-ruled, not provisional.

## Owner calls (2026-11-27; not Scott rulings — they implement R1, pending R2)

- **O1 — provisional policy (recommended to Scott as "option 1"; may be switched by R2).** At the top of every
  `/ds` pick, re-derive the token at the editor's CURRENT cursor (re-run the trigger logic) and compare with the
  stored context:
  - unchanged (same start/end/query, and `editor.getRange(start,end) === '/ds' + query`, `end` inside the doc) → write as today;
  - changed, and the picked (highlighted) element still matches the fresh query under the same filter
    `getSuggestions` uses → write that element over the FRESH range;
  - changed, picked element no longer matches → write the FIRST row the list would show for the fresh query
    over the fresh range;
  - no token at the cursor any more, or the fresh query matches nothing → write nothing, close the list.
  If Scott picks (b): any change → close, write nothing. Implement the policy as one small, isolated decision
  function so a switch is a few lines.
- **O2 — external-edit safety (both policies).** A pick never writes at a range that no longer holds the token:
  the fresh range is always used, or nothing is written. No user text deleted; no uncaught `RangeError`.
  `this.close()` runs on every path, including a throw (`finally`).
- **O3 — refused picks unchanged.** SC-687's refusal (one Notice, token left as typed, list closed) and SC-682's
  close-after-pick behaviour must not change.
- **O4 — the in-block field-name list.** `DsSchemaSuggest.selectSuggestion` (`src/authoring/schemaSuggest.ts`,
  SC-679) writes the same way. Prove with a red e2e test whether it has the same window (type a key prefix,
  one more letter + Enter with no gap). If red, apply the same guard with the same policy. If green, report the
  measurement and leave the code alone.
- **O5 — tests.** e2e tests in the real-Obsidian driver must be red on `e783b068` and green on the branch:
  `performActions([keyDown m, keyUp m, keyDown Enter, keyUp Enter])` with no pause (the SC-682 reviewer's shape),
  both repro forms from R1, Live Preview and Source, then assert the exact note text and that no list is on screen.
  External-edit forms (second-pane / `vault.process` / page-side `replaceRange` shifting the token, then Enter at
  once) assert no text lost and no page error. jsdom unit tests for the decision function.
- **O6 — out of scope.** SC-676 (its `test.failing` markers stay), SC-679 behaviour beyond O4, `blockInsert.ts` /
  `fenceScan.ts` behaviour.

## Finding rulings (owner, 2026-11-27, on the r2 review)

- **LOW-1** (second Enter within ~45 ms of a stale pick still opens the key list): FOLD into r3, with the
  reviewer's prescribed fix (empty-query schema trigger within ~150 ms of a stale pick in that editor = leftover)
  and its e2e pin.
- **LOW-2** (refused pick in a burst reopens the `/ds` list; second Notice on the next Enter; same on base): FOLD
  into r3 with the prescribed fix (`isPickLeftover` in `DsElementSuggest.onTrigger`) and a burst e2e of AUTH-I40's
  shape. SC-687's contract ("one Notice, list closed") then holds on the burst path too.
- **LOW-3a/b/c** (untested `sameList` guard; value-list jsdom test green on base; settled `/ds` pick marks nothing
  unpinned): FOLD — add the three tests the reviewer specified.
- **INFO-5** (changelog "a second or more" loose; boundary ~60 ms): FOLD, reword plainly.
- INFO-1/4/6: no action. INFO-2/3: consistent with the policy as put to Scott (choice 1: "If no block matches the
  full token, nothing is written and the list closes"); no action unless R2 changes it.

- r3 follow-up "SET-X03 flake rate": DROP for this ticket — known SC-657 flake (`--element=settings` alone 80/82, 0 failed); no authoring test failed in any run.

- **r4 LOW-1** (`schemaSuggest.ts:95` value-list "early" check suppresses no leftover; it only hides a value list the
  user typed for, `mod` then `e, Enter, ':', ' '` burst): FOLD into r5 — drop that line, keep the key-list check,
  and pin it with a test that is red with the line present (the value list opens).
- r4 INFO-1 (`x`+Backspace in the same burst within 150 ms shows no list; same class as r2 INFO-1(i)), INFO-2
  (user-driven reopen, correct): no action.

## Base moved (dispatcher message, 2026-11-27, during r6)

dse `origin/develop` moved to `17187e4c` (was `e783b068`); SC-706 landed there (sync code `src/data` + tests,
`styles.css` unchanged). Workspace `origin/main` is `841989ac`. New baselines: jest 15018 passed / 2 skipped fresh;
lifecycle 64/64; e2e `OBSIDIAN-E2E done: 936/956 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs`; shots 636,
freeze 280/280, parity 0 / 0 / 24. "Rebase onto `17187e4c` before you report land-ready."
Owner call **O7**: r6 finishes its delta review without the full e2e; then r7 (author) rebases plugin onto
`17187e4c` and the superproject onto `841989ac`, re-runs the full battery; r8 a scoped range-diff check by a
non-author.

## Rounds

| Round | Worker | Type | Status |
|---|---|---|---|
| r1 impl | ab4bf2ca3afd5a269 | orchestration:implementer | DONE 2026-11-27: plugin `7a466514`, superproject `0b3446ee`; O1 policy in `src/authoring/stalePick.ts`; O4 red on base (K17) so schemaSuggest fixed too; added leftover-trigger suppression (`markPicked`/`isPickLeftover`); 11/12 new e2e red on base; jest 15016/2 skipped (no cache), lifecycle 64/64, e2e `941/962 ok, 0 failed, 21 known-bug, 540/540 pairs`, styles.css identical; report `sc693-r1-impl-report.md` |
| r2 review | a7b299e2209585ebe | orchestration:reviewer | DONE 2026-11-27: LAND-READY at `7a466514`; 0 CRIT/HIGH/MED, 3 LOW, 6 INFO; 11/12 new e2e red on base; e2e `941/962 ok, 0 failed, 21 known-bug, 540/540`; styles.css identical; report `sc693-r2-review-report.md` |
| r3 fix | ab4bf2ca3afd5a269 (resume, author) | orchestration:implementer | DONE 2026-11-27: plugin `4464beb6`, superproject `cd20bd01`; `pickLeftover` exact/early (150 ms); 5 new e2e (S29/S30, K18/K19, I43) red on r1 head and base; M3/M4 killed; jest 15023/2 skipped, e2e run 3 `946/967 ok, 0 failed, 21 known-bug, 540/540` (runs 1-2 had only SC-657 SET-X03/X04 flakes), styles.css identical; report `sc693-r3-fix-report.md` |
| r4 scoped re-review | a7b299e2209585ebe (resume; not the author) | orchestration:reviewer | DONE 2026-11-27: LAND-READY at `4464beb6`; 1 new LOW (value-list early check hides a typed-for value list), 2 INFO; LOW-1/LOW-2 shapes 38/38 clean; 5 new e2e red on r1 head and base; e2e `--element=authoring` 133/133; styles.css identical; report `sc693-r4-rereview-report.md` |
| r5 fix | ab4bf2ca3afd5a269 (resume, author) | orchestration:implementer | DONE 2026-11-27: plugin `9c057400`, superproject `091d7093`; value-list early check removed; new jsdom + e2e AUTH-G23/G24 red on `4464beb6`; jest 15024/2 skipped, e2e `--element=authoring` 135/135; styles.css identical; full e2e NOT run; report `sc693-r5-fix-report.md` |
| r6 scoped re-review | a7b299e2209585ebe (resume; not the author) | orchestration:reviewer | DONE 2026-11-27: LAND-READY at `9c057400`, 0 findings, 1 INFO; G23/G24 red on `4464beb6`; full e2e (old base) `948/969 ok, 0 failed, 21 known-bug, 540/540`; styles.css identical; report `sc693-r6-rereview-report.md` |
| r7 rebase + full battery | ab4bf2ca3afd5a269 (resume, author) | orchestration:implementer | DONE 2026-11-27: plugin `9305c059` on `17187e4c` (range-diff 9/9 `=`, no conflicts), superproject `45f69e71` on `ddda07ec` (CHANGELOG conflict kept both); jest 15052/2 skipped (+34), lifecycle 64/64, e2e `955/975 ok, 0 failed, 20 known-bug, 540/540`; styles.css identical to `17187e4c`; report `sc693-r7-rebase-report.md`; local safety branches `sc693-pre-rebase-r7` in plugin + superproject |
| r8 rebase check | owner (git-only) | — | DONE 2026-11-27: owner verified plugin range-diff 9/9 identical, pointer = `9305c059`, superproject diff = CHANGELOG bullet + pointer, both trees clean, no AI trailers. Content was reviewed at r2/r4/r6; no separate re-review dispatched (O7's r8 satisfied by the identity range-diff). |

**State 2026-11-27: land-ready on gates and review; HELD on R2 (Scott's 1/2 answer).** → R2 = 1 (2026-12-10).

## Base moved again (dispatcher, 2026-12-10)

dse `develop` → `545a4804` (SC-692, SC-707 landed). Baselines: jest 15101/2, lifecycle 64/64, e2e `949/969 ok, 0 failed, 20 known-bug, 540/540 pairs`, shots 636, freeze 280/280, parity 0/0/24.

| r9 rebase + battery | ab4bf2ca3afd5a269 (resume, author) | orchestration:implementer | DONE 2026-12-10: plugin `19add5b9` on `545a4804` (conflicts in `schemaSuggest.ts`, schema-suggest e2e, README; `listKind(mode)` replaces `JSON.stringify(this.mode)`; e2e ids renumbered K22..K24, I51), superproject `795906e0` on `4726f091`; jest 15135/2 (+34), lifecycle 63/64 (G-S112 red, also on clean base), e2e `968/988 ok, 0 failed, 20 known-bug, 540/540`; styles.css identical; report `sc693-r9-rebase-report.md` |
| r10 scoped re-review | a7b299e2209585ebe (resume; not the author) | orchestration:reviewer | RUNNING 2026-12-10: conflict resolutions, `listKind`, nested key lists, G-S112 on base |

## Base moved again (dispatcher, 2026-12-10, during r10)

dse `develop` → `1c7e9c73` (SC-694: Sync keeps an edited compendium note). Workspace main `ca49e16e`. Baselines at
`1c7e9c73` (SC-694 owner): jest 15116/2; lifecycle **63/64** — G-S112 fails in all 7 cells on clean `545a4804` and
`17187e4c` too, filed **SC-719**, outside any branch; e2e `951/970 ok, 0 failed, 19 known-bug, 540/540`; shots 636,
freeze 280/280, parity 0/0/24. Dispatcher: rebase onto `1c7e9c73` before land-ready, and bring the worktree's `v2` and
`steelCompendium.github.io` checkouts up to their pins so `wt-finish` does not see them dirty.
Owner call: r10 drops the G-S112 item; r11 (author) rebases after r10's verdict.

- r11 follow-up (CTR-U01/W01/W02 duplicate e2e ids on `origin/develop`): not this branch; relay to the dispatcher (likely the SC-672/counter owner's area) — no ticket from this owner unless the dispatcher asks.

## r10 review (2026-12-10): FIX-NEEDED, LOW only — rulings (owner)

- **r10 LOW-1** (SC-707 nested key lists / nested enum reopen over the block on a second Enter within ~30 ms of a fast
  nested pick; next Enter writes `name`): FOLD into r11 — the reviewer's measured fix, verbatim: "add
  `if (leftover === 'early' && query === '') return null;` right after `const query = nestedKey![3];`" (`schemaSuggest.ts:160-162`),
  plus pins: a jsdom copy of the r3 early-window test on the hero note, and an e2e `m, Enter, Enter` burst in a hero entry, LP and
  Source. Consistency with r2 LOW-1 (top-level list).
- **r10 LOW-2** (AUTH-S22 failed once at loadavg 23: the list had already refreshed to no rows, so Obsidian's own Enter added a new
  line): FOLD — S22 and S23 accept the token as typed with or without one trailing new line (both are correct outcomes: nothing
  written by the plugin). They must stay red on `e783b068`.
- r10 INFO-1 (`listKind` vs `JSON.stringify`): accepted, no action.
- r10 INFO-2 (G-S112 persistently red on Obsidian 1.16.1, which self-updated 2026-12-09; green on 1.15.1; product correct, only the
  scenario's CRLF-stray-break precondition fails): already filed as SC-719 by others; relay the diagnosis to the dispatcher for
  SC-719, no action on this branch.

| r10 scoped re-review | a7b299e2209585ebe | orchestration:reviewer | DONE 2026-12-10: FIX-NEEDED (LOW-1, LOW-2), INFO-1/2; SC-693 tests 1/19 ok on `545a4804` (S24 by design); SC-692 I43..I50 green; jest authoring 1198/1198; e2e authoring 147/148 (S22 under load); report `sc693-r10-rereview-report.md` |
| r11 fix + rebase + battery | ab4bf2ca3afd5a269 (resume, author) | orchestration:implementer | DONE 2026-12-10: plugin `d767e92a` on `1c7e9c73` (range-diff 12/12 `=`), superproject `4a711106` on `3e77ecd2`; v2 + github.io brought to pins (`submodule status` no drift); LOW-1 fix + K25/K26 + jsdom red on `19add5b9`; S22/S23 still red on base; jest 15151/2, lifecycle 63/64 (G-S112 only), e2e full run 1 `970/991 ok, 2 failed (SET-X03/X04, SC-657 flake), 538/540`, settings alone 80/82 0 failed, authoring 150/150; 4 more full runs aborted under host load 12-28; styles.css identical; report `sc693-r11-rebase-report.md` |
| r12 scoped re-review + full e2e | a7b299e2209585ebe (resume; not the author) | orchestration:reviewer | stopped by the 5-hour usage limit 2026-12-10 before the full e2e; resumed 2026-12-11 (no leftover sc693 processes, trees clean, load ~1.5) → DONE 2026-12-11: code LAND-READY at `d767e92a`, 0 findings; K25/K26 + jsdom red on `19add5b9`, S22/S23 still red on `545a4804`; nested probe 59/59 clean; range-diff 12/12 `=`; jest authoring 1199/1199; styles.css identical. Full e2e NOT clean: run 1 env-fail at load 21 (128 did not run); run 2 `959/991 ok, 13 failed` at load 36-50 (AUTH-C12, INIT-W09/W10, SYNC-M01..M09/M28 — none in the branch's area); the 13 alone `13/13 ok`. Report `sc693-r12-rereview-report.md` |
- Dispatcher rule (2026-12-11, all owners): every FULL e2e or lifecycle run holds `flock /tmp/dse-full-gate.lock …` (`/home/linuxbrew/.linuxbrew/bin/flock`); single-test/element reruns don't.

## Base moved again (dispatcher, 2026-12-11)

dse `develop` → `48b4c2c5` (SC-419 docs rewrite, 61 commits). Workspace main `0dc852c5`. "Rebase onto 48b4c2c5 BEFORE r13, so the
one clean full e2e runs on the head that lands." Baselines (SC-419 owner): jest 15144/1 (shots cache); e2e 950/970, 1 failed
(INIT-W10 load flake, passes alone), 19 known-bug, 540/540; lifecycle 63/64 (G-S112 = SC-719); shots 636, freeze 280/280, parity
0/0/24. New footgun SC-725: G-S97 fails in any worktree once `npm run docs-shots` ran there — move `demo-vault/DS Compendium` and
`demo-vault/Harness` aside before lifecycle, back after. flock rule still applies.

## Base moved again (dispatcher, 2026-12-11, during r13)

dse `develop` → `c4e67a05` (SC-691 landed; new MONT-S08..S21). Workspace main `0408feb6`. Baselines (SC-691 owner): jest 15171/1;
e2e `965/984 ok, 0 failed, 19 known-bug, 549/549 pairs`; lifecycle 63/64 (G-S112 = SC-719, SC-725 workaround applied); shots 636,
freeze 280/280, parity 0/0/24. r13 retargeted by SendMessage to `c4e67a05` / `0408feb6`; expected e2e ≈ `986/1005 ok, 0 failed,
19 known-bug, 549/549`.

## Base moved again (dispatcher, during r13)

dse `develop` → `bcaf10bc` (SC-653 landed). Workspace main `4f85564f`. Baselines (SC-653 owner): jest 15221/1; e2e (at `78cdd364`)
`978/994 ok, 0 failed, 16 known-bug, 553/553`; lifecycle 63/64 (G-S112 = SC-719; G-S59 under load = SC-727); shots 636, freeze
280/280, parity 0/0/24. r13 retargeted to `bcaf10bc` / `4f85564f`; expected e2e ≈ `999/1015 ok, 0 failed, 16 known-bug, 553/553`.

| r13 rebase + landing battery | ab4bf2ca3afd5a269 (resume, author) | orchestration:implementer | DONE 2026-12-11: plugin `a6dc9321` on `bcaf10bc` (range-diff 12/12 `=` vs `d767e92a`, no conflicts), superproject `2a51b01e` on `ef423a9c` (pointer conflicts only); submodules at pins, trees clean; jest 15255/2 fresh (+35; one SC-699 jsdom flake in a first run, green on re-run and on base alone); lifecycle 63/64 (G-S112 only); full e2e under the lock `999/1015 ok, 0 failed, 16 known-bug, coverage: 553/553 pairs`; styles.css identical to `bcaf10bc`; report `sc693-r13-rebase-report.md`. Owner re-verified heads, ancestry, range-diff, gate summary lines, no AI trailers. |

**State 2026-12-11: LAND-READY — plugin `a6dc9321` on dse `bcaf10bc`, superproject `2a51b01e` on `ef423a9c`. Reported to the dispatcher.**

## Close-out (2026-12-11)

- **Landed** (dispatcher): dse `develop` at `a6dc9321`; workspace merge `3009f093`, bookkeeping `e2651431`. Worktree removed. Ledger
  preserved at `docs/superpowers/dse-overhaul/build-ledgers/sc693-ds-list-enter-stale-token/`; dse-verify CURRENT updated (incl. the
  SC-719 Obsidian 1.16.1 note and the CTR-U01/W01/W02 duplicate-id note).
- **SC-693 → Done** (convention for landed DSE bug fixes, e.g. SC-694, SC-650, SC-701). Landed note posted (`sc693-comment-landed.md`,
  `sc693-post-4.log`).
- **SC-719**: the r10 INFO-2 diagnosis (Obsidian self-update to 1.16.1 on 2026-12-09; green on 1.15.1; product correct; only the
  scenario's stray-line-break precondition fails) posted there (`sc693-comment-sc719.md`, `sc693-post-5-sc719.log`). Its state left
  as is (Backlog).
- **Left for the dispatcher/Scott:** local superproject backup branches `sc693-pre-rebase-*` in the workspace repo (never pushed);
  safe to delete. Duplicate e2e ids CTR-U01/W01/W02 on `develop` (noted in dse-verify; no ticket filed by this owner).
- No deferred findings from this effort: every LOW across r2/r4/r10 was fixed in-branch; no Backlog tickets filed.
