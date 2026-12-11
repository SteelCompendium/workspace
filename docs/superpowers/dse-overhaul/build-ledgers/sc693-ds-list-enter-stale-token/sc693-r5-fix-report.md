# SC-693 r5 fix report

**Executive summary**
- VERDICT: DONE. Plugin `9c057400` (tests `32684d3c`, fix `9c057400`, on `4464beb6`); superproject `091d7093` (on `cd20bd01`). No push, no tag, no AI trailers.
- r4 LOW-1 fixed: the line `if (leftover === 'early' && enumCtx[3] === '') return null;` is removed from `DsSchemaSuggest.onTrigger`; the key-list `'early'` check stays. A comment says why (an empty value query is always the user's own `: `).
- Red first on `4464beb6`: jsdom `schemaSuggestMatrix` 1 failed / 91 passed; e2e AUTH-G23 (Live Preview) and AUTH-G24 (Source) `0/2 ok` ("the suggestion list never showed 4 row(s)"). Both green after the change.
- Tests: jsdom "a stale key pick, then `: ` typed within the early window: the value list opens" (`mode` picked on a stale `mod` context at t=1000, `: ` typed, `onTrigger` at t=1040 returns query '' and the four values); e2e G23/G24 (gate on): `mod` with the key list up, then `e`, Enter, `:`, space in ONE key action, the note is `mode: ` and the four-row value list is on screen. The gate-on spec supports this (`dse.setPrefs({}, {experimental: true})`). New driver helper `keyBurst(keys, credit)`; `typeThenEnter` now calls it.
- Gates: tsc (+`-p e2e`) clean, lint clean, jest `2 skipped, 15024 passed, 15026 total` (r3 15023 + 1), e2e `--element=authoring` `135/135 ok, 0 failed` (r4's 133 + G23, G24; no new coverage pair), styles.css sha256 `50436d6b...7e98` unchanged (identical to the clean `e783b068` build). Lifecycle and shots/freeze/parity carry (diff is `src/authoring/schemaSuggest.ts`, tests, e2e driver/spec only). I did not run a full e2e.
- Logs, in `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r5-fix/`: `red-jest-head.log`, `red-e2e-head.log`, `full-jest.log`, `g.tsc.log`, `g.lint.log`, `green-e2e-authoring.log`.
- Drive-by fixes: none. Follow-ups: none new.
