# gh323 r1a — lifecycle gate in CI: survey (read + measure; no repo edits, no pushes)

**Executive summary**
1. **1.16.1 cannot be the CI pin.** It is an Obsidian Insiders (beta) build. The public `latestVersion` is **1.15.1**. 1.16.1 has no GitHub release asset (404), and the launcher refuses it without `OBSIDIAN_EMAIL`/`OBSIDIAN_PASSWORD`. Secrets are not passed to fork PRs, and contributors would need a paid Insider account. Scott's machine runs 1.16.1 because his Obsidian is on the Insider channel.
2. **Recommended pin: app 1.15.1 + installer 1.15.1** (Electron 43.8.9), kept in one repo file, e.g. `obsidian-pins.json` `{ "e2e": "1.14.4", "lifecycle": "1.15.1" }`. CI reads it the way the e2e job's `sed` reads the pin now. A plain `npm run obsidian-lifecycle` auto-downloads the pin, like e2e does. `--obsidian=installed` keeps Scott's current system-Obsidian path. Pinning 1.15.1 also makes the 1.13–1.15 hover path (G-S112 old slice) the default run.
3. **Yes, the launcher supplies binary + asar (proven).** `obsidian-launcher download desktop -v 1.15.1 -i 1.15.1 -c <dir>` takes 17 s for 365 MB, needs no `GITHUB_TOKEN`, and its asar is byte-identical to Scott's self-updated 1.15.1. Part 7 on the launcher's binary + asar, with a private HOME and nothing taken from `/usr/bin/obsidian`: **3/3 in 200 s**. Part 7 with the launcher's 1.15.1 binary and Scott's 1.16.1 asar: **3/3 in 200 s**. Part 1 on the e2e cache's 1.14.4: **21/21 in 179 s**. The harness needed no code change for this (`HOME=<private>` + `DSE_LIFECYCLE_BIN` + `DSE_LIFECYCLE_ASAR`).
4. **Smallest harness change for CI:** (a) resolve the pin from the launcher cache, or auto-download it through `ObsidianLauncher` (`downloadInstaller` + `downloadApp`). (b) Pass `--no-sandbox` to launcher binaries: their `chrome-sandbox` is not setuid, and ubuntu-24.04's AppArmor userns restriction is expected to crash Electron at start. That crash is not verified on GitHub; e2e avoids it because wdio passes `--no-sandbox`. (c) Add `--part=N/T`.
5. **Matrix:** 7 jobs `part: [1..7]`, each running `node visual-harness/obsidian-lifecycle.mjs --part=${{ matrix.part }}/7`. The part table `LIFECYCLE_PARTS` lives in the harness next to SCENARIOS. Every run checks that each scenario is in exactly one part, that every part id is a real scenario, and that T equals the table length; a failed check exits 2 before launch. Add a `--check-parts` step to the `test` job.
6. **Per-job estimate: about 5–10 min** (≈1.3 min of setup + the part at 1.0–1.3× its local seconds; the longest is part 3, 403 s locally). Suggested timeouts: step 15 min, job 20. Cache key `dse-lifecycle-obsidian-<os>-<arch>-<app>-<installer>-launcher-<v>`, separate from e2e, saved only when complete.
7. **Installer drift is real.** Scott's `/usr/bin/obsidian` is installer 1.1.16 (Electron 21.4.1 / Chrome 106), so every local lifecycle number to date was measured on Chrome 106. CI on installer 1.15.1 runs Chrome 150. Part 7 and part 1 are green on Electron 43. Parts 2–6 have never been measured on Electron 43 or on app 1.15.1 at `230514d0`.

Paths: logs and scripts are in `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1a-survey/` (listed at the end).

---

## 1. How the harness finds Obsidian today

All line numbers are in `draw-steel-elements/visual-harness/obsidian-lifecycle.mjs` @ `230514d0`.

- **Binary:** `const BIN = process.env.DSE_LIFECYCLE_BIN ?? '/usr/bin/obsidian'` (:262). A missing binary is an env failure (exit 2, :9442).
- **Asar:** `cfg = path.join(os.homedir(), '.config', 'obsidian')` (:9450). It lists `obsidian-<x.y.z>.asar`, sorts by semver, and picks the newest, or `DSE_LIFECYCLE_ASAR=<x.y.z>` (:9453-9462). With no asar it exits 2. `os.homedir()` follows `$HOME`, so a private HOME redirects the lookup (proven below).
- **How the asar reaches the binary:** the asar is copied into a fresh scratch `--user-data-dir` (`udd`, :9480). The harness writes `obsidian.json` and the vault window json there, then spawns `BIN --user-data-dir=<udd> --remote-debugging-port=<0|n> --window-size=1440,1100` with only `DISPLAY` overridden (:9484). The Obsidian installer loads the newest `obsidian-*.asar` in its user-data dir when it is newer than the app bundled in the installer. Otherwise it runs the bundled app. So **the installer must be at or below the pinned app version.** With a pin set, the harness exits 2 when the running version differs from the pin (:9537). Without a pin there is no such check.
- **Scratch:** `fs.mkdtempSync(os.tmpdir()/dse-obsidian-lifecycle-*)` holds the vault (a `demo-vault` copy plus FIXTURES), the udd and the shots (:266-269). It is deleted unless a FAIL screenshot exists (:9568).
- **HOME/XDG it touches (measured, private HOME after a run):** only `~/.cache/fontconfig/*`, `~/.config/ibus/bus`, `~/.local/share/pki/nssdb` (Chromium/fontconfig side effects), plus the `~/.config/obsidian` read. Log: `r1a-life-L1151.log`.
- **Network:** the harness itself makes none (only `fetch` to `127.0.0.1:<port>/json/list`, :9508). Obsidian may check for updates. It only downloads into the scratch udd and never restarts, so a self-update cannot change the version under test.
- **Xvfb:** `resolveXvfb()` (:833) tries `XVFB_BIN`, then PATH, then `draw-steel-elements/.devbox/.../Xvfb`, then **runs `devbox install`** as a last resort. On the runner Xvfb is on PATH (the e2e job relies on it). Displays :160–:199 through `scripts/xvfb-owned.mjs` (`-displayfd`, `1600x1200x24`, `-nolisten tcp`; :850-857).
- **Other host deps:** Node ≥ 22's global `WebSocket`, falling back to `ws` (:903; issue #142 does not apply on Node 24). A lazy `await import('yaml')` (:3523) means **`npm ci` is required** at runtime. Flatpak wrappers are supported as `DSE_LIFECYCLE_BIN` (skill: a socket held by a descendant is accepted). `/opt` is used only through the `/usr/bin/obsidian` symlink.
- **Installer vs app on this machine:** `/usr/bin/obsidian -> /opt/Obsidian/obsidian` is deb package `obsidian 1.1.16` (installer 1.1.16, `Electron/21.4.1`, `Chrome/106.0.5249.199`, from `grep -a` on the binary), with a setuid-root `chrome-sandbox`. The asars are `~/.config/obsidian/obsidian-1.15.1.asar` (sha256 `42bf7f34…b2eb`) and `obsidian-1.16.1.asar` (`2a9a73f4…d855`). Host: Ubuntu 22.04.5, `unprivileged_userns_clone=1`, no AppArmor userns sysctl.

## 2. Can the e2e download machinery supply binary + asar? Yes, proven

- **Package:** `obsidian-launcher` 3.3.0 (transitive, through `wdio-obsidian-service` 3.3.0). CLI: `node_modules/obsidian-launcher/dist/cli.js`. `download [asset]` accepts `-v <app>`, `-i <installer>` (**default `earliest`**), `-c <cache>` (default `$OBSIDIAN_CACHE` or `~/.obsidian-cache`). The API is `new ObsidianLauncher({cacheDir}).resolveVersion(app, inst)`, `.downloadInstaller(v)` → binary path, `.downloadApp(v)` → asar path (`dist/index.d.ts:271,323,336`).
- **Cache layout:** `obsidian-installer/linux-x64/Obsidian-<v>/obsidian` and `obsidian-app/obsidian-<v>.asar`, the same tree as e2e's cache. No chromedriver is needed for lifecycle.
- **Hosts:** the version list comes from `raw.githubusercontent.com/jesse-r-s-hines/wdio-obsidian-service/HEAD/obsidian-versions.json` (cached 30 min). Assets come from `github.com/obsidianmd/obsidian-releases/releases/` (allow-listed, `verifyUrl`); beta assets come from `releases.obsidian.md` with an Insider login. `api.github.com` (with optional `GITHUB_TOKEN`) is used only by `updateVersionList`, never by download. All runs here had `GITHUB_TOKEN` unset.
- **Installer resolution (measured, fresh metadata):** `resolve 1.16.1 earliest -> [1.16.1, 1.5.8]`, `latest -> [1.16.1, 1.15.1]`; `1.15.1 earliest -> [1.15.1, 1.5.8]`, `latest -> [1.15.1, 1.15.1]`; `1.14.4 latest -> [1.14.4, 1.14.4]`. Metadata: 1.15.1 `isBeta:false`, installer Electron 43.8.9 / Chrome 150. **1.16.0 and 1.16.1 `isBeta:true`, asar only at `releases.obsidian.md`, no Linux installer.** Newest non-beta: 1.15.1. Cross-check against Obsidian's own `desktop-releases.json`: `latestVersion 1.15.1`, `beta.latestVersion 1.16.1`. `HEAD …/download/v1.16.1/obsidian-1.16.1.asar.gz` returns 404, as does `releases.obsidian.md/release/obsidian-1.16.1.asar.gz` without auth.
- **Download (measured):** `env -u GITHUB_TOKEN node node_modules/obsidian-launcher/dist/cli.js download desktop -v 1.15.1 -i 1.15.1 -c <scratch>/obs-cache` → rc 0, **17.0 s**, installer 356.5 MB extracted, asar 24.7 MB (365 MB total). The asar sha256 equals Scott's self-updated file. `download app -v 1.16.1` → rc 1: `Obsidian Insiders account is required to download Obsidian beta versions. Set the OBSIDIAN_EMAIL and OBSIDIAN_PASSWORD environment variables`. The extracted `chrome-sandbox` is `-rwxr-xr-x scott` (not setuid).
- **Lifecycle on launcher files (measured; host load 1.3–3.0, r1b's shots running at the same time).** The command shape is `r1a-life.sh`: copy the asar into `<private HOME>/.config/obsidian/`, then `env -u GITHUB_TOKEN HOME=<private> DSE_LIFECYCLE_BIN=<launcher obsidian> DSE_LIFECYCLE_ASAR=<v> DSE_LIFECYCLE_BUNDLE=<scratch bundle> node visual-harness/obsidian-lifecycle.mjs --only=…`

  | run | binary | asar | ids | result | wall |
  |---|---|---|---|---|---|
  | L1151 | launcher installer 1.15.1 | launcher 1.15.1 | part 7 | `start: obsidian 1.15.1` · **3/3 ok** rc 0 | 200 s |
  | L1161 | launcher installer 1.15.1 | Scott's 1.16.1 (copied; it cannot be downloaded) | part 7 | `start: obsidian 1.16.1` · **3/3 ok** rc 0 | 200 s |
  | L1144p1 | e2e cache installer 1.14.4 (read-only) | e2e cache 1.14.4 | part 1 (21 ids) | `start: obsidian 1.14.4` · **21/21 ok** rc 0 | 179 s |

  Bundle: `npm run build-no-check` (0.33 s), `main.js` sha256 `a1ded33f…3af`, `styles.css` `0e8d6e3c…536`. Nothing had to change in the harness, and nothing failed first. The private HOME was the only trick needed.
- **Smallest harness change (specified):** add a pinned mode as the default.
  - `const pins = JSON.parse(fs.readFileSync(path.join(repo,'obsidian-pins.json')))`.
  - With `--obsidian=pinned` (the default), `const L = new ObsidianLauncher({cacheDir: process.env.OBSIDIAN_CACHE ?? ~/.cache/dse-e2e-obsidian})`, then `BIN = await L.downloadInstaller(pins.lifecycle.installer)` and `asarPath = await L.downloadApp(pins.lifecycle.app)`. Both are no-ops on a cache hit. Copy `asarPath` into udd (replacing the `cfg` scan) and add `--no-sandbox` to the spawn args.
  - `--obsidian=installed` (or `DSE_LIFECYCLE_BIN` set) keeps today's `/usr/bin/obsidian` + `~/.config/obsidian` logic unchanged.
  - Always enforce `version === pin` in pinned mode.
  - About 25 lines. `DSE_LIFECYCLE_ASAR_DIR` alone would also work, but it leaves the download and the pin to every caller.

## 3. Which version to pin, and where the pin lives

- **1.16.1: not possible** (see §2). Pinning it needs an Insider account secret. GitHub does not expose secrets to `pull_request` runs from forks, and 7 of the 9 open PRs come from forks (`hunkyukang`, `LegendaryGatz`; inferred from the authors in the ledger), so the gate would be red or skipped for exactly the contributors it targets. It also breaks "a contributor gets the same version".
- **1.15.1 (recommended).** It is the current public release, so a new contributor's fresh install gets it. Evidence: part 7 3/3 at `230514d0` on the launcher's Electron 43 (this survey) and on Scott's Electron 21 (SC-719, 202 s). The skill records 64/64 lifecycle runs while 1.15.1 was the newest installed (2026-11-10 … 12-09), but on older commits and Electron 21 only. **Not measured: parts 1–6 on 1.15.1 at `230514d0`.** That is the owner's next measurement (on GitHub, or one local full run on launcher 1.15.1).
- **1.14.4 (aligning with e2e, #199):** part 1 21/21 here, nothing else measured. It is older than the public release, and G-S112's old slice applies to it as well. No advantage over 1.15.1 except the shared cache.
- **One constant or two?** Two values in one file. e2e's numbers (1017/1030, 564/564 pairs) are measured on 1.14.4, and moving e2e is a separate full-e2e measurement. Recommended file: `draw-steel-elements/obsidian-pins.json` `{"e2e":{"app":"1.14.4","installer":"1.14.4"},"lifecycle":{"app":"1.15.1","installer":"1.15.1"}}`. CI reads it with `node -p "require('./obsidian-pins.json').lifecycle.app"`. Moving `e2e/run.mjs`'s `const PINNED` there too is optional; it changes the e2e job's `sed` step. Smaller alternative: `const PINNED = '1.15.1';` near the top of `obsidian-lifecycle.mjs`, read by the same `sed` pattern as e2e. Then pin the installer equal to the app (always `latest` for that app; never the CLI's `earliest` default, which is 1.5.8).
- **Default when the pin is not downloaded:** auto-download (17 s, 365 MB; the same behaviour and cache dir as `npm run e2e`, so locally both pins live in `~/.cache/dse-e2e-obsidian`). Print `OBSIDIAN-LIFECYCLE obsidian: pinned app 1.15.1 + installer 1.15.1 (<path>)`. When offline, fail with the exact command `npx obsidian-launcher download desktop -v 1.15.1 -i 1.15.1 -c ~/.cache/dse-e2e-obsidian`.
- **What changes for Scott:** today his default is app 1.16.1 on installer 1.1.16 (Electron 21). After the change, the default is app 1.15.1 on installer 1.15.1 (Electron 43): one 365 MB download, then the same command. To keep exercising 1.16 (only he can, as an Insider) he runs `npm run obsidian-lifecycle -- --obsidian=installed`, or uses the launcher binary with his 1.16.1 asar (run L1161 shows that combination works).

## 4. The part lists and the drift guard

- **SCENARIOS:** `const SCENARIOS = [` at `obsidian-lifecycle.mjs:2614` to `:9395`, 64 top-level `id:` entries. Order: `G-S7a G-S7b G-S6a G-S6b G-S6u G-S28 G-S5n G-S1 G-S2 G-S3 G-S4 G-S5 G-S6c G-S6d G-S6e G-S6f G-S6g G-S6h G-S6i G-S8 G-S9a G-S9b G-S9d G-S9e G-S9f G-S9c G-S10 G-S11 G-S12 G-S13 G-S15 G-S14 G-S18 G-S32 G-S36 G-S33 G-S40 G-S45 G-S44 G-S42 G-S50 G-S53 G-S54 G-S52 G-S63 G-S64 G-S57 G-S62 G-S61 G-S59 G-S49 G-S73 G-S77 G-S83 G-S87 G-S91 G-S92 G-S96 G-S97 G-S99 G-S108 G-S112 G-S115 G-S56`.
- **The seven parts** are documented only in the dse-verify skill (line 35, plus the CURRENT entry at line 1564). In the repo they appear only as prose in the harness header comments. Seconds are from SC-719 on 1.16.1 / Electron 21:

  | part | ids | n | s |
  |---|---|---|---|
  | 1 | G-S7a … G-S9a (first 21 above) | 21 | 183 |
  | 2 | G-S9b G-S9d G-S9e G-S9f G-S9c G-S10 G-S11 G-S12 G-S13 G-S15 G-S14 G-S18 G-S32 G-S36 G-S33 G-S40 | 16 | 324 |
  | 3 | G-S45 G-S44 G-S42 G-S50 G-S53 G-S54 G-S52 G-S63 G-S64 | 9 | 403 |
  | 4 | G-S57 G-S62 G-S61 G-S56 | 4 | 294 |
  | 5 | G-S59 G-S49 G-S73 G-S77 G-S83 G-S87 G-S91 | 7 | 391 |
  | 6 | G-S92 G-S96 G-S97 G-S99 | 4 | 292 |
  | 7 | G-S108 G-S112 G-S115 | 3 | 203 |

  The parts add up to 64. Part 4 is not contiguous: G-S56 is last in SCENARIOS. `--only` keeps SCENARIOS order.
- **`--only` today:** any unknown id, even mixed with valid ones, gives `environment: --only names unknown scenario id(s): …`, exit 2 (:9431-9439). `--only A,B` with a space is silently ignored and runs all 64 (skill SC-625).
- **Recommended guard (in the harness, not jest).** jest cannot import the harness: it runs `main()` and `mkdtempSync` at module load. Splitting SCENARIOS into its own module would be a large diff.
  - Add `const LIFECYCLE_PARTS = [[…ids…], …]` right after SCENARIOS.
  - Add `checkParts()` at the top of `main()`, inside the try, so the scratch dir is still cleaned. It fails with exit 2 when an id is in no part, in two parts, or is not a scenario.
  - `--part=N/T`: exit 2 when T ≠ `LIFECYCLE_PARTS.length` or N is out of range; otherwise select that part.
  - `--check-parts`: print the table and exit 0 without launching anything. Run it as a step in the `test` job (about 0.2 s, no Obsidian).
  - Every matrix cell also runs `checkParts()`, so a scenario left out of every part turns all 7 cells red, not just a skip.
  - **YAML holds no ids:** `strategy: { fail-fast: false, matrix: { part: [1,2,3,4,5,6,7] } }`, step `npm run obsidian-lifecycle -- --part=${{ matrix.part }}/7`. The `/7` makes adding an eighth part to the table fail every cell until the YAML is updated, so nothing is silently skipped.
  - Alternative: a `parts` job emits `--list-parts` JSON for `fromJSON` (needs checkout + node only; adds about 15–20 s of serial latency). Not needed with `N/T`.
  - Keep `--only` for iteration, and make `--part` and `--only` mutually exclusive (exit 2).

## 5. CI cost and layout

- **This host:** Intel i7-8750H, `nproc` 12 (6C/12T), 62 GB RAM, Ubuntu 22.04. The runner has 4 vCPU and 16 GB.
- **One Obsidian per part.** One spawn per run (:9484). G-S15's popout and the panes are windows of the same process. Xvfb is the only other process, so a part is about one Electron renderer plus node. It does not need 4 cores the way e2e's 4 shards do.
- **Measured GitHub step times** (Plugin CI runs 50523391701 and 50500751362, develop, 2026-12-19):

  | step | time |
  |---|---|
  | set-up + checkout + setup-node | 5–8 s |
  | `npm ci` | 57–66 s |
  | Obsidian cache restore (530 MB) | 3 s |
  | e2e step (4 shards) | 555–593 s |
  | e2e job total | 10.5–11.2 min |

  Locally the same e2e is 496 s, so the runner is about 1.1–1.2× slower on a CPU-saturating load. Lifecycle is dominated by fixed waits and timers, so 1.0–1.3× is a reasonable expectation; GitHub has to measure it.
- **Per-job estimate:** about 80 s of overhead (setup + `npm ci` + cache restore about 5 s for 365 MB, or a 17 s+ download on a miss + build 0.3 s + Xvfb/Obsidian start), plus the part.

  | part | estimate |
  |---|---|
  | 1 | ~4.4–5.3 min |
  | 2 | ~6.8–8.4 |
  | 3 | ~8.1–10.1 |
  | 4 | ~6.2–7.7 |
  | 5 | ~7.9–9.8 |
  | 6 | ~6.2–7.7 |
  | 7 | ~4.7–5.7 |

  The matrix finishes in about 10 min wall-clock, about 50–55 runner-minutes in total. That is free on a public repo, but it uses 7 of the 20 concurrent standard-runner slots per run.
- **Build:** `build-no-check` takes 0.33 s locally (≈1 s on CI per the `Bundle must build` step). Seven builds are fine; sharing an artifact would cost more than it saves. `npm run obsidian-lifecycle` builds by itself, as `npm run e2e` does.
- **Timeouts** (same reasoning as the e2e job): step `timeout-minutes: 15`, which is twice the longest part plus slack, so a hung Obsidian is killed and the upload step still runs. Job `timeout-minutes: 20`. Same `concurrency` group pattern as e2e, with its own prefix (`lifecycle-${{ … }}-${{ matrix.part }}` or a per-workflow group), and `permissions: contents: read`.
- **Cache:** use a separate key, `dse-lifecycle-obsidian-${{ runner.os }}-${{ runner.arch }}-<app>-<installer>-launcher-<launcherVer>`, with `path: ~/.cache/dse-lifecycle-obsidian` (or the e2e path, with lifecycle's own key). The e2e key is immutable and holds 1.14.4 plus chromedriver; restoring it does not contain 1.15.1, and a combined key would make each job download both. Restore/save are split and saved only when complete, exactly like e2e. The completeness test is `[ -x …/Obsidian-$inst/obsidian ] && [ -f …/obsidian-$app.asar ]`. On a cold key all 7 cells download at once (17 s each here) and race to save; the first save wins and the others log "unable to reserve", which is harmless. Optionally let only `matrix.part == 1` save. Cache budget: e2e 530 MB + lifecycle 365 MB + Playwright, well under 10 GB.
- **Failure evidence:** a FAIL prints `… FAIL: <assertion> [shot <path>]`. The PNG is at `$TMPDIR/dse-obsidian-lifecycle-XXXXXX/shots/<id>-FAIL.png` (:1066-1070), and the whole scratch dir (vault + udd with an asar copy, about 30 MB) is kept and announced as `temp dir kept`. In CI, set `TMPDIR: ${{ runner.temp }}/lifecycle` on the step. Upload `${{ runner.temp }}/lifecycle/dse-obsidian-lifecycle-*/shots/` and `…/vault/` (exclude `udd/`), with `if: failure() || cancelled()`, artifact name `lifecycle-part-${{ matrix.part }}-${{ github.run_attempt }}`, retention 14 days. Also tee the step log to a file and upload it, since the outcome lines are the main evidence.

## 6. The extra version cell

- **If the pin is 1.15.1**, the brief's "part 7 on 1.15.1" cell **is the main run** and costs nothing extra.
- **The 1.16 slice cannot be a CI cell until 1.16 is public.** It needs the Insider secret, and fork PRs do not get secrets. Coverage stays as today: Scott's local Insider run.
- **When 1.16.x goes public**, bump the pin to it and add one `part: 7-1.15.1` cell:
  - command: `npm run obsidian-lifecycle -- --part=7/7 --obsidian-app=1.15.1` (or `DSE_LIFECYCLE_PIN=1.15.1`)
  - cost: about 4.7–5.7 min of runner time; 365 MB more download and cache if it uses its own installer 1.15.1, or 25 MB if it reuses the main installer while that is ≥ 1.15.1. The installer must not exceed the app version (§1).
  - measured today: part 7 on launcher 1.15.1 takes 200 s locally.

## 7. Flake exposure (paper)

The GitHub issue numbers in the brief could not be matched to text in the skill or the workspace docs. The mapping below goes by scenario, from the dse-verify skill.

| scenario | part | record | load-sensitive? |
|---|---|---|---|
| G-S59 | 5 | SC-561 removed the 8× CPU throttle (19/19 at load 4–62). SC-727 (2026-12): "failed under load, passes alone" (skill :1603, :1609). Likely #294. | yes, host load |
| G-S91 | 5 | SC-616 fixed timing races. Its title/apply/reopen trials re-run up to twice, only when the "host too slow to prove anything" gate trips (a bounded in-harness check, not a blanket retry). | yes, mitigated |
| G-S61 | 4 | SC-668 torn-read red on a busy host (base too). SC-557 made it load-aware (1000 ms cap). Likely #254. | yes |
| G-S63 | 3 | SC-689: one 8/9 read, then green alone and on re-run (plugin off/on redraw of a counter in a callout). Likely #267. | unclear, timing |
| G-S115 (g) | 7 | #237 per brief; no record in the skill. Green 3/3 twice here. | unknown |
| G-S97 | 6 | SC-725: red in a worktree after `npm run docs-shots` (demo-vault pollution, `DS Compendium` / `Harness`). Likely #292. | **not load**: environmental. A fresh CI checkout is clean, as long as lifecycle never runs after docs-shots in the same job. |

**Does a 4-vCPU runner with one part resemble the "loaded host"?** The reports were at loadavg 14–62 on 12 threads, from several concurrent lifecycle, e2e and shots runs. A single part on 4 vCPU is about one busy Electron renderer plus the compositor on software GL, which is probably load 1–2 of 4. That resembles a quiet host more than a loaded one, but per-core speed is lower (e2e calibration ~1.15×). The real exposure is part 5 (G-S59 + G-S91 together) and part 4 (G-S61). Measure those first and most often on GitHub.

## 8. Other differences between CI and a local run

- **Sandbox (the main risk, unverified on GitHub).** Launcher-extracted `chrome-sandbox` is not setuid root (measured). On Ubuntu 24.04, `kernel.apparmor_restrict_unprivileged_userns=1` by default blocks Chromium's userns sandbox for unconfined binaries in `/home`/`/tmp`. With neither sandbox usable, Electron aborts at start, so the harness reports `Obsidian exited during start-up` (exit 2). This host (22.04) allows userns, which is why the local runs passed. e2e is unaffected because wdio-obsidian-service passes `--no-sandbox` on Linux (`obsidian-launcher/dist/chunk-S3PDIAWB.js:1939`, cited in `plugin-ci.yml:195-197`). Fix: the harness adds `--no-sandbox` in pinned mode. The CI-only alternative is `sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0`, but it does not help a contributor on 24.04. Sources: [Chromium: AppArmor userns restrictions](https://chromium.googlesource.com/chromium/src/+/main/docs/security/apparmor-userns-restrictions.md), [Ubuntu bug 2046844](https://lists.ubuntu.com/archives/ubuntu-mozillateam-bugs/2024-October/180477.html), [Electron on 24.04](https://yvonxiao.github.io/2024/06/13/electron-on-ubuntu24.04).
- **Electron/Chrome version:** Scott's machine is Electron 21 / Chrome 106; the pinned CI installer is Electron 43 / Chrome 150. A behaviour difference shows up as a CI-only red. Parts 2–6 have never run on Electron 43; part 1 (on 1.14.4's Electron 43.7.7) and part 7 have.
- **GPU:** Xvfb in both places, so Chromium software rendering (SwiftShader) either way; no `--disable-gpu` needed. The runner has no GPU.
- **Fonts:** this host has 526 `fc-list` faces; the runner image has fewer. Lifecycle assertions read geometry live (scroll tops, sizer heights) rather than comparing against stored px, so fonts are a low risk. G-S8 and G-S42 compute their parking positions at run time.
- **Locale/timezone:** the harness has 0 `Date`/`Intl`/`toLocale` uses. Runner TZ is UTC versus America/New_York here; LANG is C.UTF-8 versus en_US.UTF-8. Low risk.
- **Window size:** fixed by the harness (`--window-size=1440,1100` on a 1600x1200x24 Xvfb), identical everywhere.
- **/dev/shm:** the runner is a VM, not a container, with a normal tmpfs /dev/shm; 32 GB here. Not a concern. It would be one if the job ever ran in a container (`--shm-size`).
- **HOME:** a clean runner HOME has no `~/.config/obsidian`, so pinned mode must not fall back to scanning it.
- **Xvfb `devbox install` fallback:** never reached on the runner (Xvfb is on PATH), but a broken PATH would try to run devbox. Fail fast in CI with `XVFB_BIN=$(which Xvfb)`.
- **Update notice:** Obsidian 1.15.1 may see an update when 1.16 goes public and show the "Update Available" Notice over the right sidebar. The skill notes sidebar scenarios hide `.notice-container` first; this is already handled.

## Commands and evidence

All in `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1a-survey/`:
- `r1a-meta.mjs`, `r1a-meta.sh`, `r1a-meta.log` (launcher metadata + resolveVersion, rc 0)
- `r1a-dl.sh`, `r1a-dl.log` (download 1.15.1 desktop rc 0, 17.0 s; 1.16.1 refused rc 1; build-no-check 0.33 s)
- `r1a-life.sh`
- `r1a-life-L1151.log`/`.rc` (part 7, launcher 1.15.1, 3/3, 200 s)
- `r1a-life-L1161.log`/`.rc` (part 7, launcher installer + local 1.16.1 asar, 3/3, 200 s)
- `r1a-life-L1144p1.log`/`.rc` (part 1, e2e-cache 1.14.4, 21/21, 179 s)
- `dl-meta/desktop-releases.json` (Obsidian's own release channel file)
- `obs-cache/` (365 MB private launcher cache), `bundle/` (built main.js/styles.css/manifest.json), `home-L*/` (private HOMEs)

**Drive-by fixes:** none.

**Follow-ups:**
- The issue-number to scenario mapping in §7 is inferred and should be checked by the owner on the tracker.
- G-S115 (g) / #237 has no record in the skill.
- The dse-verify skill and `visual-harness/README.md` should say lifecycle's local numbers were measured on installer 1.1.16 (Electron 21).
- `obsidian-lifecycle.mjs` `resolveXvfb()` runs `devbox install` as a side effect.

Tree state: worktree `git status --porcelain` was empty before and after. Ignored `main.js` and `styles.css` were written by `npm run build-no-check`; they are gitignored, and I left them because r1b was running concurrently. Nothing was written to `~/.cache/dse-e2e-obsidian` or `~/.config/obsidian`; both were read only.
