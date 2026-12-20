# gh323 r5a: adversarial review of `gh323-ci-gates` @ b2905b84 (fonts/shots, freeze, scope; shots-freeze job, red paths 2 and 4)

**Executive summary**
1. VERDICT: **APPROVE WITH FIXES.** BLOCKER 0, HIGH 0, MEDIUM 2, LOW 6, INFO 8. Nothing I found breaks CI as configured; the two MEDIUMs are holes in the claim that the frozen bytes are portable to any contributor's machine and that the self-check proves the harness config is loaded.
2. M1: the bytes depend on the host LOCALE. No `lang` and no browser locale is set, so Blink follows `LANG`. With `LANG=tr_TR.UTF-8`, `text-transform: uppercase` draws `PREREQUİSİTE`: 64/64 PNGs and 30/30 frozen in a 4-element subset moved, and `npm run freeze` failed. de_DE / en_GB / C.UTF-8 / TZ do not move the bytes. A one-line fix is proven (narrowed run: 40/40 back to the reference under tr_TR).
3. M2: the start-up self-check tests only whether this host's own fontconfig answers differently, not whether the harness config is loaded. With the harness config rejected (malformed template) and a user fontconfig like the GitHub runner's (the 6 families the same, rgba none), it printed `self-check OK`. On the runner itself only `rgba=rgb` tells the two apart. A sentinel family is proven to tell them apart on both hosts.
4. Verified myself: full `DSE_SHOTS_STRICT=1 npm run shots` rc 0 in 693 s, 656 PNGs, `freeze OK (320/320 …)`, `host-copy pin OK`. All 656 hashes are identical to the r2c, r4, r1b-run1 and both runner lists. The baseline is 280 old lines (byte-identical, same order) + 40 additions = r2b's names, 0 duplicates. `main.js`/`styles.css` are identical to develop's build. No open contributor PR touches any path in the diff.
5. Red paths on GitHub: probe 2 (frozen print byte moved), run 50557048634: `shots-freeze` was red at the **Freeze check** step with 40 named mismatches. The artifact held 40 PNGs + a 40-line `freeze-lines.txt`, and nothing wrote the baseline. Probe 4 (font corrupted), run 50557051891: `shots-freeze` was red in 1m09s at the font manifest check, before Chromium launches (freeze skipped); jest in `test` was red too.
6. Probe branches pushed (delete them): `gh323-probe-red-a-2` (9f626ece), `gh323-probe-red-a-4` (189b2788).

---

## Findings

### MEDIUM

**M1. The frozen bytes depend on the host locale (LANG). A Turkish or Azeri contributor gets a false FREEZE VIOLATED.**
- Where: `visual-harness/shoot.mjs:7631` (`chromium.launch(... { env: hermeticFonts.env })`: the env passes `LANG`/`LC_ALL`/`LANGUAGE` through, and no `--lang`/`locale` is given). `visual-harness/index.html:2` (`<html>` has no `lang`). `styles-source.css` has 18 `text-transform: uppercase` rules.
- Failure scenario: a contributor whose shell has `LANG=tr_TR.UTF-8` runs `npm run shots && npm run freeze`. Blink's default locale is then `tr`, and uppercase `i` becomes `İ`. Every PNG with an uppercased `i` moves, and freeze fails on files their change never touched. The README/CONTRIBUTING promise "byte-identical on a maintainer's machine, on a contributor's" (`fonts/README.md:5`) does not hold. CI is unaffected (runner LANG is C.UTF-8, which gives en-US).
- Evidence: narrowed runs (negotiation, title, roll, featureblock), compared with `gh323-r4-shots.sha256`:
  - `LANG/LC_ALL=tr_TR.UTF-8 LANGUAGE=tr` (+TZ): 64 produced, **0 identical, 64 differ (30 frozen)**, freeze `FREEZE VIOLATED (16 checksum mismatches …)` (negotiation + title subset).
  - `TZ=Pacific/Kiritimati` alone, `de_DE.UTF-8`, `en_GB.UTF-8`, `C.UTF-8`: 32/32 identical each.
  - Screenshots: `img/title-print-tr.png` shows the label `PREREQUİSİTE`; `img/title-print-ctl.png` shows `PREREQUISITE`.
- Fix (proven on a narrowed run): at `shoot.mjs:7631` launch with
  `{ env: { ...hermeticFonts.env, LANG: 'C.UTF-8', LC_ALL: 'C.UTF-8', LANGUAGE: '' }, args: ['--lang=en-US'] }`.
  With that patch (applied in my scratch clone and then reverted), `LANG=tr_TR.UTF-8` gave **40/40 identical** and `en_US.UTF-8` gave 40/40 identical (negotiation, title, roll). The fixer must still run one full sweep to confirm 656/656. Alternatively, pass `locale: 'en-US'` to all four `newContext` calls (`shoot.mjs:974, 1224, 7645`, `hermetic-fonts.mjs:187`); I did not test that route.

**M2. The font self-check only shows that THIS host's fontconfig answers differently. It does not show that the harness config is loaded.**
- Where: `visual-harness/hermetic-fonts.mjs:144-153` (`EXPECTED_PLATFORM_FONTS`: sans-serif/Arial → Liberation Sans, system-ui → DejaVu Sans, monospace → DejaVu Sans Mono, serif/Times New Roman → Liberation Serif) and `:166-178`. Claimed in `visual-harness/README.md:171` ("Proof it is in force") and in r2b's report.
- Failure scenario: Chromium rejects or ignores `dist/fonts.conf` and silently uses the host config. The trigger could be a future Playwright Chromium with a different bundled fontconfig, an unreadable path, or a template edit that slips past jest. On a host whose own config gives those same six answers with rgba none, the self-check passes and the run renders with host fonts. A stock Ubuntu with fonts-liberation2 + fonts-dejavu and no subpixel rule is such a host. On the GitHub runner, the six family answers from the host config match the harness's exactly (r1c: Arial → Liberation Sans; DejaVu for system-ui/mono). Only the coloured-pixel test catches it there, and that rests on one file in the runner image, `/etc/fonts/conf.d/10-sub-pixel-rgb.conf`.
- Evidence:
  - `badtpl`: template malformed (`--` inside a comment, r2b's original bug), Scott's host config. The self-check FAILS (`sans-serif drew with "Arimo"`, `serif … "Tinos"`). So the config really was rejected and the check works on this host.
  - `badtpl-runnerlike`: same malformed template + a private HOME whose `~/.config/fontconfig/fonts.conf` gives the runner's answers with rgba none. Result: **`shots fonts: self-check OK (…)` ×3, rc 0, freeze OK**, rendered with the HOST config. The bytes happened to equal the reference here (same font builds on this host). On a host with other builds they would not, and nothing would say why.
  - The README's "unlisted" claim is related: see L1.
- Fix (proven in Chromium): add a sentinel only the harness config defines to `fonts/fonts.conf.in`:
  `<match target="pattern"><test name="family"><string>dse-hermetic-sentinel</string></test><edit name="family" mode="assign" binding="strong"><string>DejaVu Serif</string></edit></match>`.
  Then add `'dse-hermetic-sentinel': 'DejaVu Serif'` to `EXPECTED_PLATFORM_FONTS`. Measured with a scratch Playwright probe (`sent/probe.mjs`, `sent/out.log`):
  - harness config loaded → sentinel = `DejaVu Serif`, on Scott's host and under the runner-like HOME;
  - config rejected → sentinel = `Liberation Serif` (runner-like HOME) or `Tinos` (Scott's host).
  It tells the two cases apart wherever it runs. Keep the six family checks and the rgba check as they are. Note: a font-family value in a `style="..."` attribute must use single quotes around the JSON-quoted name; my first probe got this wrong.

### LOW

**L1. An unlisted font file that is not named `.ttf/.otf/.ttc/.woff/.woff2/.pfb` gets loaded without being sha-checked. The README says an unlisted file fails the run.**
- Where: `hermetic-fonts.mjs:79` (`FONT_EXT`), `:111-114`; README `visual-harness/README.md:162-163` ("A missing, altered or unlisted file fails the run"). The emoji `<dir>` (`fonts.conf.in:67`) also loads every file in `dist/emoji-font/`, and nothing checks that directory beyond the one pinned file. A crash between `writeFileSync(tmp)` and `renameSync` (`emoji-font.mjs:55-56`) would leave a `*.tmp` there, which fontconfig scans too.
- Evidence: I copied a host font to `visual-harness/fonts/zz-extra.bin`. The run was rc 0 with `self-check OK`, and `FONTCONFIG_FILE=dist/fonts.conf fc-list` listed `fonts/zz-extra.bin: DejaVu Sans` next to the vendored DejaVu Sans. Fontconfig scans by content, not by extension (`.pcf.gz`, `.otb`, `.pfa`, extensionless files all load).
- Fix: in `prepareHermeticFonts`, treat every regular file in `fonts/` other than `{README.md, SHA256SUMS, fonts.conf.in, LICENSE-*.txt}` as a font, so it must be in the manifest. In `resolveEmojiFont`/`prepareHermeticFonts`, require `dist/emoji-font/` to hold exactly the pinned file (delete stray `*.tmp`).

**L2. `npm run freeze -- --allow-missing` says OK when it checked nothing.**
- Where: `visual-harness/freeze/check.mjs:70` and `:82-83`.
- Evidence (`freeze-probe.log`, cases d2/x): an empty shots dir with the repo baseline gives `freeze OK (0/320 producible OK, 320 not produced in this run (--allow-missing), 0 checksum mismatches)`, rc 0. CI does not pass `--allow-missing`, so CI is fine; this is a local footgun (wrong `--shots-dir`, or a narrowed run whose element has no print combo).
- Fix: exit 1 (or 2) when `r.ok === 0`, even with `--allow-missing`.

**L3. The shots dir is never cleared, so a local full `npm run freeze` can pass on stale PNGs.**
- Where: `shoot.mjs:55-56` (only `mkdirSync`); `check.mjs` hashes whatever is in `shots/`.
- Scenario: a full shots run, then an edit to print CSS, then a narrowed `--element=X` run or a full run that dies half-way, then `npm run freeze` with no flags. Every frozen file not regenerated is the old one, so the check can say OK about CSS it never rendered. CI starts from a fresh checkout, so it is unaffected.
- Fix: in an unnarrowed run, delete `shots/*--steel-{print,realprint}.png` (or all PNGs) at start. Or have shoot.mjs write a run stamp that freeze compares with file mtimes.

**L4. The lifecycle pin now also drives the shots-freeze host-copy pin, and the pin file's bump steps do not say so.**
- Where: `.github/workflows/plugin-ci.yml:332-343` reads `LIFECYCLE_OBSIDIAN.app` for the host-copy asar (b2905b84). `visual-harness/obsidian-lifecycle.pin.mjs:17-19` ("ON A BUMP") lists only the seven lifecycle parts.
- Scenario: someone bumps the lifecycle pin to 1.16.x/1.17 and runs the seven parts as told. `shots-freeze` then compares the button host model against the new app.css and may print `HOST COPY DRIFTED`, so the job goes red for a reason the bump steps never mentioned.
- Fix: one line in the pin comment and in the README strict paragraph: "the shots-freeze job also places this app asar for the host-copy pin: on a bump, run a full `DSE_SHOTS_STRICT=1 npm run shots` with that asar in `~/.config/obsidian/`".

**L5. Nowhere does it say that a Playwright/Chromium bump is a rebaseline event, and Playwright is a caret range.**
- Where: `package.json:71` `"playwright": "^1.61.1"` (the lockfile pins 1.61.1). The README freeze section (`:195-205`) and `fonts/README.md` "Changing the set" cover fonts only. r1b already noted that a Chromium bump needs a full rebaseline.
- Scenario: a routine `npm update` or a Dependabot bump of Playwright turns `shots-freeze` red. The contributor sees a "FREEZE VIOLATED" with no hint that it is the toolchain, and is tempted to paste the `freeze-lines.txt`.
- Fix: one paragraph in the README freeze section ("bumping playwright changes the Chromium build and can move every frozen PNG: that is a rebaseline and needs the maintainer's approval"). Consider pinning `playwright` exactly, like `obsidian-launcher`.

**L6. Strict mode does not fail where fonts are not portable, and its summary line guesses.**
- Where: `shoot.mjs:7619` (emoji only on Linux), `:7632` (self-check only when portable), `:8729`.
- Scenario: `DSE_SHOTS_STRICT=1` on macOS/Windows prints `shots fonts: NOT PORTABLE …` and still ends `shots strict: OK`. Separately, `host-copy pin not run (narrowed run)` is printed for ANY run in which the pin never printed OK, without knowing whether the run was narrowed. A full run always reaches the pin (OK, PARTIAL → exit, or DRIFTED → exit), so this is wording, not a hole.
- Fix: under STRICT, exit 1 when `!hermeticFonts.portable`. Derive "narrowed" from `args.element`/`args.bg`.

### INFO

- I1. `check.mjs`: a directory named like a frozen PNG crashes with EISDIR, exit 1 (not 2) and a stack trace (case q). Cosmetic.
- I2. The freeze artifact holds only the NEW PNGs (`freeze-out/`). No "before" image exists anywhere in CI, so a reviewer of a freeze failure must build the base locally to see what moved. Acceptable by design; worth one sentence in the README.
- I3. `actions/cache@v4` saves only when the job succeeds. If develop's `shots-freeze` is ever red, PR runs fetch app.css + emoji cold from github.com every time. Probe runs on new branches were cold too (`Cache not found … shots-pinned-downloads-6c6da42…`). The 25 MB Obsidian asar is fetched uncached on every run (accepted in r4; it took 0.5 s on the runner).
- I4. Runner load: one push is now 11 jobs (≈ 70 job-minutes against ≈ 15 before). PR run 50555484638 was created 23:45:57Z, but its jobs started 23:58Z while other runs were active (job queueing). Contributors pushing at once will queue. Not a correctness issue.
- I5. The `Node.js 20 is deprecated … forced to run on Node.js 24` warning for actions/cache, checkout, setup-node and upload-artifact @v4 shows in every job (pre-existing for the old jobs).
- I6. Portability is proven on x86-64 only (Scott's machine + runners). Skia raster paths differ by CPU, so an arm64 Linux contributor is unmeasured.
- I7. Freeze baseline parsing is lenient but never wrongly OK: CRLF, trailing spaces, a BOM, a single-space separator and uppercase hashes are all accepted, while a byte change still fails (cases f1/f2/g/u/v/n). A name with a path separator is only ever "missing": it fails a full run and is skipped under `--allow-missing` (i1/i2).
- I8. For r5b (not my section): every `lifecycle-part` cell was green on both my probe runs, 14 more cell samples. Probe 2: p1 4m13 p2 6m01 p3 7m23 p4 6m02 p5 7m20 p6 6m09 p7 4m42. Probe 4: p1 4m25 p2 6m09 p3 7m25 p4 5m58 p5 7m19 p6 6m00 p7 4m22. `lifecycle` aggregate 3–4 s, green both times. `e2e` green both (9m19, 8m40).

---

## Claims verified (my own measurements)

| Claim | Result |
|---|---|
| Full strict shots on my clone, private HOME with launcher 1.15.1 asar (`42bf7f34…b2eb`) | rc 0, **693 s** (load 2.15 → 1.58), 656 PNGs, `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)`; button 165/990, modal 46/276, capture clip 152 + 42, print-twin delta 160 ids OK |
| `npm run freeze` after it | `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)` rc 0 |
| 656 hashes (`LC_ALL=C sort`) | identical 656/656 to `gh323-r2c-shots.sha256`, `gh323-r4-shots.sha256`, `gh323-r1b-shots-run1.sha256` (pre-change local), `gh323-r2c-runner-50546387531-a1/a2.sha256` (two runner VMs) |
| A third runner VM | probe 2 run: 280 of 320 frozen equal to the baseline; the 40 others are exactly the planted stamina-pill files |
| Baseline | 320 lines; the 280 old lines byte-identical and in the same order (`grep -xF` block `cmp` = equal); 40 added = `gh323-r2b-baseline-additions.names`; 0 duplicate names (46 duplicate hashes = identical images, legal); no CR, no trailing space, all lines `^[0-9a-f]{64}  name--steel-(print|realprint).png$` |
| Harness config vs hostile env (FONTCONFIG_FILE/PATH/SYSROOT exported, hostile `~/.config/fontconfig/fonts.conf` + `~/.fonts.conf` + Arimo in `~/.fonts`, private HOME) | 64/64 identical, self-check OK. The host cannot leak in while the harness config is loaded |
| Corrupt vendored byte / removed file / template → empty dir / malformed template (Scott's host) | exit 1 ×3 each (`sha256 differs`, `missing:`, self-check NOT in force ×2); 0 PNGs written |
| Emoji pin | corrupt cache: deleted and refetched OK. Truncated download (5,000,000 B): CLI rc 1 `HASH MISMATCH … not stored` (dir left empty); non-strict warns, rc 0; strict rc 1. Offline: non-strict warns rc 0, strict rc 1. 4 concurrent cold fetches: all OK, 1 file, correct sha, no leftover tmp |
| Freeze exit codes (scratch dirs/baselines, `freeze-probe.log`) | 0 match · 1 altered byte · 1 missing (full) · 0 missing + `--allow-missing` · 1 empty dir (full) · **0 empty dir + `--allow-missing` (L2)** · 2 no dir · 2 duplicate name · 2 empty baseline · 2 comment line · 2 unknown arg / `--shots-dir X` · 1 zero-length PNG · 0 + `::warning` for an unlisted frozen PNG under `GITHUB_ACTIONS=true` · 1 + `::error` for a violation under GHA · 1 for mismatch + `--allow-missing` |
| Licences / provenance | 12 files, 5,511,752 B, `sha256sum -c` all OK. Every file byte-identical to this Ubuntu host's packaged copy. LICENSE-DejaVu.txt (Bitstream Vera + PD) and LICENSE-Liberation.txt (OFL 1.1) present. No proprietary font. Emoji OFL 1.1, 10,643,852 B as pinned |
| `main.js` / `styles.css` | `npm run build-no-check` at b2905b84 and at 230514d0 (scratch worktrees): main.js `a1ded33f…b3af` both, styles.css `0e8d6e3c…d536` both |
| Diff scope | 35 files, all under `.github/`, `visual-harness/`, `test/unit/build/`, `package.json`, `package-lock.json` (+1 line each) |
| Open PRs | 9 contributor PRs (#313–#322); none touches any path in this diff (the overlap list is #326 only), so each needs only a rebase. Not tested whether their code moves frozen bytes (#319 stamina/hero views and #320 stepper could, for real reasons) |
| jest skips | CI (PR run test job): 15627 passed / 4 skipped / 15631. Local (r4): 15630 / 1. The 4 skips are `printTwinDeltaAllowedSet.test.ts:374` (no cached sheet in `test`), `token-coverage.test.ts:56` (2, no workspace), `migrationCensus.test.ts:45`, all pre-existing and outside the diff. The 4 new test files have no conditional skip and run in CI (probe 4's `test` job failed 4 of them on the corrupted font) |
| `shots-freeze` static | `permissions: contents: read`; concurrency `shots-freeze-<PR ref | run_id>` (a push to develop can never be dropped or cancelled; PR runs cancel only their own predecessor); step timeout 20 < job 30, so a hung sweep still reaches the `failure() || cancelled()` upload; artifact name has `run_attempt`; no `continue-on-error`, no retry; `on.push.branches: [main, develop]` (no probe leftovers); `e2e` untouched by this job's hunk. Fork PRs: no secrets used, a cache save failure is a warning, upload-artifact works, so no step fails for a fork |

## Red-path probes on GitHub

| Probe | Branch / commit | Run | Result |
|---|---|---|---|
| 2: frozen print byte moved (`.dse-stamina__pill` print background `#fff` → `#e8e8e8`, both the `@media print` and `[data-dse-print='on']` arms) | `gh323-probe-red-a-2` @ 9f626ece | 50557048634 | `shots-freeze` **failure at step 10 "Freeze check"** (sweep step 9 green: `shots strict: OK …; host-copy pin OK`). Log: `FREEZE VIOLATED (40 checksum mismatches, 0 missing)` + 40 `mismatch:` lines + `##[error]FREEZE VIOLATED — 40 mismatched …`. Artifact `shots-freeze-out-1` (3.9 MB): `shots.log` + `freeze-out/` with the 40 moved PNGs + `freeze-lines.txt` (40 paste-ready lines). Nothing writes the baseline (read-only token, no write step). Other jobs green: test 5m28, e2e 9m19, all 7 cells, `lifecycle`. shots-freeze 11m52 (sweep 10m17) |
| 4: vendored font corrupted (4 bytes at offset 4000 of `DejaVuSans.ttf`) | `gh323-probe-red-a-4` @ 189b2788 | 50557051891 | `shots-freeze` **failure in 1m09s at step 9**, from `prepareHermeticFonts`: `sha256 differs: DejaVuSans.ttf (expected 690243adfefe…, found 7e9db196c6fa…)`. This is before Chromium launches, so before the self-check; step 10 freeze skipped; artifact `shots-freeze-out-1` (933 B, shots.log). `test` also red (5m52): 4 `hermeticFonts.test.ts` cases. Cells/e2e/lifecycle green |

Both probe commits add only their branch name to `on.push.branches` + the defect. Delete: `git push origin --delete gh323-probe-red-a-2 gh323-probe-red-a-4`.

## Drive-by fixes
None (review only). The M1 patch to `shoot.mjs` was applied in my scratch clone only, to prove the fix, and reverted with `cp` from a saved copy. Template/font edits for the probes were restored with `git checkout` / file moves. Clone `git status --porcelain` is empty at the end; workspace and effort worktree untouched.

## Follow-ups
- M1, M2, L1–L6 as above, for the fixer.
- Not done: a full sweep with the M1 patch (only narrowed). The sentinel (M2) was proven with a standalone Playwright probe, not wired into `shoot.mjs`. Concurrent full `shoot.mjs` runs were not tried (they would share `shots/` and `dist/fonts.conf`; not a supported use).

## Artifacts (all under `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r5a-review/`)
- Clone: `dse/` (b2905b84 detached, clean)
- Full sweep: `full.sh`, `full-shots.log|.rc`, `full-freeze.log|.rc`, `full.sha256` (= `n-full.sha256`), `full.start|end|uptime`
- Narrowed runs: `narrow.sh`, `cmp.sh`, `n-<id>.log|.rc|.sha256` for c1, c2, hostile, locale, tz, de, gb, cutf, tr, ctl, badtpl, badtpl-runnerlike, emptydir, corruptfont, removefont, extrafont, trfix, usfix; env files `env-*.sh`; hostile configs `cfg/hostile.conf`, `homeHostile/`, `homeRunnerlike/`
- Locale evidence: `img/title-print-tr.png`, `img/title-print-ctl.png`
- Sentinel probe: `sent/probe.mjs`, `sent/run.sh`, `sent/good.conf`, `sent/bad.conf`, `sent/out.log`
- Emoji: `emoji-probe.sh`, `emoji-probe.log`, `e2b|e2c|e3a|e3b|e5.log`, `e4-*.log`
- Freeze: `freeze-probe.sh`, `freeze-probe.log`, `fz/`
- Build identity: `bld.sh`, `bld.out`, `bld-head.log`, `bld-base.log`
- CI: `p2-shots-job.log`, `p4-shots-job.log`, `p4-test-job.log`, `pr-test-job.log`, artifact `art-p2/` (shots.log, freeze-out/ 40 PNGs + freeze-lines.txt), `prs.txt`, `diff-paths.txt`
