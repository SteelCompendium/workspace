# gh246 r2: independent review

## Executive summary
- **Verdict: LAND.** Reviewed head `0328c0116444d254d93449393037e26bb65872eb` on base `29829577` (develop still there). No blocking, medium or low findings; 3 info notes, none needs a change.
- Reopen gave a live round in every case tried: 4876 reopens in the model probe, 10 typed pairs on the drawn card, and in real Obsidian (Reading view and Live Preview, note closed and opened again from disk).
- Card before the save = card after re-reading the written block: 0 mismatches in 56376 model steps and in 202 writes from real clicks on every control.
- Shipped fixtures and examples: same bytes and same markup as develop. Only the new `past-end.md` differs.
- Tests: 50 fail on the old `model.ts`; each rule broken once turns tests red (1 to 78 failures).
- Gates at head in a fresh clone: tsc, lint, `lint:review`, jest and e2e montage all match the expected numbers.
- D1 to D6 hold. One ledger detail is off: `rounds: .inf` on develop is an error card, not endless columns.
- NOT run: full e2e, lifecycle, shots, freeze, parity (per brief).

## Findings
None at blocking, medium or low severity.

Info (no change required):
1. `src/elements/montage/model.ts:968`: the comment on `montagePreviousRound` explains its clamp by "a hand-edited `current_round` far past the last column". The parse now caps that value, so the clamp is a second guard. The code is still correct.
2. Ledger D2 says `rounds: .inf` on develop "would loop over endless columns". Measured on develop: an error card, "failed to render (render) Invalid array length". On the branch it draws a normal 2-round montage. The CHANGELOG does not mention this extra fix; leaving it out is fine.
3. The brief's probe 3 names a Round field in the log window. There is none (SC-334 removed it): the window's round is fixed when it opens, from `model.current_round` or the clicked cell. "Set limits" has no round input either.

## What I measured

### 1. Save round trip
- Model probe, my own grid (29 `rounds` x 36 `current_round` typed values, 6 random 9-step sequences each over 13 operations): 56376 steps, 4876 reopens, 0 failures. Checked after every step: re-read model equals the live model, a second serialize gives the same text, values in range, Reopen live and on the new last round.
- Drawn card through the real pipeline, 15 typed pairs, every enabled control including the Add a hero, Remove a hero, Set limits and Log windows: 232 clicks, 202 writes, 0 markup differences against a fresh mount of the written block. My first version of this comparison reported 202 differences; all were attribute order on the root element, so it now compares the content inside the root.
- Same probe on develop's `model.ts`: Reopen stays Complete for `2/57`, `-9/absent`, `0/8` and others; "Round -7 / 3", "Round NaN / 4", "-9 rounds used" are shown.

### 2. Data in the note
- An untouched typed value came back equal in value and type, and no absent round key was added, in all 56376 steps.
- 38 shipped blocks (docs, e2e vault, example and fixture YAML; 3 are refused with the same error on both builds): 16443 steps against develop's model. Differences only in `past-end.md`.
- Drawn markup of the fixtures, plus Add a round / End round / quick success: only the two `past-end.md` actions differ.

### 3. Other readers of rounds
- Folded summary, head, board, outcome band, log window and sidebar card all read the parsed model. No raw reader found in `src/`.
- Sidebar card run through `SidebarBlockHost`: `2/57`, Reopen, "Round 3 / 3"; the note holds 3 / 3 and keeps `_dse_anchor`. On develop it stays Complete with 57.
- Block edit form: read, not run. The montage has no schema, so the form shows the raw text and saves it as typed; its preview uses the same parse.

### 4. Logged actions past `rounds`
- In-range pairs (`rounds` 0 to 7, every valid `current_round`) with an action logged in round 6: 11520 steps, 0 byte differences from develop.
- Real Obsidian: an action in round 3 of a 2-round montage survives Reopen, End round, Reopen, and appears on the board once round 3 exists.

### 5. Red proof (two wrong-types suites, 326 tests; head 326 pass)
| Source | Failed |
|---|---|
| develop's `model.ts` | 50 |
| no rounding down | 8 |
| `rounds` lower bound removed | 18 |
| `current_round` lower bound removed | 9 |
| `current_round` upper bound removed | 13 |
| upper bound `rounds` instead of `rounds` + 1 | 16 |
| non-finite check removed | 15 |
| typed value always written back | 17 |
| typed value never written back | 78 |
| End round cap removed | 1 |

### 6. CHANGELOG and docs
Every Before / Now statement in the bullet and both table rows match what I measured on the two builds. "Your note keeps what you typed until the montage changes it" also covers `0/0`: Reopen writes `rounds: 1` and leaves `current_round: 0`, which reads as round 1.

### 7. Real Obsidian (1.14.4, headless)
- Montage specs: 156/156 ok, `[MONT-W12]` included.
- My scenarios at head, 4/4 ok with W12: Reopen on 57, open the note again from disk, End round, Reopen gives 4 / 4 (Reading view, Live Preview); `rounds` lowered from 5 to 2 in the note at round 4, Reopen gives 3 / 3.
- The same four on develop's `model.ts`: 0/4. This fills r1's gap (W12 had not been run against the old model).
- Two of my scenarios failed once at head because my script closed the only tab before opening the next ("No tab group found"). Fixed in the script; no product change.
- Looked at the reopened card (Reading view screenshot): normal, "Round 3 / 3", round 3 in play.

### Gates at head (fresh clone, `npm ci`)
| Gate | Result |
|---|---|
| tsc (+ `-p e2e`) | exit 0 |
| lint | 0 errors, 1 warning |
| lint:review | 0 errors, 42 warnings |
| jest | 16346 passed, 4 skipped, 0 failed, 16350 total (r1: 16348 / 2, same total; `dse-verify` records 4 skipped for a bare clone) |
| e2e `--element=montage` | 156/156 ok, 0 failed |

## Not verified
- Full e2e, lifecycle, shots, freeze, parity. That freeze does not move is inferred from identical jsdom markup and no CSS change.
- The block edit form (code reading only).
- Live Preview screenshot not looked at (the scenario's assertions passed).

## State
Reviewed worktree unchanged: `git status --porcelain` empty before and after, head unchanged. All probes ran in my own clone. Nothing pushed.

Drive-by fixes: none. Follow-ups: none beyond those already ruled on.

## Artifacts
Under `/tmp/claude-1000/s/281410877227/scratchpad/gh246-r2-rev7q/`:
- `probes/` (model and card probes, develop's model), `zz-r2.e2e.ts`, `zz-past-end.md`, `zz-lowered.md`, `mut.py`
- `logs/probe-unit.log`, `logs/dom3-head.log`, `logs/dom3-base.log`, `logs/dom-head.log` (sidebar), `logs/cards-head.json`, `logs/cards-base.json`
- `logs/mut.txt`, `logs/mut-*.log`
- `logs/jest-full.log`, `logs/tsc.log`, `logs/lint.log`, `logs/lintreview.log`, `logs/e2e-montage.log`
- `logs/e2e-probe2.log` (head), `logs/e2e-base.log` (develop's model), `logs/e2e-probe.log` (the run with my script error)
- `logs/reopened-reading.png`, `logs/reopened-live-preview.png`
