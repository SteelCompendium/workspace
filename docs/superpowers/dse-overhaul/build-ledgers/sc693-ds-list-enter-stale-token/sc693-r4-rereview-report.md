# SC-693 r4 scoped re-review (delta `7a466514..4464beb6`)

**Executive summary**
- VERDICT: **LAND-READY**. Plugin `4464beb6`, superproject `cd20bd01`. Each fix does what my r2 finding (LOW-1, LOW-2, LOW-3a/b/c, INFO-5) asked; no regression found.
- Counts: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 1 (new) · INFO 2.
- LOW-1 re-probed in real Obsidian, Live Preview and Source, list sampled every 3 ms for 1.8 s: 38/38 clean on head. Shapes: `m, Enter, <g>, Enter` with g = 0/10/30/45/60 ms for `/dssta`, `/ds`+`stam` and the `max_sta` key list, plus the zero-delay CDP holds (F1, K9) and real holds. Each case has exact text, the expected cursor, no list, no Notice and no error. On the r1 src, 28 of these shapes left a list on screen.
- LOW-2 re-probed on the 4-space list-item block (LP and Source) and on properties (Source). Each refused burst gives 1 Notice, keeps the token and shows no list. The next Enter is a plain new line with no second Notice. On the r1 src the list came back and a second Notice followed.
- The new 150 ms "early" window does not hide a list for a typed prefix: `r`, `c` and `cu` right behind a stale pick all open the same list as the settled oracle. It does hide a value list the user typed `: ` for within about 80 ms of a stale key pick (LOW-1 below).
- Vacuity:
  - e2e AUTH-S29, S30, K18, K19 and I43: `0/5 ok` on the `7a466514` src, where the list is on screen, and `0/5 ok` on the `e783b068` src, with a stray `m` and the list.
  - jsdom touched suites: 16 failed on base plus the import failure; 9 failed on the r1 src.
- Gates I measured:
  - tsc + `tsc -p e2e` clean, lint clean.
  - jest `15021 passed, 4 skipped` in `/tmp`. Two of the skips are `token-coverage`, which skips by location, so this is 15023 / 2 as r3 reported.
  - e2e `--element=authoring`: `133/133 ok, 0 failed`. That set includes the r1 S18-S28 / K17 tests, SC-682 S10-S17, SC-679 K09 / K14 / G13-G15 and SC-687 I27-I42.
  - `styles.css` sha256 `50436d6b…7e98` on both the head and the base build.
  - I did not run a full e2e: the delta is the authoring triggers only.

## Findings

### LOW-1 (new): the value-path `'early'` check has no leftover to cover and hides a value list the user typed for
- Where: `src/authoring/schemaSuggest.ts:95`, `if (leftover === 'early' && enumCtx[3] === '') return null;`.
- Measured with the gate on (ds-roll is the only schema with enums), LP and Source:
  - Shape: `mod` with the key list up, then one burst `e, Enter, <g ms>, ':', ' '`. The stale key pick writes `mode`, then the user types `: `.
  - g = 0 / 40 / 80 ms: no value list (the r1 src shows one).
  - g = 120 / 200 ms: the list shows.
  - The settled oracle (`mode`, Enter, `: `) shows the 4-row list at about 60 ms.
  - Typing `o` next does open the list (`opposed`).
- Mutant N1 removes that one line. Results on N1:
  - jsdom: all 238 tests in the touched suites green.
  - e2e: S18-S21, S29, S30, K17-K19, I43, G10, G13-G15 all `14/14 ok`.
  - My LOW-1 probe set: identical to head in every shape except the V1 cases, where the value list now shows.
- Cause: the key path is where the leftover lands (the new empty line after a second Enter). No stale-pick leftover lands on an empty value query: a pick leaves the cursor after a non-empty key or value, or at a line start, which is the key path. The only empty-value trigger in the window is the one the user's own `:` or space starts.
- Reach: gate on only, and `: ` must come within about 90 ms of a fast pick. The list comes back with the next letter.
- Prescribed fix (owner's call; accepting it as a residual is reasonable): drop the value-path check and keep the key-path one. N2 shows the key-path check is pinned by jsdom.

### INFO
- **INFO-1:** an `x`+Backspace back to the empty line inside the window shows no list on head; the settled oracle shows the 9-row list (W4). Shape: `/dssta`, `m`, Enter, Enter, `x`, Backspace in one burst. This is the same class as r2 INFO-1(i) (an edit and its reversal inside one trigger window). With x+Backspace 120 ms or 200 ms behind, the list shows (W5). No action.
- **INFO-2:** after a refused burst, Backspace then `t` brings the `/ds` list back (Counter, Characteristics). That is the user typing for it; correct.

## Checked
1. **Fixes against my r2 findings.**
   - LOW-1: `pickLeftover` returns `'exact'` or `'early'` (`EARLY_MS = 150`); the key and value paths use `'early'` only for an empty query (`stalePick.ts:57-90`, `schemaSuggest.ts:73-108`).
   - LOW-2: `if (pickLeftover(...) === 'exact') return null;` after the fence check in `DsElementSuggest.onTrigger` (`suggest.ts:39-40`).
   - LOW-3a/b/c: the tests are in place, and mutants M4, M3 and the value shape now fail.
   - INFO-5: both changelogs reworded ("about 60 ms after the last letter", second Enter, refused pick).
   - Probe deltas against the r1 src: only the LOW-1 shapes, LOW-2 shapes, V1 g = 0-80 and W4 differ. Everything else is identical, including W1-W3.
2. **The early window against lists the user asks for:** W1 (`r` at 0 / 20 ms behind the pick), W2 (Enter, Enter, then `c` or `cu`) and W3 (key pick, Enter, Enter, `c`) give the same list as the settled oracle. V1 is LOW-1; W4 is INFO-1.
3. **Mutants**, jsdom touched suites (238 tests), on head:

   | Mutant | Change | Result |
   |---|---|---|
   | N1 | value-path early check removed | survived (LOW-1) |
   | N2 | key-path early check removed | 1 failed |
   | N3 | `EARLY_MS` 60 | 2 failed |
   | N4 | no `'exact'` check in the `/ds` trigger | 1 failed |
   | N5 | `changed` flag ignored | 1 failed |
   | N6 | early suppresses any key query | 3 failed |
   | M3 | settled `/ds` picks mark the note | 1 failed |
   | M4 | `sameList` guard off | 1 failed |

4. **Attribution:** no co-author or AI lines in `7a466514..4464beb6` or `0b3446ee..cd20bd01`.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r4-rereview/`:
- Probe: `zz-r4probe.e2e.ts`, `probe.sh`.
- Probe data: `logs/probe-head1.jsonl` (91 cases), `logs/probe-r1.jsonl` (91), `logs/probe-N1.jsonl` (56), each with its `.log`.
- Vacuity: `logs/e2e-new5-r1wt.log`, `logs/e2e-new5-basewt.log`, `logs/jest-touched-basewt.log`, `logs/jest-touched-r1wt.log`.
- Mutants: `mutants.py`, `logs/mutants-summary.txt`, `logs/mut-N*.log`, `logs/mut-M*.log`, `logs/e2e-mut-N1.log`.
- Gates: `logs/g-tsc.log`, `logs/g-tsc-e2e.log`, `logs/g-lint.log`, `logs/g-tsc-lint.rc`, `logs/g-jest-full.log`, `logs/g-e2e-authoring.log`, `logs/build-headwt.log`, `logs/build-basewt.log`, `logs/styles-sha.txt`.
- Working-tree record: `logs/status-before.txt`, `logs/status-after.txt`.
