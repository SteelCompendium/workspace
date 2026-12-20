# gh323 r3: lifecycle on a pinned public Obsidian, part table + drift guard, CI matrix (implementation)

**Executive summary**
1. DONE. Branch `gh323-lifecycle` (own clone `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/dse`, develop `230514d0`), 5 commits, oldest first: `8c22205b` G-S52 fix · `b88e16e6` `t.ev` fix · `3105eec1` pin + launcher fetch + part table + `--part`/`--check-parts` + jest test · `1cb324eb` Plugin CI jobs · `67e8c212` README. Nothing pushed except the throwaway `gh323-probe-lifecycle` (= those 5 + probe commit `7ca04eb4`).
2. Local, default path (`npm run obsidian-lifecycle -- --part=N/7`, host lock, pin 1.15.1 / Electron 43): **64/64**. Parts 1..7 = 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 3/3 in **197 / 320 / 376 / 289 / 373 / 289 / 201 s** (load 0.1 to 2.7). Part 1 used a private empty cache (cold download ok); part 2 downloaded into `~/.cache/dse-e2e-obsidian` (+17 s). G-S52 and G-S62 are green.
3. `--obsidian=installed --only=G-S108,G-S112,G-S115` (Scott's Electron 21 + 1.16.1 asar): **3/3, 204 s**. DSE_LIFECYCLE_BIN / _ASAR without the flag select it too (printed with the reason).
4. Drift guard proven on scratch copies: dummy id in SCENARIOS only, id removed from table, id duplicated, unknown id in a part, emptied part: `--check-parts` and `--part=1/7` both **exit 2** naming the id (log below). `--part 3/7` (space), `--only A`, `--part=3/8`, `--part=0/7`, `--part` + `--only`, unknown flag: exit 2. Offline + uncached pin: exit 2 with the fetch command, no fallback. Pin mismatch (file holds another version): exit 2.
5. GitHub, run **50541906688** on probe `7ca04eb4`, attempt 1 (cold cache), attempt 2, attempt 3 (hits): **every `lifecycle-part` cell green in all 3 attempts (21/21 cells), `lifecycle` aggregate green 3/3, `test` green 3/3, `e2e` green 3/3** (`1017/1030 ok, 0 failed, 13 known-bug, coverage 564/564` each time). No FAIL line anywhere, no retries.
6. Per cell (job minutes, attempts 1/2/3): part 1 4.2/4.1/3.8 · 2 6.4/6.1/6.2 · 3 7.7/7.5/7.3 · 4 6.0/6.1/5.6 · 5 7.6/7.3/7.0 · 6 5.9/6.2/5.9 · 7 4.8/4.7/4.5. Wall clock of the matrix about 7.7 min (longest cell). e2e 8.7/9.5/11.3 min, test 4.6/6.8/7.0 min.
7. Gates: tsc clean · lint 0 errors / 1 warning · lint:review 0 errors / 42 warnings (0 new) · jest 15596 passed / 4 skipped (baseline 15587 / 2 + my 11 new tests passing; the 2 extra skips are existing environment guards in files I did not touch) · `git diff 230514d0 --stat` touches only `visual-harness/`, `.github/`, `test/unit/build/`.
8. Conflict warning for integration: r2b (still running, no report yet) and I both edit `.github/workflows/plugin-ci.yml` and `visual-harness/README.md`.

---

## 1. Commits (oldest first) and files

| sha | subject | files |
|---|---|---|
| `8c22205b` | G-S52 (d): fractional growth vs whole scrollTop, within 1 px | `visual-harness/obsidian-lifecycle.mjs` |
| `b88e16e6` | `t.ev` holds its promise through a per-call object group | `visual-harness/obsidian-lifecycle.mjs` |
| `3105eec1` | pinned Obsidian through obsidian-launcher; part table, drift guard, `--part`, `--check-parts`, strict args; jest test | `visual-harness/obsidian-lifecycle.mjs`, new `visual-harness/lifecycle-parts.mjs`, new `visual-harness/obsidian-lifecycle.pin.mjs`, new `test/unit/build/lifecycleParts.test.ts` |
| `1cb324eb` | Plugin CI: `test` step, `lifecycle-part` matrix, `lifecycle` aggregate | `.github/workflows/plugin-ci.yml` (+135, nothing removed; `e2e` untouched) |
| `67e8c212` | visual-harness README section for the new behaviour | `visual-harness/README.md` |
| (probe only) `7ca04eb4` | adds `gh323-probe-lifecycle` to `on.push.branches`; exists only on branch `gh323-probe-lifecycle` | `.github/workflows/plugin-ci.yml` |

T7: r2b has NOT finished (no `gh323-r2b-shots-freeze-impl.md`; effort branch `gh323-ci-gates` head `efade940`, 8 commits from `4f06d959`). Overlap with my files: **`.github/workflows/plugin-ci.yml`** (r2b adds the `shots-freeze` job; I append two jobs at the end of the file plus one `test` step, so expect a textual conflict at the end of the file) and **`visual-harness/README.md`** (different sections). No other overlap. I did not integrate.

## 2. T1: the two harness fixes (r2a, re-read, not applied blind)

- G-S52 (d) (`obsidian-lifecycle.mjs`, around the `h0`/`h1` reads): heights unrounded; `Math.abs(m.stEnd - m.st0 - (h1 - h0)) < 1`; reference line `Math.abs(m.refEnd - m.ref0) <= 1`; `refEnd: m.ref0` added to the `Object.assign` (else `check()` re-tests the exact value). The messages print the measured numbers, including the fractional growth (`7510 -> 7620 (+110), embed 3189.94 -> 3299.48 px (+109.55); allowed difference < 1 px`). Comment at the check says why the bound is under one pixel (scrollTop whole, growth 109.546875 px, Chrome 106 lands 109, Chrome 150 lands 110) and that a no-hold control (`holdEmbedsOf` off, 7510 -> 7551) still fails it. I did not re-run the no-hold control in this round (r2a proved it on the identical check).
- `t.ev`: `Runtime.evaluate` into a per-call `objectGroup` (`lc-ev-<n>`, module counter `evSeq`), `Runtime.awaitPromise` for a promise, `Runtime.callFunctionOn` by value otherwise, `releaseObjectGroup` in `finally`. No retry; a promise that never settles still hits the 30 s `cdp.call` timeout.
- Result on this machine: G-S52 ok in part 3 (9/9), G-S62 ok in part 4 (4/4); on GitHub both ok in all 3 attempts.

## 3. T2: pin and how the harness gets Obsidian

- `visual-harness/obsidian-lifecycle.pin.mjs`: `LIFECYCLE_OBSIDIAN = { app: '1.15.1', installer: '1.15.1' }` with the header the brief asked for (why 1.15.1; e2e keeps `const PINNED` 1.14.4 and why; what to do on a bump).
- Default mode: files resolved at `<cache>/obsidian-installer/linux-<arch>/Obsidian-<installer>/obsidian` and `<cache>/obsidian-app/obsidian-<app>.asar`, `<cache>` = `OBSIDIAN_CACHE` or `${XDG_CACHE_HOME:-~/.cache}/dse-e2e-obsidian`. If both files exist the launcher is not called at all (so a cached pin works offline). Otherwise one line `OBSIDIAN-LIFECYCLE obsidian: not cached; downloading Obsidian 1.15.1 (app) + installer 1.15.1 through obsidian-launcher into <dir> (about 365 MB)` and `ObsidianLauncher.downloadInstaller` + `downloadApp` (the package's default export; the launcher's downloads are atomic, so presence = complete).
- Run isolation in this mode: private `HOME` + `XDG_CONFIG_HOME/CACHE_HOME/DATA_HOME` under the run's temp dir, `--no-sandbox` (comment in the code: the launcher's `chrome-sandbox` is not setuid and the Ubuntu 24.04 runner restricts unprivileged user namespaces). Nothing is read from `/usr/bin/obsidian` or `~/.config/obsidian`.
- Start lines: `OBSIDIAN-LIFECYCLE obsidian: pinned mode (the default): app 1.15.1 + installer 1.15.1 from visual-harness/obsidian-lifecycle.pin.mjs`, `OBSIDIAN-LIFECYCLE asar: obsidian-1.15.1.asar (pinned by visual-harness/obsidian-lifecycle.pin.mjs: app 1.15.1 + installer 1.15.1; cache hit in <dir>)`, `OBSIDIAN-LIFECYCLE start: obsidian 1.15.1 [pinned app 1.15.1 + installer 1.15.1, cache hit], display :160, port N, K scenario(s)`. The version check (running version must equal the pin, before any scenario) now applies to the default pin; proven with a pin whose asar file held another version (exit 2: `the pin (...: app 1.14.4 + installer 1.14.4) launched Obsidian 1.15.1: the pinned file does not hold the version it is named for`).
- `--obsidian=installed`, or `DSE_LIFECYCLE_BIN` / `DSE_LIFECYCLE_ASAR` set without a flag: today's behaviour byte for byte (same messages), plus a line `obsidian: installed mode (<why>)`. `--obsidian=pinned` with one of those env vars set is exit 2 (they would otherwise be silently ignored).
- Offline, pin not cached (`unshare -rn`, empty cache): exit 2, `could not fetch the pinned Obsidian 1.15.1 / installer 1.15.1 (Fetch https://raw.githubusercontent.com/... failed: TypeError: fetch failed); fetch it with: npx obsidian-launcher download desktop -v 1.15.1 -i 1.15.1 -c <cache>`. Non-Linux: exit 2 pointing at `--obsidian=installed`.
- I did not prove that `--no-sandbox` is NEEDED on the runner (never ran without it); it is present on all 21 green cells.

## 4. T3: part table and drift guard

- `visual-harness/lifecycle-parts.mjs` (pure, no launch at import): `LIFECYCLE_PARTS` (r1a §4 lists, verified against the 64 real ids), `checkParts(scenarioIds, parts)`, `formatPartTable`, and `parseLifecycleArgs(argv, partCount)`. jest cannot import `.mjs` (no ESM support), so `test/unit/build/lifecycleParts.test.ts` runs the module in a `node --input-type=module` subprocess and reads back JSON (the repo's pattern, as in `obsidianAppCssPin.test.ts`). 11 tests: 5 for `checkParts` (clean, no part, two parts, unknown id, empty part), 4 for the parser, 1 for the pin shape, 1 that runs the real harness `--check-parts`.
- The harness runs `checkParts` against its real SCENARIOS at module level right after SCENARIOS is defined, on every run in every mode, before main() (so before anything is launched or downloaded); a problem prints `OBSIDIAN-LIFECYCLE environment: part table (visual-harness/lifecycle-parts.mjs): <problem>` and exits 2. `--check-parts` prints `part N/7: n scenario(s): ids` and `parts ok: 7 parts, 64 scenarios, each in exactly one part`, exit 0, no scratch dir left.
- Argument rules (all exit 2 before the scratch dir exists): `--part=N/T` needs T == 7 and 1 <= N <= 7; `--part` with `--only`; a bare `--part`/`--only`/`--obsidian` (no `=`); empty values; `--obsidian` other than pinned|installed; **any unknown flag** (see Follow-ups); `--check-parts` with anything else. No documented command used the space form (only `--only=` appears in the README, the skill and the harness header).
- Proof log: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/drift-proof.log` (script `drift.sh`): baseline rc 0; `G-DUMMY is in no part` rc 2 (both `--check-parts` and `--part=1/7`); `G-S115 is in no part` rc 2; `G-S99 is in more than one part (6, 7)` rc 2; `part 2 names G-NOPE, which is not a scenario` rc 2; `part 4 is empty` + 4 ids in no part rc 2. Usage-error and offline/mismatch proofs: `cp2.log`, `mismatch.log`, `offline.log`.

## 5. T4: local proof (default path, serial, host lock `/tmp/dse-full-gate.lock` per part)

| part | result | seconds | loadavg before -> after (1 min) | note |
|---|---|---|---|---|
| 1 | 21/21 ok | 197 | 1.37 -> 1.89 | private EMPTY cache (`cold-cache/`): cold download path, `downloaded now`; 365 MB |
| 2 | 16/16 ok | 320 | 1.98 -> 1.79 | default cache dir; the pin was not there, so this run downloaded it (about 17 s of the 320) |
| 3 | 9/9 ok | 376 | 1.67 -> 1.68 | G-S52 ok |
| 4 | 4/4 ok | 289 | 1.58 -> 0.59 | G-S62 ok |
| 5 | 7/7 ok | 373 | 0.55 -> 2.74 | |
| 6 | 4/4 ok | 289 | 2.52 -> 1.11 | |
| 7 | 3/3 ok | 201 | 1.10 -> 0.08 | |

Total 64/64, each `OBSIDIAN-LIFECYCLE done: n/n ok, 0 failed`, rc 0. Installed mode: `--obsidian=installed --only=G-S108,G-S112,G-S115` -> `start: obsidian 1.16.1 [installed /usr/bin/obsidian]`, 3/3, 204 s, load 0.07 -> 0.06. Side effect on Scott's machine: `~/.cache/dse-e2e-obsidian` now also holds installer + asar 1.15.1 (365 MB) next to 1.14.4. `~/.config/obsidian` had writes during my runs (GPUCache/Cache), but Scott's own Obsidian was presumably running; my runs used a private HOME (the same isolation r1a measured), I did not separately trace them.
Logs: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/p{1..7}.log|.meta|.rc`, `inst.log|.meta|.rc`.

## 6. T5: the workflow (diff is +135 lines, all additions)

- `test` job: step `Lifecycle part table covers every scenario` = `node visual-harness/obsidian-lifecycle.mjs --check-parts` (not `npm run`, which would build first; it needs neither build nor Obsidian). Green in all 3 attempts.
- `lifecycle-part`: `ubuntu-24.04`, `permissions: contents: read`, `strategy: { fail-fast: false, matrix: { part: [1, 2, 3, 4, 5, 6, 7] } }`, concurrency group `lifecycle-${{ matrix.part }}-${{ pull_request ref | run_id }}`, job timeout 20, lifecycle step timeout 15. Steps: checkout, setup-node 24 + npm cache, `npm ci`, resolve pin (app/installer read from the pin file with `node --input-type=module`; launcher version from `node_modules/obsidian-launcher/package.json`) and `OBSIDIAN_CACHE=$HOME/.cache/dse-lifecycle-obsidian`, `actions/cache/restore` key `dse-lifecycle-obsidian-<os>-<arch>-<app>-<installer>-launcher-<v>` (actual: `dse-lifecycle-obsidian-Linux-X64-1.15.1-1.15.1-launcher-3.3.0`), the part (`shell: bash`, `TMPDIR=$RUNNER_TEMP/lifecycle`, `npm run obsidian-lifecycle -- --part=${{ matrix.part }}/7 2>&1 | tee ...log`), completeness check + `actions/cache/save` only when complete and not a hit, upload on `failure() || cancelled()` as `lifecycle-out-part${{ matrix.part }}-${{ github.run_attempt }}` (the log + `lifecycle/dse-obsidian-lifecycle-*/shots/`, 14 days). No scenario ids in the YAML, no retries, no `continue-on-error`. The upload step never ran (no failure), so it is untested.
- **How `actions/cache/save` reports a lost race (measured in attempt 1, 7 cold cells):** cell 1 logged `Cache saved with key: ...`; the other six logged `Failed to save: Unable to reserve cache with key ..., another job may be creating this cache.`, the step concluded **success**, and the job got a **warning annotation "Cache save failed."**. So it does not fail a job; it only adds a warning annotation per losing cell on a cold run (hits skip the save). Not handled further (see Follow-ups).
- `lifecycle` aggregate: `needs: lifecycle-part`, `if: ${{ always() }}`, `permissions: {}`, one step that fails unless `needs.lifecycle-part.result == 'success'`; comment says it is the one check to require. Not proven red (no failing cell occurred); it ran green 3/3 in about 2-4 s.

## 7. T6: GitHub evidence

Probe branch `gh323-probe-lifecycle` head `7ca04eb43974be0469052867212d57cf4e7ff4e0` (= `gh323-lifecycle` `67e8c212` + one probe commit). One run, three attempts via `gh run rerun 50541906688` (whole run each time): https://github.com/SteelCompendium/draw-steel-elements/actions/runs/50541906688 . It was green on the first attempt, so no fix commit was needed and there is exactly one run id. The other branch `gh323-probe` on origin is r1c's, untouched.

Per cell, `job minutes (lifecycle step seconds)`; `done:` line identical across attempts. Attempt 1 = cache MISS (all 7 downloaded, 1 saved, 6 lost the race), attempts 2 and 3 = cache HIT.

| cell | done line | attempt 1 | attempt 2 | attempt 3 |
|---|---|---|---|---|
| part 1 | `21/21 ok, 0 failed` | 4.2 min (183 s) | 4.1 (178) | 3.8 (178) |
| part 2 | `16/16 ok, 0 failed` | 6.4 (306) | 6.1 (300) | 6.2 (302) |
| part 3 | `9/9 ok, 0 failed` | 7.7 (381) | 7.5 (376) | 7.3 (380) |
| part 4 | `4/4 ok, 0 failed` | 6.0 (298) | 6.1 (289) | 5.6 (287) |
| part 5 | `7/7 ok, 0 failed` | 7.6 (377) | 7.3 (372) | 7.0 (371) |
| part 6 | `4/4 ok, 0 failed` | 5.9 (293) | 6.2 (295) | 5.9 (292) |
| part 7 | `3/3 ok, 0 failed` | 4.8 (207) | 4.7 (206) | 4.5 (203) |
| `lifecycle` aggregate | n/a | success, 4 s | success, 4 s | success, 2 s |
| `test` | n/a | success 4.6 min | success 6.8 | success 7.0 |
| `e2e` | `1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs` | success 8.7 | success 9.5 | success 11.3 |

- All 21 cell-runs: conclusion success, 0 FAIL lines, 0 red cells, so nothing to compare across runs. Sandbox, Xvfb and libraries needed nothing beyond what the workflow has (`--no-sandbox` is in the harness).
- Setup cost per cell: `npm ci` 40 to 68 s; the Obsidian cache restore step on a hit was not timed separately (365 MB); a cold download is about 17 s locally. Job total = lifecycle step + about 60 to 100 s. The lifecycle step on the runner is 0.93 to 1.03 times the local seconds (part 3: 376 s local, 376 to 381 s runner).
- Matrix wall clock (longest cell): 7.7 / 7.5 / 7.3 minutes (the cells run in parallel with `test` and `e2e` on separate runners). Runner-minutes per run: about 42 for the seven cells.
- Evidence: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/ghlogs/run1.log` (full log, attempt 1), `ghlogs/run1-attempt{1,2,3}.summary` (table per attempt, `summarize.py`). Cold-cache race and the `Cache save failed.` annotation: job `lifecycle-part (2)` of attempt 1.

## 8. Gates

- `npm run tsc` clean (rc 0). `npm run lint` rc 0: 0 errors, 1 warning (the existing `CompendiumDestination.ts`). `npm run lint:review` rc 0: 0 errors, **42 warnings = baseline, 0 new**. Logs `g-tsc.log`, `g-lint.log`, `g-review.log`.
- `npx jest` on the fresh clone: `Tests: 4 skipped, 15596 passed, 15600 total` / `338 passed, 1 skipped` suites. That is 15587 + 11 new tests - 2: 2 more tests are skipped than the 2 in your baseline; the skips come from `it.skip` / `describe.skip` guards in `printTwinDeltaAllowedSet.test.ts` (no cached `visual-harness/dist/obsidian-app.css` on this clone) and `migrationCensus.test.ts` (no census tree), neither touched by me. `jestfull.log`.
- Lifecycle 64/64 (section 5). Shots/freeze/parity/e2e not mine this round; I changed no product code and no stylesheet. `git diff 230514d0 --stat` on `gh323-lifecycle`: `.github/workflows/plugin-ci.yml`, `test/unit/build/lifecycleParts.test.ts`, `visual-harness/README.md`, `visual-harness/lifecycle-parts.mjs`, `visual-harness/obsidian-lifecycle.mjs`, `visual-harness/obsidian-lifecycle.pin.mjs` (515 insertions, 39 deletions). `package.json` untouched: `obsidian-launcher` is imported lazily from its hoisted install under `wdio-obsidian-service` 3.3.0 (as `e2e` and the CI job already rely on it).

## 9. Not verified

- That `--no-sandbox` is required on the runner (never run without it).
- The `lifecycle` aggregate going red on a red cell, and the failure-upload step (no cell failed).
- A runner start with a non-`linux-x64` arch (cache layout assumes `linux-<process.arch>`).
- Part 5 / part 4 flake exposure at scale: 3 green attempts of each (G-S59, G-S91, G-S61, G-S62 all green) is a thin sample for a required check.
- The no-hold control for G-S52 on this build (relies on r2a).
- My own tracing of `~/.config/obsidian` writes (relied on private HOME).

## Drive-by fixes
None.

## Follow-ups
1. Each cold run produces six `Cache save failed.` warning annotations (benign, step green). If wanted: save only from `matrix.part == 1` (skip the completeness and save steps elsewhere). I left it because the current shape is what ran green three times.
2. Unknown flags are now an error (previously ignored silently, same class of bug as the `--only A` space form). Say if you want that relaxed.
3. `obsidian-launcher` is not a direct devDependency (only transitive via `wdio-obsidian-service`); the harness, e2e and the CI cache key all depend on the hoisted copy.
4. Scott's `~/.cache/dse-e2e-obsidian` grew by 365 MB; local `npm run obsidian-lifecycle` is now a ~17 s download the first time and then needs no `/usr/bin/obsidian`.
5. dse-verify skill, PROJECT.md and CONTRIBUTING.md still describe the old default (newest installed asar, `DSE_LIFECYCLE_ASAR`) and the machine-local Chrome 106 history; docs for those belong to the owner's integration round (only `visual-harness/README.md` is updated here). Local lifecycle numbers on installer 1.1.16 (Electron 21) and CI numbers on Electron 43 are different engines.
6. The G-S52 and G-S62 FAIL screenshots are taken after the scenario's own clean-up (r2a), so the uploaded evidence will not show the failing state.
7. Part sizes are unbalanced by design (part 3 at about 6.4 min vs part 7 at 3.4 min of lifecycle time); the matrix is bounded by part 3 (7.3 to 7.7 min job time).
8. e2e job time varied 8.7 to 11.3 min while seven lifecycle cells ran beside it on other runners; no e2e failure in 3 attempts (it has a ~14 % red record on runners).
9. Leftover scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/{cold-cache,mismatch-cache,empty-cache-offline,shadow-*}` (about 400 MB), safe to delete. No `/tmp/dse-obsidian-lifecycle-*` dirs were created by my runs (no FAIL occurred).
10. The probe branch `gh323-probe-lifecycle` is still on origin (to be deleted by the owner at the end, like `gh323-probe`).

## Artifacts
- Clone and branches: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/dse` (`gh323-lifecycle` @ `67e8c212`, `gh323-probe-lifecycle` @ `7ca04eb4`).
- Scratch dir with all logs: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/` (`p1..p7.*`, `inst.*`, `drift-proof.log`, `mismatch.log`, `offline.log`, `cp2.log`, `g-*.log`, `jestfull.log`, `ghlogs/`, `summarize.py`, `jobs.sh`).
- GitHub run: https://github.com/SteelCompendium/draw-steel-elements/actions/runs/50541906688 (attempts 1, 2, 3).
