# SC-693 r2 independent review: a `/ds` or key-list pick right after an edit

**Executive summary**
- VERDICT: **LAND-READY** (under the provisional O1 policy; R2 is still PENDING in the ledger). Plugin `7a466514` on base `e783b068`, superproject `0b3446ee`. No regression found. Every R1 repro and every O2 outside-edit shape now writes over the token as it is, or writes nothing, with no text lost and no error.
- Counts: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 3 · INFO 6. LOW-1 and LOW-2 are leftovers that also happen on base, narrower now. LOW-3 is test gaps.
- Gates, measured by me: tsc + `tsc -p e2e` clean · lint clean · jest `15014 passed, 4 skipped` in a `/tmp` scratch worktree. The 2 extra skips are `token-coverage.test.ts` skipping by location, which I measured alone as 2 skipped / 7 passed. That makes it 15016 / 2 in a real worktree, the same as r1 · e2e full `OBSIDIAN-E2E done: 941/962 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs` · `styles.css` sha256 `50436d6b…7e98` on both the head and the base build, so shots 636 / freeze 280/280 / parity 0/0/24 carry · lifecycle not re-run (INFO-6).
- Vacuity: e2e on the `e783b068` src: `1/12 ok, 11 failed`. Only AUTH-S24, the settled pin, is green, by design. jsdom touched suites on base: 12 failed, and the `stalePick` suite fails to import. Two SC-693-titled tests are green on base: the "unchanged token" pin (by design) and the value-list case (LOW-3).
- Real-Obsidian probes: 262 cases × 2 builds, LP and Source, the list sampled every 3 ms for 1.8 s, notices and `error` / `unhandledrejection` / `console.error` captured. Head: 0 page errors and 0 Notices outside the refusals. Base: 2 RangeErrors, 7-character deletions, and stray letters. Scaffold bytes on the unchanged path match base for 13/13 elements × 2 modes.
- Leftover suppression (`markPicked` / `isPickLeftover`): it is needed, because removing it reddens AUTH-S18..S21 and K17. It does not leak across panes or a plugin reload. SC-679's pinned `onTrigger` is intact. It can only hide a trigger that sees the exact note text and cursor the pick left (INFO-1).

## Findings

### LOW-1: a second Enter within about 45 ms of the stale pick still opens the key list over the new block (narrowed; on base it opened at any gap)
- Where: `src/authoring/stalePick.ts:72-78`. `isPickLeftover` matches only the exact note and cursor the pick left.
- Measured, real Obsidian, LP and Source: `/dssta` with the list up, then one W3C action `m, Enter, <g ms>, Enter`.
  - g = 10 / 30 / 45 ms: the key list (9 rows, `collapsible` selected) is on screen 1.8 s later. The next Enter would write `collapsible`.
  - g = 60 / 80 / 120 ms: clean.
  - The same happens for `/ds` + `stam`, Enter, 20 ms, Enter and for the key list (`max_sta`, `m`, Enter, 20 ms, Enter).
  - A CDP Enter held with no repeat delay (F1) wrote `collapsiblemax_stamina: 20` in LP.
  - A realistic hold (repeats after 300 ms, every 33 ms) is clean on head (`R2:held-real-300-4x33`). On base that hold writes `collapsible` into the block, and so do all g ≥ 45 ms.
- Cause: Obsidian's deferred trigger for the last typed letter fires about 55-60 ms after the letter. It runs with the "typed" flag, so it may open a closed list. When a second key changes the note first, the state no longer matches the mark and the empty-prefix key trigger is honoured.
- Reachability: two Enters within about 45 ms of the last letter. That is rare for a human; a realistic key-repeat hold is outside the window.
- Prescribed fix (owner's call; accepting it as a residual is reasonable): also treat a schema trigger as a leftover when its query is empty and it comes within about 150 ms of a stale pick in that editor. Typing cannot make an empty key prefix at a line start. In code: record `performance.now()` in `markPicked` and check `query === '' && now - t < 150` alongside the exact match. Pin it with an e2e `['m', 'Enter', 'Enter']` burst plus `expectNoList(2000)`.

### LOW-2: a refused pick made in a burst reopens the `/ds` list, and the next Enter gives a second Notice (same on base)
- Where: `src/authoring/suggest.ts:37-48`, where `DsElementSuggest.onTrigger` has no leftover check, and `suggest.ts:84-85`, where `markPicked` runs even when `insertBlock` returned `false`.
- Measured, LP and Source, identical on base:
  - Shape: the 4-space block under a list item (`- item\n    ```ds-ct\n    name: \n    ```\n`), with `/dsc` typed, then a burst of `t` + Enter.
  - Result: one Notice and the token kept, as SC-687 requires. But the `/ds` list (Counter, Characteristics) is back on screen at 60-64 ms and stays. A later Enter shows a second Notice.
  - Properties in Source (`/dscounte`, then `r` + Enter) does the same.
  - A settled refusal is correct: one Notice, list closed.
- Status: SC-687's contract ("one Notice, list closed") holds on the settled path only. O3 ("must not change") is met, because base behaves the same.
- Prescribed fix: add `if (isPickLeftover(editor, cursor)) return null;` to `DsElementSuggest.onTrigger` after the fence check. A refused pick leaves the note and cursor exactly as marked, so the leftover trigger is suppressed there too. Pin it with a burst e2e of AUTH-I40's shape. Or file it as a follow-up.

### LOW-3: three behaviours have no failing test
- (a) The `sameList` guard in `schemaSuggest.ts:98-102` (a key list that became a value list writes nothing). Mutant M4 (`sameList = true`) survives all 231 tests in the touched suites. It is reachable only with ds-roll's enums (gate on). Predicted, not measured: `mod` with the key list up, then a burst of `e:` + Enter, would write a value from a key pick without the guard. Add a jsdom test: key list drawn for `mod`, editor now `mode:`, pick `mode`; nothing is written and the list closes.
- (b) `schemaSuggestMatrix` "a value: one letter typed after the list drew" is green on base, because SC-688's whole-word extension covers it. So no value-list test pins SC-693. A shape that tells the builds apart, measured in real Obsidian with the gate on:
  - `mode: ` (4 rows, `power-roll` highlighted), then a burst of `o` + Enter.
  - Base writes `mode: power-roll`; head writes `mode: opposed` (V1).
  - Use this shape in the jsdom value test.
- (c) Mutant M3 (`/ds` marks settled picks too) survives jsdom. No test pins "a settled `/ds` pick marks nothing". The schema equivalent, M2, is killed by SC-679's test.
- Mutant table (jsdom, touched authoring suites, 231 tests):
  - Killed: M1 (no leftover check, 2 failures), M2, M5 / M6 (`close()` not in `finally`), M7, M8 (8 failures), M10, M11.
  - Survived: M3, M4, and M9. M9 is equivalent; see INFO-4.
  - e2e on the M1 bundle: AUTH-S18, S19, S20, S21 and K17 red ("a suggestion list is on screen"); S25-S28 green, because outside edits leave no typed trigger.

### INFO
- **INFO-1, the leftover suppression probed (brief §6).** The mark has no timer. It is deleted by the first schema `onTrigger` on a non-fence line that sees a different text or cursor in that `Editor`; a match keeps it. Measured, LP and Source, stale pick against settled pick:
  - Typing right after the pick opens the list as usual (`r`: recoveries rows at 63 ms).
  - `x`, 200 ms, Backspace opens the list on both builds.
  - Undo then retyping `/dsstam` gives a list and a correct pick.
  - Undo / redo, and arrowing away and back, work as on a settled pick.
  - A plugin disable / enable clears the mark: the list opens as on a settled pick.
  - Cursor moves never trigger.
  - A second pane is a separate `Editor` (WeakMap key), so nothing leaks.
  - It hides a list only when the first trigger after the pick sees the exact text and cursor the pick left:
    - (i) An edit and its reversal inside one trigger window: `x`+Backspace burst (H2), or Backspace+`a` after a key pick (H9). The settled pick shows a list there.
    - (ii) The same leaf switched to another note with identical text, cursor at the same spot (H6). The `Editor` object is reused across notes; measured `sameEditor: true`.
  - Neither is a list anyone asks for. SC-679's `onTrigger` pin is intact: M2 kills it, and settled schema picks mark nothing.
- **INFO-2 (input for R2):** in a burst that ends where nothing matches, the note is right but the Enter adds no new line; the settled oracle adds one. Cases: no match (`/dsstax`), every letter backspaced (`/dsstam` + 7 Backspaces + Enter), a key no match (`max_stazz`), and a key list that became a value context (`max_sta` + `mina:` + Enter). This follows O1 ("write nothing, close the list"), and choice 2 would do the same.
- **INFO-3 (input for R2):** a token rewritten from outside with the list up (`/dsstam` → `/dsskills`, Enter at once, G8) writes the Skills block. That is the "first row for the fresh query" rule. Under (b) nothing would be written. Base wrote the Stamina bar over the wrong range and left `ls`.
- **INFO-4:** M9 (compare `/ds` rows by identity instead of `id`) is equivalent: `getSuggestions` returns the same registry objects. M7 is killed only by the pure `decideStalePick` unit test; no `selectSuggestion`-level test keeps an arrowed row. Real Obsidian does it right:
  - `/dsst`, ↓ to Statblock, then `a` + Enter writes Statblock (C1).
  - `/dssta`, ↓ to Statblock, then `m` + Enter writes the Stamina bar (C2).
  - Key list `c`, ↓ to `collapse_default`, then `ur` + Enter writes `current_stamina` (K3).
- **INFO-5:** the changelog line "Picks made a second or more after the last letter are unchanged" is true but loose. I measured the boundary at about 60 ms; gap ≥ 60 ms behaves as before. Something like "a moment later" would fit. Optional.
- **INFO-6:** I did not re-run lifecycle. The `src/` diff is `src/authoring/{suggest,schemaSuggest,stalePick}.ts` only, and no lifecycle scenario references the suggesters (`grep` of `obsidian-lifecycle.mjs`: 0 hits). r1's 64/64 carries.

## Brief sections, checked

1. **Vacuity.** e2e AUTH-S18..S28 and K17 on the `e783b068` src: `1/12 ok, 11 failed`. The failures match the ticket:
   - stray `m`;
   - Horizontal rule plus stray `stam`;
   - `ds-hr` plus stray `zzzq`;
   - `Outro l` deleted;
   - `` ```m ``;
   - `max_staminam`.

   jsdom on base: 12 failed plus the `stalePick` import failure (LOW-3 (b) covers the one SC-693 value test that is green on base).
2. **O1 in real Obsidian, Live Preview and Source**, head against base:
   - Gaps: `/dssta` + `m` + Enter and `/ds` + `stam` + Enter at 0 / 20 / 40 / 60 / 100 / 200 ms. Head writes the exact Stamina scaffold every time, cursor 3:0, no list in any 3 ms sample, no Notice, no error. Base is wrong at 0-40 ms.
   - Highlighted rows moved with ArrowDown: see INFO-4.
   - No match: `/dszzzq` and `/dsstax` leave the token as typed with no list.
   - Shapes: text before, text after, `- `, `1. `, callout, first line, last line with no EOL. A burst gives the same bytes as the settled oracle in 14/14 cases; base leaves a stray `m` in all 14.
   - Held Enter: LOW-1.
3. **O2 outside edits**, Enter at once. Each passed in both modes: no text lost, no RangeError, no list left up.
   - Page `replaceRange`: token one line up or down, token deleted, doc shortened to one line, doc shortened with the token kept on line 0 (base: stored line past the end), `abc` put before the token on its line (no token, so nothing is written), the token rewritten (INFO-3), an edit below, ` tail` after the token, and the token moved onto a line ch-aligned with another token.
   - `vault.process`: shift, delete the token, replace the whole note.
   - Second pane: shift, delete the token, `setValue('X\n')`.
   - Base: 7 characters lost (`ine below`) in 4 shapes, `RangeError: Invalid change range 14 to 21` in G11, and the scaffold written over a shortened note.
4. **O3 regressions.** All identical to base:
   - SC-687 settled refusals: one Notice, token as typed, list closed. The burst refusal is the same as base (LOW-2).
   - SC-682 close after a pick: settled, then `Enter, Enter` → one new line and no list; settled held Enter → 4 new lines.
   - Click picks on rows 0 and 1.
   - Undo after a pick takes block and token back in one step.
   - Scaffold bytes 26/26 (13 elements × 2 modes).
5. **O4.** Confirmed red on base: `max_sta` + `m` + Enter wrote `max_staminam` at 0 / 20 / 40 ms, with a stuck list. Head is right at every gap. Also right on head:
   - `cu` + `r` writes `current_stamina` (base: `current_staminar`).
   - An arrowed key that no longer matches gives the first fresh key (base: `collapse_defaultur`).
   - Outside shift / delete on the key line: no stray text (base: `max_staminaam`, `max_staminar`).
   - Value list with the gate on: V1 differs between builds (LOW-3 (b)). `mode: t` + `e` and `difficulty: m` + `e` give the same text on both, with no list left on head.
   - SC-679 `mode: ` pick then Enter: one new line after `mode: power-roll`.
   - SC-679's e2e (AUTH-G13 / G14, K09 / K14) are in the green full run.
6. **The leftover suppression:** INFO-1, LOW-1, LOW-2, mutants M1 / M2 / M10 / M11.
7. **Gates:** see the summary. `styles.css` is byte-identical between the head and base builds, so the carry claim holds. No co-author or AI attribution in `e783b068..7a466514` or in `0b3446ee`.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r2-review/`:
- Probe spec (never in the branch tree): `zz-r3probe.e2e.ts`. Runner: `probe.sh`. Analysis: `analyze.py`. Mutants: `mutants.py`.
- Probe data: `logs/probe-head1.jsonl`, `logs/probe-base1.jsonl` (242 cases each), `logs/probe-head2.jsonl`, `logs/probe-base2.jsonl` (20 each), plus a `.log` for each.
- Vacuity: `logs/e2e-base-newids.log`, `logs/jest-base-touched.log`.
- Mutants: `logs/e2e-mut-noleftover.log`, `logs/mutants-summary.txt`, `logs/mut-M*.log`.
- Gates: `logs/g-tsc.log`, `logs/g-tsc-e2e.log`, `logs/g-lint.log`, `logs/g-tsc-lint.rc`, `logs/g-jest-full.log`, `logs/g-jest-tokencov.log`, `logs/g-e2e-full.log`, `logs/styles-sha.txt`.
- Working-tree record: `logs/status-before.txt`.
