# SC-693 r6 scoped re-review (delta `4464beb6..9c057400`)

**Executive summary**
- VERDICT: **LAND-READY** at plugin `9c057400`, superproject `091d7093`. My r4 LOW-1 is fixed as prescribed: the value-list early check is gone and the key-list one stays (`src/authoring/schemaSuggest.ts:93-95`).
- Counts: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0 · INFO 1.
- Tests that fail without the fix, on the `4464beb6` src:
  - e2e AUTH-G23 and G24: `0/2 ok` ("the suggestion list never showed 4 row(s)").
  - jsdom `schemaSuggestMatrix`: 1 failed / 91 passed, and the failure is the new test.
- Real-Obsidian probe on head (my r4 set, 91 cases, Live Preview and Source):
  - The value list now shows at g = 0/40/80 ms (V1, 6/6). That is the only difference from the r4 head.
  - Every LOW-1 shape is still clean: no list and no Notice in any L1 case.
  - Each LOW-2 refused burst gives 1 Notice and leaves no list.
  - 0 page errors.
- Gates:
  - tsc + `tsc -p e2e` clean, lint clean.
  - jest `test/dom/authoring`: 1115 / 1115 passed, 23 suites.
  - `styles.css` sha256 `50436d6b…7e98` on both the head and the base build.
- Full e2e `OBSIDIAN-E2E done: 948/969 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs`. It was already running when the owner's course correction arrived, and I let it finish. It is valid for `9c057400` on `4464beb6`'s base only. It must be re-run after the rebase onto `17187e4c`.

## Findings
- **INFO-1:** the new jsdom test, "a stale key pick, then `: ` typed within the early window", is also green on `e783b068`. Base never had the early check, so this is expected. The test pins r5 against r3/r4, not against base, and it is red on `4464beb6` as required.

## Checked
1. **Delta.** `src/` changes by one line plus a comment. Removed: `if (leftover === 'early' && enumCtx[3] === '') return null;`. The key-list `'early'` check and the `'exact'` checks are unchanged. Tests added:
   - jsdom: `schemaSuggestMatrix.test.ts` +1 test, with a mocked `performance.now` and literal 1000 → 1040 ms.
   - e2e: `gate-on.e2e.ts` G23 and G24.
2. **Driver refactor** (`e2e/driver/authoring.ts:296-312`). `typeThenEnter(text, credit, enters)` now calls `keyBurst([...text.split(''), ...'Enter' × enters], credit)`. `keyBurst` maps `'Enter'` to `''` and sends every other item as typed. For every existing caller the key actions are identical:
   - The callers are `typeThenEnter('m' | 'stam' | 'zzzq' | 'r')` with 1 or 2 Enters, in `ds-suggest-stale`, `schema-suggest` and `insert-commands`.
   - A typed character from `split('')` can never equal the string `'Enter'`.
   - `press:Enter` coverage is still credited, because `typeThenEnter` always sends at least one Enter.
   - Only the error-message prefix changed.

   The older burst tests (S18-S30, K17-K19, I43) are green in the full run.
3. **Probe:** `logs/probe-head1.jsonl` compared against `sc693-r4-rereview/logs/probe-head1.jsonl`. The only differences are the six V1 g = 0/40/80 cases, where the value list now shows. Saved text is identical in every case.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r6-rereview/`:
- Probe: `zz-r4probe.e2e.ts`, `probe.sh`, `logs/probe-head1.jsonl`, `logs/probe-head1.log`.
- Tests against old code: `logs/e2e-G23G24-old.log`, `logs/jest-schema-old.log`, `logs/jest-schema-base.log`.
- Gates: `logs/g-tsc.log`, `logs/g-tsc-e2e.log`, `logs/g-lint.log`, `logs/g-tsc-lint.rc`, `logs/jest-authoring.log`, `logs/g-e2e-full.log`, `logs/build-headwt.log`, `logs/build-basewt.log`, `logs/styles-sha.txt`.
- Working-tree record: `logs/status-before.txt`, `logs/status-after.txt`.
