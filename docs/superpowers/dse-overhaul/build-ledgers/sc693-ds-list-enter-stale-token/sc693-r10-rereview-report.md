# SC-693 r10 scoped re-review of the r9 rebase (`545a4804..19add5b9`)

**Executive summary**
- VERDICT: **FIX-NEEDED**, LOW only. The owner may accept LOW-1 instead; if so, the branch is land-ready as is.
- Rebase reviewed: plugin `19add5b9`, superproject `795906e0`.
- Counts: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 2 · INFO 2.
- LOW-1: SC-707's nested key lists show the r2 LOW-1 leftover again. A second Enter within 30 ms of a fast nested pick leaves the nested key list on screen, and the next Enter writes `name`. A one-line fix is measured: on that build all 10 affected cases are clean and nothing else changes in 48 cases.
- The conflict resolutions are correct:
  - SC-707's top-level-only enum condition is kept.
  - The early window applies to the top-level key list only.
  - `listKind` is equivalent to `JSON.stringify(mode)` for key lists. For enum lists it can only be looser (INFO-1); it never writes a value that is invalid for the list now on screen.
  - The README re-applies only the SC-693 sentence.
- Tests that fail without the branch: the SC-693 e2e tests on the `545a4804` src give `1/19 ok`. Only AUTH-S24, the settled case, is green, as designed.
- SC-692 still holds: AUTH-I43..I50 are green on head.
- Lifecycle G-S112 is persistently red on **Obsidian 1.16.1**, which self-updated on 2026-12-09. It is green on 1.15.1 for both the clean base and head. On 1.16.1 the product behaves correctly; only the test's anti-vacuity check fails (INFO-2). It is not a flake and not caused by SC-693.
- Gates:
  - tsc + `tsc -p e2e` clean, lint clean.
  - jest `test/dom/authoring`: 1198/1198 passed.
  - e2e `--element=authoring`: 147/148. The one failure is AUTH-S22 at loadavg 23 (LOW-2); S22 and S23 alone passed 3 of 3 times.
  - `styles.css` sha256 `50436d6b…7e98` on both the head and the base build.
  - The author's full e2e (968/988) stands unless the LOW-1 fix is taken.

## Findings

### LOW-1: nested key lists (SC-707) reopen over the block when a second Enter follows a fast nested pick
- Where: `src/authoring/schemaSuggest.ts:160-162`. The nested key return has no `'early'` check, so the leftover trigger of the last typed letter opens the nested key list on the new line.
- Measured in real Obsidian, Live Preview and Source, with the list sampled every 3 ms for 1.8 s:
  - Hero entry (`heroes:\n  - name: Frodo\n    `), `max_sta` with the list up, then the burst `m, Enter, <g>, Enter`:
    - g = 0 / 10 / 30 ms: the 9-row nested key list (`name`, `max_stamina`, `statblock`, …) stays on screen.
    - g = 45 / 80 ms: clean.
  - The same with a zero-delay CDP-held Enter: list stays.
  - A creature two lists deep: list stays.
  - Nested enum `squad_role: ca`, then `p, Enter, Enter`: list stays.
  - The settled versions (pause before Enter) are clean.
  - Single-Enter bursts (`m`+Enter, `ax`+Enter, `u`+Enter, `p`+Enter) are clean; the `'exact'` check covers nested lists.
- Minimal fix, measured: insert this line right after `const query = nestedKey![3];`:

  ```ts
  if (leftover === 'early' && query === '') return null;
  ```

  - On that build all 10 affected cases (LP and Source) are clean.
  - The other 38 cases are unchanged:
    - a typed `n` behind the pick still opens `name`;
    - `squad_role: ` typed right behind a fast key pick still opens the value list;
    - the settled and single-Enter cases are as before.
  - Only side effect: an `x`+Backspace back to the empty line inside the window opens no list. That is the same class the owner accepted in r2 INFO-1(i).
  - Pin it with a jsdom copy of the r3 early-window test using the hero note, and an e2e burst `max_sta`, `m`, Enter, Enter in a hero entry (LP and Source).

### LOW-2: AUTH-S22 (the no-match burst) can fail under heavy load
- What happened: in my `--element=authoring` run at loadavg 23, the note held `/dszzzq` plus a new line. The `/ds` list had already refreshed to no rows, so the Enter added a line instead of being swallowed.
- Re-runs: S22 and S23 alone, 3 runs each at loadavg 15-20, all green.
- Cause: the test assumes the 5-key burst is handled inside Obsidian's ~55 ms context refresh. The test is unchanged since r1.
- Fix, owner's call: accept either `/dszzzq` or `/dszzzq` followed by one new line. The point of the test is that nothing is written over the token and no block is inserted. Also apply this to S23.

### INFO
- **INFO-1, `listKind` against `JSON.stringify(mode)`** (`schemaSuggest.ts:70`):
  - Key lists: the rows depend only on the key names, so the two comparisons agree.
  - Enum lists: two nested scopes with the same key-name set but different enum values for the same key would compare equal where `stringify` did not. The fresh rows still decide the write (the picked value if it is valid in the new scope, else that scope's first value), so the write is never invalid and never crosses an element, a list kind or a key.
  - A same list never compares unequal: `listKind` is a pure function of the mode, and `onTrigger` derives the mode again in the same way.
  - Reaching the looser case needs an outside edit that moves the cursor between such scopes within 60 ms. I did not search the schemas exhaustively for such a pair.
- **INFO-2, G-S112** (not SC-693):
  - Results, each alone:
    - Clean `545a4804` export on 1.16.1: red 2 of 2.
    - Clean export pinned to 1.15.1 (a `HOME` holding only `obsidian-1.15.1.asar`): green.
    - Head pinned to 1.15.1: green.
  - On 1.16.1 the product is correct in every phase:
    - Phases (a), (b), (c) and (g): saved into the hovered counter.
    - Phase (d): the form's Save writes `Edited`.
    - Phases (e) and (f): refused.
  - What fails: only the check "the hover's part starts with the heading line's LF". Obsidian 1.16.1 no longer gives the stray LF that SC-619 worked around, so `cardLinkLine`'s CRLF branch now never runs.
  - Needs a follow-up ticket: make G-S112's check version-aware, and decide what to do with the CRLF branch.
  - Lifecycle always runs the newest asar in `~/.config/obsidian`, so the 64/64 base number was measured on 1.15.1.

## Checked
- **Range-diff:** 9 rebased commits plus the new `19add5b9`. The SC-706 commits drop out as expected.
  - `!` (content changed): the test commit (the K17 → K22 rename), the fix commits (`listKind`, the imports) and `7dbef06d`.
  - The README commit shows as unpaired, because its one-line paragraph changed. Word-diff over base: only the SC-693 sentence is added.
  - `19add5b9` renumbers I43 → I51 and K18/K19 → K23/K24 and updates the README id list.
- **Top-level re-probe on head:** `/dssta` with `m`, Enter, Enter and with `m`, Enter, 30 ms, Enter; the `max_sta` key list with `m`+Enter and `m`, Enter, Enter; the refused bursts on the list-item block and properties. All clean, with 1 Notice per refusal.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r10-rereview/`:
- Probe: `zz-r10probe.e2e.ts`, `probe.sh`.
- Probe data: `logs/probe-head1.jsonl`, `logs/probe-head2.jsonl` (N5 cases), `logs/probe-fix1.jsonl` (candidate fix).
- Tests against the base: `logs/e2e-sc693-on-545a.log`.
- Gates: `logs/g-tsc.log`, `logs/g-tsc-e2e.log`, `logs/g-lint.log`, `logs/g-tsc-lint.rc`, `logs/jest-authoring.log`, `logs/g-e2e-authoring.log`, `logs/e2e-S22-rerun1.log`, `logs/e2e-S22-rerun2.log`, `logs/e2e-S22-rerun3.log`, `logs/build-headwt.log`, `logs/build-cleanbase.log`, `logs/styles-sha.txt`.
- Lifecycle: `lc.sh`, `logs/lc-gs112-base-1161-run1.log`, `logs/lc-gs112-base-1161-run2.log`, `logs/lc-gs112-base-1151.log`, `logs/lc-gs112-head-1151.log`.
- Working-tree record: `logs/status-before.txt`, `logs/status-after.txt`.
