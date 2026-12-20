# gh323 r5b — adversarial review of `gh323-ci-gates` @ b2905b84: lifecycle (C) + workflow static read and red paths 1 and 3 (D)

**Executive summary**
1. **Verdict: APPROVE WITH FIXES** (the fixes are all LOW; none blocks landing). Reviewed sha `b2905b840c45e1d73991b597b561afcd6dd49a97`, my own clone, nothing fixed.
2. Counts: BLOCKER 0 · HIGH 0 · MEDIUM 0 · LOW 4 · INFO 11.
3. Red path 1 (G-S115 made to fail, run 50555779604): only `lifecycle-part (7)` red (exit 1). The other six ran to the end, green. `lifecycle` red. Artifact `lifecycle-out-part7-1` holds the log with the full FAIL line and `G-S115-FAIL.png`. The PNG shows nothing useful (already filed as #324).
4. Red path 3 (G-S999 in SCENARIOS, in no part, run 50555807434): `test` red, but at the jest step (`lifecycleParts.test.ts:102`), so the `--check-parts` step never ran. All seven cells red with exit 2 (`G-S999 is in no part`). `lifecycle` red.
5. Lifecycle, local, default pin (1.15.1/1.15.1): part 4 **4/4 in 289 s** (load 1.7–2.4), part 5 **7/7 in 372 s** (load 0.3–2.8; G-S91 needed no re-run), part 7 3/3 in 201 s. G-S52 passes on the real bundle (Δ110 vs growth 109.55). It FAILS on r2a's no-hold bundle in cells (a)(b)(c)(d)(f); (d) reads +41 vs 109.55. Only cell (d) changed.
6. `t.ev` was probed with 19 expression kinds. A promise that never settles still times out at 30 s. Rejections and sync throws still surface. Values come back by value. All 20 object groups were released, and 0 of 13 object ids still resolve afterwards. The drift guard exits 2 for every mode and defect I tried. All flags behave as documented.
7. The workflow is clean: `e2e` is byte-identical to develop (146 lines). There are no probe leftovers, and a push is never dropped. The part-1-only cache save and the asar fetch step both worked on PR run 50555484638.
8. LOW: (1) `--part`/`--only` given twice: the last one wins silently. (2) Part 1 prints a misleading "cache is incomplete" warning annotation when the harness exits before downloading. (3) A cached installer binary that is corrupt gives a bare "Obsidian exited during start-up", with no path and no fix. (4) A cached app asar that is corrupt is not detected: the installer's bundled app runs under the "pinned app" label.
9. Probe branches pushed (please delete): `gh323-probe-red-b-1` (46db02eb), `gh323-probe-red-b-3` (2666365c).

Evidence folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r5b-review/` (written `$R` below). Clone `$R/dse`. It is
at REVIEW_SHA, detached, and `git status --porcelain` is empty before and after. All scratch edits to the harness, the part table and
the pin were made inside scripts and reverted by `git checkout --`.

---

## Findings

### LOW-1: a value flag given twice is accepted silently, and the last one wins
- `visual-harness/lifecycle-parts.mjs:68-82` (`parseLifecycleArgs`): each `--part=` / `--only=` / `--obsidian=` overwrites `out.*`.
- Scenario: `node visual-harness/obsidian-lifecycle.mjs --part=3/7 --part=4/7` runs part 4 and exits 0 when it passes. A typo'd
  copy-paste with two `--part=` flags runs one part and gives no warning. The same holds for `--only=A --only=B`, which runs B only.
  This is the "silently runs something other than what you asked" class that the new strict parser exists to remove (the bare `--part 3/7` case).
- Evidence: `$R/flags.log`. `--part=3/7 --part=4/7` got past argument parsing and stopped only at the missing build.
- Fix: in `parseLifecycleArgs`, record which value flags were seen and `err(\`${name} given twice\`)` on a repeat. Add one jest case.

### LOW-2: part 1 raises a misleading "Obsidian download cache is incomplete" warning annotation when nothing was downloaded
- `.github/workflows/plugin-ci.yml:450-463`. The check runs on part 1 whenever the cache missed and the run was not cancelled. When
  the harness exits before it downloads (drift guard, build failure, usage error), the cache dir does not exist and the step emits `::warning::`.
- Evidence: probe 3, job `lifecycle-part (1)` 155994838331, log line 223:
  `##[warning]Obsidian download cache is incomplete; not saving it`. In that run nothing was fetched. The real cause is the drift guard's exit 2.
  r4's fold 1 was there to remove exactly this kind of annotation noise.
- Fix: `if [ ! -d "$c" ]; then echo "nothing downloaded; not saving"; elif [ -x … ] && [ -f … ]; then …complete=true…; else ::warning::…; fi`.
  (e2e's identical step, `:229-243`, has the same wording, but it is out of scope and must stay byte-identical.)

### LOW-3: a corrupt cached installer binary is a bare "Obsidian exited during start-up", with no path, no fix and no re-download
- `visual-harness/obsidian-lifecycle.mjs:9472` (`pinnedPresent` checks only that the files exist) and `:9628` (the message).
- Scenario: the binary in `~/.cache/dse-e2e-obsidian/obsidian-installer/linux-x64/Obsidian-1.15.1/` is truncated or damaged (a disk
  error, a manual copy, an interrupted `cp`). Every run then exits 2 within 1 s, and nothing points at the cache. Downloads are atomic
  (obsidian-launcher `atomicCreate` = mkdtemp + rename), so the launcher itself will not produce this. CI cannot save it either,
  because the cache save needs a completed download. So this is a local-only, rare state.
- Evidence: `$R/launcher/launcher.log` section D. The binary was replaced by its first 1 MB (new inode; the real cache was not touched,
  `sha256 8717095d…` unchanged). The run printed `OBSIDIAN-LIFECYCLE environment: Obsidian exited during start-up`, rc=2, 1 s.
- Fix: in pinned mode, make that envFail say `… (pinned binary ${ob.bin}; if the cache is damaged, delete ${f.cache}/obsidian-installer/linux-x64/Obsidian-${installer} and re-run)`.

### LOW-4: a corrupt cached app asar is not detected; the installer's bundled app runs, labelled "pinned app 1.15.1 … cache hit"
- `visual-harness/obsidian-lifecycle.mjs:9472` (existence only), the `:9603` copy, and the version check at `:9660`.
- Scenario: `obsidian-app/obsidian-1.15.1.asar` is truncated. Obsidian cannot load it and falls back to the `resources/obsidian.asar`
  inside the installer, which is ALSO 1.15.1, so the version check passes. With today's pin (app == installer) this changes nothing
  that is tested. With a future pin where the app is newer than the installer, the fallback would be the older bundled app, and the
  version check WOULD catch it (proven below). So this is a labelling problem today, not a wrong-version run.
- Evidence: `$R/launcher/launcher.log` section C. A 1,000,000-byte asar gave `start: obsidian 1.15.1 [pinned app 1.15.1 + installer 1.15.1,
  cache hit]`, `G-S7a ok`, rc 0. Section C2 (the 1.14.4 asar renamed to 1.15.1) gave `launched Obsidian 1.14.4: the pinned file does not
  hold the version it is named for`, rc 2.
- Fix (optional): add the asar's sha256 to `obsidian-lifecycle.pin.mjs` and check it before the copy. That also gives the version-only
  pin an integrity check (INFO-7). Otherwise, document that `app == installer` makes the asar half redundant.

### INFO
1. **#324 confirmed on GitHub.** The probe-1 artifact `G-S115-FAIL.png` (54,864 B) shows the `Lifecycle/other.md` note: it was
   shot after the scenario's `finally` cleanup. The useful payload is `lifecycle-part7.log` (4,759 B), which carries the complete
   assertion text. Already filed.
2. **The drift guard fires in jest before the dedicated step.** `test/unit/build/lifecycleParts.test.ts:100-102` runs the real
   `--check-parts`. So a scenario in no part makes the `Test` step red, and the workflow step at `plugin-ci.yml:58-59` is skipped
   (probe 3, job 155994837901: `Tests: 1 failed, 4 skipped, 15626 passed`). The step is defence in depth and costs 0.06 s. Keep it,
   but the report should not say that the step is what goes red.
3. **Queueing.** Every push and every PR update now starts 11 jobs (it was 2). Three runs overlapping (PR attempt 1 + probe 1 + probe 3,
   33 jobs) made probe 3's jobs wait up to 3m40s for a runner (created 23:49:27; `shots-freeze` started 23:53:07; the lifecycle
   cells started between 23:51:52 and 23:53:20). Probe 1's jobs, started alone, waited at most 7 s. If the nine contributor PRs are
   rebased at the same time, expect wall-clock to be set by the queue, not by the longest job.
4. **`t.ev` semantic edge.** A non-native *thenable* is no longer awaited. `({ then(r){r(7)} })` now returns `{"then":{}}`. The old
   `Runtime.evaluate … awaitPromise` resolved thenables, because V8 resolves the result through a `Promise.Resolver`. Every harness
   expression returns native promises or plain values (64/64 pass), so this is not a regression in use. One line in the `t.ev`
   comment would keep someone from relying on it.
5. **The pinned-mode child inherits the whole environment except HOME/XDG_\*** (`:9608`). For example, `ELECTRON_RUN_AS_NODE=1`
   (set inside some editor terminals) would make the pinned Obsidian start as plain node and exit ("Obsidian exited during
   start-up"). The installed mode behaved the same before this change. A possible hardening, if wanted: delete `ELECTRON_*` keys
   from the child env.
6. **Host reads in pinned mode.** strace of a pinned run (`$R/strace-run.log`, `$R/strace-hits.txt`, raw `$R/strace-raw.txt.gz`)
   showed 0 accesses to `/usr/bin/obsidian`, `/opt/Obsidian/` or `~/.config/obsidian`, and 0 writes anywhere under `/home`. The only
   host Obsidian-related reads are by GLib's default-handler lookup: it opens `/usr/share/applications/obsidian.desktop`, then
   `access`/`stat`s the AppImage that entry names (`/opt/Obsidian-1.8.10.AppImage`). These are read-only, and the run's result does
   not depend on them. The README claim "nothing is read from /usr/bin/obsidian or ~/.config/obsidian" holds as written.
7. **The Obsidian pin is a version, not a hash.** obsidian-launcher resolves 1.15.1 through a third-party
   `raw.githubusercontent.com/jesse-r-s-hines/wdio-obsidian-service/HEAD/obsidian-versions.json`. Its `verifyUrl` restricts the
   actual asset URLs to `github.com/obsidianmd/obsidian-releases/releases/` and `releases.obsidian.md`. Integrity is the
   post-launch version check only. A cold cache therefore also depends on that third-party file being reachable and correct.
   e2e has the same exposure today. The CI cache hides it except on a pin or launcher bump.
8. **`--no-sandbox` is asserted, not measured.** `plugin-ci.yml:381-382` and the harness comment at `:9538-9541` state that the
   24.04 image would abort Electron without it. r3 listed this as unverified, and no run has tried without the flag. Harmless,
   because the page under test is our own vault. The comment could say "expected (as for e2e), not measured".
9. **G-S91 has a pre-existing in-scenario re-run** (`obsidian-lifecycle.mjs:8576`, `:8618`): a trial whose only problem is the
   "inconclusive gap" timing gate is redone from fresh state, at most twice. It is identical on develop `230514d0`, so it was not
   added by this branch, but CI now runs it under the no-retry policy. My part-5 run needed 0 re-runs.
10. **Node 20 deprecation annotations.** Each new job adds the `actions/*@v4 … forced to run on Node.js 24` warning that `test` and
    `e2e` already emit. Pre-existing pattern, no action here.
11. **(r5a's area, noticed in passing.)** The `shots-freeze` asar fetch step (`plugin-ci.yml:332-343`) worked on PR run
    50555484638 attempt 1: `obsidian-1.15.1.asar` 24,715,194 B in 0.35 s, then `host-copy pin OK (… verbatim Obsidian 1.15.1 …)`,
    `shots strict: OK (0 skipped gates; app.css pinned-fetch; emoji font pinned-fetch; host-copy pin OK)`, `freeze OK (320/320 …)`.
    The asar is verified by version only, with no sha256 (INFO-7 applies).

Drive-by fixes: none (review only).
Follow-ups (left alone): LOW-1..4 above. INFO-2 (report wording) and INFO-8 (comment wording) are for the docs round.

---

## Claims verified (measured by me)

### C. Lifecycle

**G-S52 (`$R/gs52.sh`; logs `$R/gs52-real.log`, `$R/gs52-nohold.log`; no-hold FAIL shot copied to `$R/gs52-nohold-FAIL.png`).**
- Real bundle (`main.js a1ded33f…b3af`, `styles.css 0e8d6e3c…d536`, the same hashes r4 reported for develop): `G-S52 ok`, 42 s, load
  2.2 → 1.5. (d): `scrollTop 7510 -> 7620 as the embed grew 3189.94 -> 3299.48 px`. |110 − 109.55| = 0.45 < 1.
- r2a's no-hold bundle (`DSE_LIFECYCLE_BUNDLE=…/gh323-r2a-investigate/bundle-nohold`): **FAIL**, rc 1, 70 s. (a)(b)(c)(f) fail on
  `data-dse-lp-embed-hold was not on the host's embed …`. **(d) fails on the hold check itself**: `7510 -> 7551 (+41), embed 3189.94
  -> 3299.48 px (+109.55); allowed difference < 1 px`. (e) passes, as on r2a's run (adoption on, nothing redrawn).
- Can a broken hold slip under the bound? Not through (d) by growth size. (d) still ends in `check()` (`:5637-5650`), which requires
  `m.holdAtRedraw === true` and `m.released`. A hold that is missing fails (d) whatever the scroll numbers are. The `< 1 px` bound
  matters only for a hold that is present but ineffective, which would have to leave less than 1 px of drift, i.e. work. The old
  exact-integer check accepted 1 integer delta. The new one accepts the 2 integers within 1 px of the fractional growth (109, 110).
  Precondition `h1 − h0 ≥ 50` unchanged. The `refEnd: m.ref0` added to the `Object.assign` turns off `check()`'s exact `refEnd ===
  ref0` for (d) only, after the explicit `≤ 1 px` assertion on the line above it has already run.
- Cells touched: the G-S52 diff is one hunk, inside cell (d) (`git diff 230514d0..b2905b84 -- visual-harness/obsidian-lifecycle.mjs`,
  hunk `@@ -5675,20 +5703,26 @@`). (a)–(c), (e), (f) and `check()` are unchanged.

**`t.ev` (`$R/gsev.sh` + `$R/gsev-scenario.txt`, a scratch scenario `G-SEV` added to SCENARIOS and part 7, reverted; log `$R/gsev.log`).**
The scenario wraps `t.cdp.call` to record every call, then:

| expression | result |
|---|---|
| `1+1` / `"abc"` / `undefined` / `null` | 2 / "abc" / undefined / null (by value) |
| `({a:1,b:[2,3]})` / `[1,2]` | `{"a":1,"b":[2,3]}` / `[1,2]` (by value, via `callFunctionOn`) |
| `(function f(){})` / `document.body` | `{}` / a plain JSON copy (by value) |
| `Promise.resolve({x:1})` / 200 ms promise → 42 / `(async()=>{})()` | `{"x":1}` / 42 (201 ms) / undefined |
| `Promise.reject(new Error("boom"))` | threw `page eval failed: Error: boom` |
| `Promise.reject("strboom")` | threw `page eval failed: Uncaught (in promise)` (same wording as before: the text fallback) |
| async throw / sync throw / `(((` | threw `Error: aboom` / `Error: sboom` / `SyntaxError: Unexpected end of input` |
| thenable `({then(r){r(7)}})` | `{"then":{}}`. Not awaited (INFO-4) |
| 20× 1e6-element arrays + `gc()` inside an awaited promise | "survived" (144 ms) |
| `new Promise(() => {})` | threw `Runtime.awaitPromise: timed out after 30000 ms` (30,001 ms) |

Afterwards: 20 object groups evaluated, **20 released** (`Runtime.releaseObjectGroup` once each, on the success, the throw and the
timeout paths). **0 of 13** object ids handed out still resolve (`callFunctionOn` → error). The next `t.ev('1+41')` returned 42, so
the harness was still usable after the timeout. rc 0, 36 s.

**Pin and launcher (`$R/launcher.sh`, log `$R/launcher/launcher.log`; `$R/p7.sh`; `$R/strace.sh`).**
- Default mode, part 7 through `npm run obsidian-lifecycle -- --part=7/7`: **3/3, 201 s**, `obsidian 1.15.1 [pinned app 1.15.1 +
  installer 1.15.1, cache hit]` (`$R/p7.log`). `~/.config/obsidian` listing before and after (`$R/p7-cfg-{before,after}.txt`):
  top-level identical, `*.asar` mtimes identical. `find -newer` reported only `WebStorage/QuotaManager{,-journal}`, written at
  18:56:07 by Scott's own running Obsidian (AppImage 1.8.10, `--user-data-dir=/home/scott/.config/obsidian`, up since Nov 22).
  strace (INFO-6) shows our run never touches that dir.
- Offline + uncached (`unshare -rn`, empty `OBSIDIAN_CACHE`): rc 2, `could not fetch the pinned Obsidian 1.15.1 / installer 1.15.1
  (Fetch https://raw.githubusercontent.com/…/obsidian-versions.json failed: TypeError: fetch failed); fetch it with: npx
  obsidian-launcher download desktop -v 1.15.1 -i 1.15.1 -c <dir>`. Nothing fell back to the installed Obsidian.
- The pin names a version that does not exist (1.15.99/1.15.99): rc 2, `No Obsidian app version "1.15.99" found` + the fetch command.
- The pin names the Insiders build (app 1.16.1): rc 2, `Obsidian Insiders account is required …`.
- Wrong version inside the cached asar: rc 2 (LOW-4, C2). Corrupt asar: runs, rc 0 (LOW-4). Corrupt binary: rc 2, bare message (LOW-3).
- Two runs at once on one cold cache: **both rc 0** (39 s / 38 s, both `downloaded now`), no `.tmp.` leftovers, final asar `cmp`-equal
  to the real cache, installer binary sha256 equal (`8717095d…`).

**Flags (`$R/flags.sh`, `$R/flags.log`; every case exits before any scratch dir exists).**
`--part=0/7`, `--part=8/7` → rc 2 "part number must be 1 to 7". `--part=3/8` → rc 2 "this harness has 7 parts … the CI matrix and the
part table disagree". `--part=x`, `--part=-1/7` → rc 2 "must look like N/7". `--part 3/7`, `--only G-S1` → rc 2 "needs a value with an
equals sign". `--part=3/7 --only=G-S1` → rc 2 "cannot be combined". `--obsidian=bogus` → rc 2. `--bogus`, `--check-parts=1` → rc 2
"unknown argument". `--check-parts --part=3/7` → rc 2. `--only=` / `--only=,` / `--part=` → rc 2. `--only=G-S1,G-S999` → rc 2 "unknown
scenario id(s): G-S999". `--check-parts` → rc 0, 7 parts / 64 scenarios. `--part=3/7 --part=4/7` → accepted (LOW-1).
Old documented forms (dse-verify skill, PROJECT.md, visual-harness/README.md): `npm run obsidian-lifecycle`, `npm run
obsidian-lifecycle -- --only=<ids>`, `node visual-harness/obsidian-lifecycle.mjs --only=G-S83`, `DSE_LIFECYCLE_BIN=…`,
`DSE_LIFECYCLE_ASAR=<x.y.z> node … --only=…`. All still parse and run. The only behaviour change is the intended one (D1): a plain
run now launches the pin, not the newest installed Obsidian.

**Drift guard (`$R/drift.sh`, `$R/drift.log`).** Five scratch variants of `lifecycle-parts.mjs`, each run with `--check-parts`,
`--part=1/7`, `--part=7/7`, `--only=G-S2`, bare (the full run) and `--obsidian=installed`:
- G-S1 removed from its part → all 6 invocations rc 2 `G-S1 is in no part`.
- G-S1 also in part 2 → all rc 2 `G-S1 is in more than one part (1, 2)`.
- `G-S1000` in part 3 → all rc 2 `part 3 names G-S1000, which is not a scenario`.
- Part 7 emptied (its ids moved to 6) → all rc 2 `part 7 is empty`.
- An 8th part → `--check-parts` rc 0 (the table is sound), `--part=N/7` rc 2 `this harness has 8 parts`. So every CI cell goes red
  until the YAML matrix is updated, as the workflow comment says.
- A scenario added to SCENARIOS and not to the table: proven on GitHub (red path 3).

**Parts 4 and 5 (`$R/parts45.sh r1`, logs `$R/part4-r1.log`, `$R/part5-r1.log`, load samples every 10 s in `$R/parts45-r1-load.txt`).**
- Part 4: **4/4 ok, 289 s, rc 0**, 1-min loadavg 1.67–2.40 (G-S57, G-S62, G-S61, G-S56).
- Part 5: **7/7 ok, 372 s, rc 0**, 1-min loadavg 0.34–2.77 (G-S59, G-S49, G-S73, G-S77, G-S83, G-S87, G-S91; no G-S91 re-run).
- r5a's full shots run overlapped the start of part 4 (load peaked at 16 at 18:58, before my parts). During my parts it stayed below 3.

### D. Workflow (static, every line of `.github/workflows/plugin-ci.yml` @ b2905b84)

- **Triggers** unchanged: `push: [main, develop]` + `pull_request`. No probe branch is left in it (`git grep gh323-probe` is empty),
  and there is no hash-upload step. `git diff 230514d0..b2905b84 -- .github/workflows/plugin-ci.yml` = 2 hunks, **0 removed lines**:
  +5 in `test` (the `--check-parts` step after "Bundle must build"), and everything after e2e's last line.
- **`e2e` byte-identical**: old lines 117–262 `cmp`-equal to new lines 122–267 (146 lines).
- **Permissions**: `shots-freeze` and `lifecycle-part` `contents: read`, `lifecycle` `{}`. `test` still inherits the repository
  default (pre-existing). No job uses secrets. Nothing breaks on a fork PR: `actions/cache/save` and `upload-artifact` use the
  runtime token, not `GITHUB_TOKEN`, and a fork PR's cache writes are scoped to its merge ref.
- **Concurrency**: `lifecycle-${part}-${PR ref | run_id}` per cell. The cells of one run never share a group. A pull_request run
  supersedes its own older run only. A push gets `run_id`, so it is never coalesced or cancelled, and a push to develop cannot be
  dropped. The groups `e2e-*`, `shots-freeze-*`, `lifecycle-N-*` never collide, and `ci.yml` (docs deploy, push only) has no
  concurrency group. `lifecycle` has no group: a superseded PR run's aggregate runs (`always()`), sees `cancelled` and fails, but
  only on the stale sha.
- **Timeouts**: lifecycle step 15 < job 20. Setup before the step took ~45–60 s (npm ci) + a 0.1 s pin read + the restore. After the
  step: a 0.01 s check, ~2 s save (part 1), ~1 s upload, so a step timeout still reaches the upload. The longest cell on GitHub is
  7m23s (part 3/5).
- **Cache**: key `dse-lifecycle-obsidian-<os>-<arch>-<app>-<installer>-launcher-<v>`, exact restore only, saved from part 1 only, on
  a miss, only when both files exist. A partial download cannot be saved, because obsidian-launcher writes into a mkdtemp scratch
  dir and renames (`atomicCreate`, `node_modules/obsidian-launcher/dist/chunk-S3PDIAWB.js:17-50`). PR run 50555484638 attempt 1
  `lifecycle-part (1)`: `Cache not found …` → `Cache saved with key: dse-lifecycle-obsidian-Linux-X64-1.15.1-1.15.1-launcher-3.3.0`.
  Parts 2–7 show neither the check nor the save step, and the run has no `Cache save failed` annotation (the only annotations are
  the Node 20 deprecation, INFO-10).
- **Artifacts**: `lifecycle-out-part${part}-${run_attempt}` is unique per cell and attempt. Upload `if: failure() || cancelled()`.
  Paths are the cell's log + `…/lifecycle/dse-obsidian-lifecycle-*/shots/`. Probe 1 uploaded 2 files, 47,686 B. Probe 3 uploaded
  the 430 B log in each of the 7 cells (no shots dir, `if-no-files-found: warn` did not trip).
- **Aggregate**: `needs: lifecycle-part`, `if: always()`, `[ "$RESULT" = success ]`. A failed, cancelled, skipped or timed-out
  cell gives a non-success `needs.*.result`, so the check is red. It cannot pass without the matrix: a skipped matrix is `skipped`,
  not success. It cannot stay pending, because `always()` schedules it even on cancellation (except when the whole workflow is
  skipped, e.g. `[skip ci]`, which affects every required check the same way). Proven red on GitHub twice: probe 1 (`lifecycle-part:
  failure`, exit 1) and probe 3 (same).
- **Matrix**: part numbers only, `fail-fast: false`, `--part=${{ matrix.part }}/7` (a number, no injection), `shell: bash`
  (`-eo pipefail`) so `| tee` does not hide the exit code. Proven: probe 1 surfaced exit 1, probe 3 exit 2.
- **The two steps that had never run on GitHub before the PR**: both worked on PR run 50555484638 attempt 1. The asar fetch is
  covered in INFO-11. The part-1-only save is covered under Cache above.

### D. Red paths (GitHub; wall-clock per job)

**Probe 1: `gh323-probe-red-b-1` @ `46db02eb`** (REVIEW_SHA + one commit: the branch added to `on.push.branches`; G-S115's last
assertion at `obsidian-lifecycle.mjs:9240` changed to `problems.length === -1`). Run **50555779604**, conclusion failure.

| job | result | wall |
|---|---|---|
| test | success | 5m37s |
| e2e | success | 11m03s |
| shots-freeze | success | 13m19s |
| lifecycle-part (1) | success | 3m57s |
| lifecycle-part (2) | success | 6m08s |
| lifecycle-part (3) | success | 7m23s |
| lifecycle-part (4) | success | 6m11s |
| lifecycle-part (5) | success | 7m21s |
| lifecycle-part (6) | success | 5m59s |
| **lifecycle-part (7)** | **failure** (exit 1: `G-S108 ok`, `G-S112 ok`, `G-S115 FAIL: gh323 probe-red-b-1: planted failure. -- passed: (a) …`, `done: 2/3 ok, 1 failed`) | 4m16s |
| **lifecycle** | **failure** (`lifecycle-part: failure`) | 0m03s |

Artifact `lifecycle-out-part7-1` (ID 17337426200, 47,686 B), downloaded to `$R/probe1/art/`: `lifecycle-part7.log` (the whole step
output, including the complete FAIL message with every passed cell) + `lifecycle/dse-obsidian-lifecycle-UNB55l/shots/G-S115-FAIL.png`
(post-cleanup view, INFO-1). Logs: `$R/probe1/part7.log`, `$R/probe1/aggregate.log`. Every cell was a cold cache (a new branch
cannot read the PR ref's cache): download 3 s.

**Probe 3: `gh323-probe-red-b-3` @ `2666365c`** (REVIEW_SHA + one commit: the branch in `on.push.branches`; a scenario `G-S999`
appended to SCENARIOS and to no part). Run **50555807434**, conclusion failure.

| job | result | wall |
|---|---|---|
| **test** | **failure** at `Test` (jest `lifecycleParts.test.ts:102`: `G-S999 is in no part`; `1 failed, 4 skipped, 15626 passed`). The `--check-parts` step was skipped | 4m40s |
| e2e | success | 10m36s |
| shots-freeze | success | 10m30s |
| **lifecycle-part (1..7)** | **failure ×7**, each exit 2 with `OBSIDIAN-LIFECYCLE environment: part table (visual-harness/lifecycle-parts.mjs): G-S999 is in no part`, before any download | 0m59s–1m21s |
| **lifecycle** | **failure** | 0m03s |

Logs: `$R/probe3/{test,part1,aggregate}.log`. The cells queued for up to 3.5 min (INFO-3).

**PR run 50555484638 attempt 1** (read only), for comparison: all green. test 6m47s, e2e 10m21s, shots-freeze 11m38s,
lifecycle-part 1..7 = 3m52s / 5m49s / 7m23s / 5m56s / 7m23s / 6m17s / 4m24s, lifecycle 0m05s. Logs: `$R/prrun/`.

## Not done / out of my split
- Sections A, B, E and red paths 2 and 4 are r5a's. I did not run `npm run shots` or `npm run parity`.
- I did not run lifecycle parts 1, 2, 3 or 6 locally (r3 and r4 did. On GitHub they are green in the PR run and in probe 1).
- I did not try a GitHub run without `--no-sandbox` (INFO-8).
