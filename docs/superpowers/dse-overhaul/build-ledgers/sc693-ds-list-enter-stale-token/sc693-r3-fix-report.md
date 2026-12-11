# SC-693 r3 fix report

**Executive summary**
- VERDICT: DONE. Plugin `4464beb6` (r1 head was `7a466514`; commits `4a009dcb` tests, `b6e2a82b` fix, `4464beb6` changelog), superproject `cd20bd01` (on `0b3446ee`). Nothing pushed, no tag, no AI trailers.
- LOW-1 fixed: `markPicked` records `performance.now()`; new `pickLeftover(editor, cursor)` returns `'exact'` (note + cursor as the pick left them), `'early'` (note changed but < `EARLY_MS` = 150 ms after the pick) or `null`. `DsSchemaSuggest.onTrigger` returns null for `'exact'`, and for `'early'` when the query is empty (key and value contexts). Pinned by AUTH-S29, S30 (`/dssta`, `m`+Enter+Enter, LP / Source) and AUTH-K18, K19 (`max_sta`, same burst).
- LOW-2 fixed: `DsElementSuggest.onTrigger` returns null on `'exact'` after the fence check. Pinned by AUTH-I43 (AUTH-I40's shape, `/dscounte` then `r`+Enter burst: exactly one Notice, token kept, no list for 2 s, the next Enter a plain new line with no second Notice).
- LOW-3 a/b/c added in jsdom (b replaced r1's green-on-base value test); INFO-5 reworded in both changelogs.
- Red first: all 5 new e2e red on the r1 head src (`7a466514`) with "a suggestion list is on screen" and red on `e783b068`; 16 jsdom red on base. Mutants M3 and M4 now killed (measured).
- Gates: tsc (+`-p e2e`) clean, lint clean, jest `15023 passed, 2 skipped` (r1 15016 + 7), e2e full `OBSIDIAN-E2E done: 946/967 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs` on the third full run (two earlier full runs each failed only SET-X03 and SET-X04, see 4), styles.css sha256 identical to a clean `e783b068` build. Lifecycle carried (r1 64/64; `src/` diff is `src/authoring/*` only).

## 1. Code

- `src/authoring/stalePick.ts`: `isPickLeftover` replaced by `pickLeftover` returning `'exact' | 'early' | null`; mark is `{cursor, text, at, changed}`. A non-exact call sets `changed` (typing the note back to the marked text never revives `'exact'`), returns `'early'` inside `EARLY_MS`, otherwise deletes the mark. Only stale picks mark (unchanged from r1).
- `schemaSuggest.ts`: `leftover === 'exact'` -> null (as r1, same place); `leftover === 'early'` and an empty query -> null at the enum and the key return sites (a letter typed gives a non-empty query, so a real list still opens).
- `suggest.ts`: `if (pickLeftover(editor, cursor) === 'exact') return null;` right after the fence check in `onTrigger`. A refused stale pick already marks (it calls `markPicked` after `insertBlock`, whatever it returned), so the refused burst path is covered by this one line.
- Not done and not asked: `'early'` is not applied to `/ds` triggers (a `/ds` token cannot be the leftover of a key pick).

## 2. Tests

e2e (real Obsidian 1.14.4, `typeThenEnter(text, credit, enters)` now takes an Enter count; one W3C key action):

| Id | Shape | r1 head `7a466514` | `e783b068` | r3 head |
|---|---|---|---|---|
| AUTH-S29 / S30 | LP / Source `/dssta`, `m`+Enter+Enter: block, one new line (cursor line 4), 2 s with no list | red (9-row key list on screen) | red (stray `m` line) | green |
| AUTH-K18 / K19 | LP / Source `max_sta`, `m`+Enter+Enter: `max_stamina`, one new line (cursor 2:0), no list | red (key list on screen) | red (a stray `m` where the new line should be) | green |
| AUTH-I43 | refused in properties, `/dscounte` then `r`+Enter burst, then Enter | red (`/ds` list, Counter row, stays) | red (same) | green |

Logs: `red1-e2e-r1head.log` (0/5 ok), `red2-e2e-base.log` (0/5 ok), in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r3-fix/`. Failure text asserted before the 2 s no-list sampling where the text is the point (S29, K18: the text passed on the r1 head and the list was the failure).

jsdom (all in the existing files, +7 net): `stalePick.test.ts` (+3 `pickLeftover` tests: early inside 150 ms and `'early'` stays; null and dropped at 150 ms; exact however late, with `performance.now` mocked; the r1 four were renamed to the new API); `schemaSuggestMatrix`: LOW-3a key list drawn for `mod`, note now `mode:`, pick `mode` -> nothing written, `close()` once; LOW-3b `mode: ` drew the list with `power-roll` highlighted, `o` typed, pick -> `mode: opposed`; LOW-3c a settled `/ds` pick marks nothing (the key list opens on the new block); early-window test through `onTrigger` (empty query inside the window null, a typed letter a list, empty query after the window a list); `dsSuggestMatrix`: a stale refused pick (4-space block under a list item) leaves `onTrigger` null on the unchanged note and non-null on another editor. Base red log: `red-jest-base.log` (`Tests: 16 failed, 149 passed` over the two suites, including LOW-3a and LOW-3b; LOW-3c is a mutant killer and is green on base by nature). Red on the r1 head: `red-jest-head.log` (9 failed: the LOW-1 and LOW-2 tests and the renamed-API tests).

Mutants (branch, jsdom, `mutant-m3.log`, `mutant-m4.log`): M3 (`/ds` marks settled picks too) -> 1 failed (LOW-3c); M4 (`sameList = true`) -> 1 failed (LOW-3a). Both restored (`git status` clean).

## 3. Docs

Both changelog bullets: "Picks made a second or more after the last letter are unchanged." replaced with "A second Enter right behind the pick adds a new line and no longer opens the field-name list over the block, and a refused pick no longer brings the `/ds` list back. A pick made after the list has caught up with your typing (about 60 ms after the last letter) works as before."

## 4. Gates

| Gate | Result | Log |
|---|---|---|
| tsc incl. `tsc -p e2e` / lint | clean / clean (`g.rc`) | `g.tsc.log`, `g.lint.log` |
| jest full | `Tests: 2 skipped, 15023 passed, 15025 total` (no shots cache; r1 was 15016) | `full-jest.log` |
| e2e full, run 3 | `OBSIDIAN-E2E done: 946/967 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs` (r1 941/962 + 5) | `e2efull3.log` |
| e2e full, runs 1 and 2 | each `944/967 ok, 2 failed, 21 known-bug, coverage: 538/540`: only SET-X03 ("timed out waiting for the picker to filter to Settings/token.svg") and SET-X04 (data.json left differing by X03's failure). Both are the documented SC-657 flakes (e2e README); `--element=settings` alone is `80/82 ok, 0 failed, 2 known-bug`; run 3 on the same code is green. No authoring test failed in any run. | `e2efull.log`, `e2efull2.log`, `set1.log` |
| styles.css sha256 | branch `50436d6ba738d5cf7411181f3305c861e321abed761e7168206b0d4c50e37e98` = clean `e783b068` build (r1's `base-export`) | (sha256sum) |
| shots / freeze / parity, lifecycle | carried: no CSS or rendering file in `git diff --stat e783b068 HEAD` (src/authoring, tests, e2e, changelogs only); lifecycle 64/64 from r1, no lifecycle scenario references the suggesters | r1 report |

## 5. Drive-by fixes
None.

## 6. Follow-ups
- SET-X03 failed in 2 of 3 full runs on this host today (load average 5-11 from other sessions). It passes alone and in run 3. Owner may want to note the rate against SC-657.
- INFO-1 (i)/(ii) of the r2 review stay as accepted: the mark hides a list only when the first trigger after the pick sees the exact text and cursor the pick left.

## 7. Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r3-fix/`: `red1-e2e-r1head.log`, `red2-e2e-base.log`, `red-jest-head.log`, `red-jest-base.log`, `green-jest-authoring.log`, `mutant-m3.log`, `mutant-m4.log`, `full-jest.log`, `g.tsc.log`, `g.lint.log`, `e2efull.log`, `e2efull2.log`, `e2efull3.log`, `set1.log`; scripts `e2e-only.sh`, `jest-sub.sh`, `tsc-lint.sh`, `full-jest.sh`. Bundles: `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token/draw-steel-elements/e2e/.out/` (git-ignored).
