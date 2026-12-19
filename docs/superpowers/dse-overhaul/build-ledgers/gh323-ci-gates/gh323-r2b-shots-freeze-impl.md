# gh323 r2b — portable shots bytes, in-repo freeze, strict mode, `shots-freeze` job (implementation report)

**Executive summary**
1. DONE_WITH_CONCERNS. 8 commits on `gh323-ci-gates` (plugin worktree, NOT pushed), `230514d0..efade940`: 4f06d959 fonts, f012523b freeze, 8c79a2c9 strict, 0458ad70 CI job, e9a85748 + 9733eb0e + 3a12e72c config fixes, efade940 test fix. `origin/develop` still `230514d0`.
2. Local, config proven IN FORCE (start-up self-check): 656 PNGs rc 0, 692 s. Frozen class 320/320 identical to r1b run 1 (so 280/280 of the maintainer baseline lines: scratch `check-freeze.sh` = `freeze OK (280/280 …)`). All 656: 646 identical, 10 differ = `featureblock*--steel-dark/light` (emoji icons, no emoji font vendored: 11 MB, see Decision needed). Hostile `FONTCONFIG_FILE` (r1b's rgb / nodejavu configs): 252/252 identical each.
3. **The first T1 "proof" was vacuous.** fonts.conf had `--` inside an XML comment, fontconfig rejected it and Chromium silently fell back to the HOST config, so 252/252 and 656/656 proved nothing. Found when the first runner probe still produced the old runner bytes. Fixed, plus a jest well-formedness test and a start-up self-check (browser must resolve the families to the vendored fonts and draw grayscale text, else exit 1). With the real config, 4 frozen negotiation PNGs moved until Liberation Serif was vendored (matrix: bold fallback glyph route; see §1).
4. Vendored set: 12 files, 5,511,752 bytes (DejaVu Sans R/B/Oblique, Mono R/B, Serif R/B; Liberation Sans R/B/I, Serif R/B), Ubuntu package builds (upstream release files differ in sha256), licences DejaVu = Bitstream Vera + public domain, Liberation = OFL 1.1. No Arimo/Apache, no Noto.
5. GitHub runner (ubuntu-24.04 image 20261129.29.1): config in force; run 50538586831 attempt 2 = 656/656 identical to local, 320/320 to my local frozen, 280/280 to the old baseline lines; attempt 1 (other VM) `freeze OK (320/320)` (artifact lost to my rerun, log only). Answer to r1c's open question: the runner's rgba comes from `/etc/fonts/conf.d/10-sub-pixel-rgb.conf`.
6. `npm run freeze` + `visual-harness/freeze/baseline.sha256` = 280 old lines byte for byte + 40 new (additions only, 0 duplicates, 20 fixtures). `DSE_SHOTS_STRICT=1` proven both ways. Job `shots-freeze` added; real workflow on `gh323-probe` run 50541697177 (attempts 1+2): test/e2e/shots-freeze all green; shots-freeze 11m19s and 10m08s; each `freeze OK (320/320 …)`, `shots strict: OK (0 skipped gates; … PARTIAL)`.
7. Gates: tsc clean · lint 0 err/1 warn · lint:review 0/42 (0 new) · jest 15609 passed/1 skipped (15606/4 in CI) · shots strict rc 0 (button 165/990, modal 46/276, clip 152+42) · freeze 320/320 · parity 0 GAP/0 undeclared, rc 0.
8. Decision needed (owner): emoji font (10 non-frozen PNGs show the missing-glyph box on EVERY machine now). Also first run on GitHub that includes `test` caught a CI-only bug in my own test (fixed, efade940).

Evidence dir (scratch, may be cleaned): `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r2b-impl/` (written `$S`). Copies of the key evidence sit next to this report as `gh323-r2b-*`.

---

## 1. T1 — hermetic fonts: what was built, and what went wrong on the way

Files (plugin worktree `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`):
- `visual-harness/fonts/` — 12 `.ttf`, `SHA256SUMS`, `fonts.conf.in` (template, no machine path), `README.md` (per file: family, version, package, sha256, licence), `LICENSE-DejaVu.txt`, `LICENSE-Liberation.txt` (the Debian copyright files, which carry the full licence text).
- `visual-harness/hermetic-fonts.mjs` — `prepareHermeticFonts()` (verifies every font against `SHA256SUMS`, fails on missing / altered / unlisted; writes `visual-harness/dist/fonts.conf` with absolute `<dir>` and a cache dir under `dist/`; returns the browser env = process.env minus every `FONTCONFIG_*` plus `FONTCONFIG_FILE`/`FONTCONFIG_PATH`), and `selfCheckBrowserFonts()`.
- `shoot.mjs`: `chromium.launch({ env })` on Linux unconditionally; prints `shots fonts: harness fontconfig (12 files, sha256-verified, rgba none) — visual-harness/dist/fonts.conf`, then `shots fonts: self-check OK (sans-serif -> Liberation Sans, system-ui -> DejaVu Sans, monospace -> DejaVu Sans Mono, serif -> Liberation Serif, Arial -> Liberation Sans, Times New Roman -> Liberation Serif; text grayscale-antialiased)`. On macOS/Windows: `shots fonts: NOT PORTABLE on <platform> … Carrying on.` `parity`, `obsidian-shots`, `docs-shots`, `shot-url` untouched.
- Config: one `<dir>`, no conf.d include, `antialias` true, `hinting` true, `hintstyle` hintslight, `autohint` false, `rgba` none, `lcdfilter` lcddefault (exactly what `fc-match -v` resolves on the maintainer machine: hintstyle 1, lcdfilter 1, antialias, no rgba), the unknown-family→sans-serif rule of the distro's 49-sansserif, aliases sans-serif/serif/monospace/Arial/Helvetica/Times New Roman/Times.
- Size: 5,511,752 bytes of fonts (under the 6 MB line). Emoji would add 11,085,148 (see Decision needed).

**What went wrong (the honest sequence).**
1. First version: `--font-print` inside an XML comment. Fontconfig: `Double hyphen within comment` → `Cannot load config file` → Chromium used the host config. The first narrowed and full runs (252/252, 656/656, hostile 252/252) were therefore the host config comparing with itself. The first runner probe (run 50532416905) gave exactly r1c's old runner bytes, which exposed it (`DEBUG=pw:browser` shows `Fontconfig error: …` on the browser's stderr). Diagnosis run 50533711271 (variants none/rgb/norgba/emptydir/nonexist/debug, local vs runner) showed that no variant moved any byte: the env was never in force.
2. Fixed in e9a85748: comment reworded; jest test parses the template and its rendering with a real XML parser and shows the check can fail; **start-up self-check** so this cannot recur silently (browser asked, via CDP `CSS.getPlatformFontsForNode`, what each family draws with, plus a screenshot test for coloured pixels). Variants re-run locally with the config in force: `rgb` moves bytes (17,571 coloured pixels, self-check fails it), `emptydir` moves 4/8, `none`/`norgba` = host default bytes 8/8.
3. With the config in force 4 frozen files moved: `negotiation-{appeal,checked,ended,narrow}--steel-realprint`, a 22×22 px diamond/check at `font-weight 500..700`. Cause (measured with `FC_DEBUG` and a family×weight×glyph matrix, `gh323-r2b-glyph-matrix-*.txt`): Blink first asks for its standard serif `Times New Roman`; on the maintainer machine that resolves (Tinos) and the per-character fallback then draws the glyph from the regular DejaVu Sans file with synthetic bold. Without any metric-compatible Times face the route is a weight-aware sort and Chromium picks DejaVuSans-Bold. Fix 9733eb0e + 3a12e72c: vendor Liberation Serif Regular/Bold and alias Times New Roman/Times to it; the matrix then equals the host default for every ◇ ✓ case (only the substitute's font NAME differs: Liberation vs Arimo/Tinos). That is attempt 3 of the ~6 allowed; no baseline line was touched.

**Local proofs with the config in force** (log paths under `$S`):
| run | result |
|---|---|
| narrowed statblock,skills,initiative,roll (`n3.log`, `n3.cmp.txt`) | 252/252 files identical to r1b run 1 (all 4 modes) |
| same, caller exports hostile `FONTCONFIG_FILE=r1b-fc-rgb.conf` (`hostile-rgb3.*`) | 252/252, self-check OK x4 |
| same, hostile `r1b-fc-nodejavu.conf` (`hostile-nodejavu3.*`) | 252/252, self-check OK x4 |
| full `DSE_SHOTS_STRICT=1 npm run shots` (`full4.log`, 692 s, rc 0, 656 PNGs) | vs `gh323-r1b-shots-run1.sha256`: **646 identical, 10 different** (`featureblock`, `-featstyle-flat`, `-narrow`, `-stats`, `-stats-ledger`, each `--steel-dark` and `--steel-light`); **frozen class 320/320 identical** |
| scratch copy of `check-freeze.sh` + the 280-line baseline | `freeze OK (280/280 frozen print PNGs byte-identical — steel-print twin + steel-realprint since SC-170)` |
| `npm run freeze` | `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)` |

The 10 differing files: the `⭐️` and `❇️` feature icons (`.dse-fb__feat-icon`) are drawn by Noto Color Emoji on the maintainer machine and on the runner; this font set has none, so Chromium draws the missing-glyph box (checked visually, `$S/diffview/featureblock-stats--steel-dark.png`). Not frozen class; every machine now draws the same box (runner = local, see §2). Other emoji in the sources (🗡 🔳 ☠) are in no frozen capture.

Local hash list: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r2b-shots-hermetic.sha256` (656 lines, `full4`).

## 2. T2 — GitHub runner (throwaway branch `gh323-probe`, force-pushed only)
Runner: ubuntu-24.04, image 20261129.29.1, 4 cores, Playwright 1.61.1. Answers to r1c's open question (`env.txt`, run 50532416905): `fc-match -v sans-serif` there says `rgba: 1` (rgb), `hintstyle 1`, `lcdfilter 1`; `/etc/fonts/conf.d` contains **`10-sub-pixel-rgb.conf`** and `10-yes-antialias.conf` (the maintainer machine has `10-antialias.conf`, no sub-pixel file). That file is the source of the runner's rgb.

| run | code | result |
|---|---|---|
| 50532416905 | config silently broken | runner bytes == r1c's old list 656/656; freeze would fail 165 (`env.txt`: conf.d listing) |
| 50533711271 | diagnosis variants | no variant moved any byte, local or runner → env not in force |
| 50535069900 | e9a85748 (config in force, no Liberation Serif) | runner vs local `full3`: **656/656 identical**; vs baseline: 4 negotiation mismatches (same as local) |
| 50538586831 attempt 2 | 3a12e72c | shots 543 s, rc 0, `freeze OK (320/320 …)`; **runner vs local `full4`: 656/656 identical, frozen 320/320, new 320-line baseline 320/320, the old 280 lines 280/280**; hash list `gh323-r2b-runner-50538586831.sha256` |
| 50538586831 attempt 1 | 3a12e72c, other VM | shots 690 s, rc 0, `freeze OK (320/320 …)`, 656 lines, button 165/990, modal 46/276, clip 152+42 in the log. Its artifact vanished when I clicked rerun before downloading, so only log evidence; both VMs therefore agree with the baseline on all 320 frozen files, and VM 2 agrees with local on all 656. |

Stop rule 2 (runner differs from local on a frozen file) did not trigger on the final code: the 165-file difference seen in run 50532416905 was the vacuous config, diagnosed in one variants run.

## 3. T3 — `npm run freeze`
- `visual-harness/freeze/check.mjs` (no new dependencies; `package.json` `"freeze"`), `visual-harness/freeze/baseline.sha256`. Semantics as briefed: mismatch → exit 1 with names; listed-but-absent → exit 1 (full run), `--allow-missing` for narrowed runs (summary says so); unbaselined produced frozen-class file → exit 0, counted, listed, one `::warning title=freeze::` under `GITHUB_ACTIONS=true`; no shots dir / unreadable, malformed, empty or duplicate-name baseline → exit 2; never writes the baseline; `--print-lines` (summary to stderr, only paste-ready `<sha256>  <name>` lines on stdout), `--collect=<dir>` (copies the mismatched PNGs + `freeze-lines.txt`, used by CI). Header comment carries the meaning and the never-edit rule.
- Baseline: `head -280` is byte-identical to the maintainer file (`cmp` silent, `md5 fce04439…` of the original unchanged); +40 lines appended, sorted by name. `diff <(sort old) <(sort new)`: 40 `>` lines, 0 `<`, 0 duplicate names. The existing file is not strictly sorted (widenings were appended), so the 280 stay in place and the 40 come after.
- The 40 added names (`gh323-r2b-baseline-additions.names`): `feature-ability-provenance`, `feature-trait-provenance`, `featureblock-narrow`, `initiative-not-set`, `initiative-not-set-live`, `initiative-refused-companion`, `initiative-refused-minion`, `initiative-rival-squad`, `prose`, `prose-chapter`, `prose-chapter-empty`, `prose-god`, `prose-monster`, `prose-movement`, `prose-negotiation`, `prose-project`, `prose-saint`, `prose-skill`, `prose-skill-group`, `statblock-narrow`, each as `--steel-print.png` and `--steel-realprint.png`.
- Tests: `test/unit/build/freezeCheck.test.ts`, 11 tests (decision: ok, mismatch, missing in both modes, unbaselined, duplicate/malformed baseline, summary wording; CLI: exit 0 / 1 + `--print-lines` + `--collect` + baseline unchanged / `--allow-missing` / `::warning` / exit 2 ×3).
- Can-fail proof (`gh323-r2b-freeze-proof.log`; on copies, real shots dir and baseline untouched, baseline sha256 before = after): real run `freeze OK (320/320 …)`; one byte appended → `FREEZE VIOLATED (1 checksum mismatches, 0 missing)`, `mismatch: characteristics--steel-print.png`, rc 1; file removed → rc 1 `missing:`; with `--allow-missing` rc 0; missing dir → rc 2; `::warning` once under `GITHUB_ACTIONS=true`. (That log was taken before the config fix; same bytes, same checker.)

## 4. T4 — `DSE_SHOTS_STRICT=1` (`shoot.mjs`)
Off by default. On: (a) right after the sheet is resolved, an app.css source other than `pinned-fetch`/`pinned-cache` (`installed-fallback`, `installed-pinned`, none resolved) prints `shots strict: FAIL (app.css source is …)` and exits 1 before any capture; (b) any sweep line containing `SKIPPED` fails at the end; host-copy `PARTIAL` is allowed and named: `shots strict: OK (0 skipped gates; app.css pinned-cache; host-copy pin PARTIAL (no pinned Obsidian asar here))` (CI) / `… host-copy pin checked)` (maintainer). Note: `installed-pinned` (offline, installed Obsidian IS 1.13.7) fails strict by the letter of the brief although it is hash-verified; say if you want it accepted.
Least invasive way to force the failure: `SC202_HOST_CSS_URL_OVERRIDE` (already honoured by `npm run host-css`) is now honoured by `shoot.mjs` too. Proof (`gh323-r2b-strict-proof.log`, narrowed `--element=roll`, cache restored afterwards, sha256s before/after identical): A strict normal → rc 0 + OK line · B cache moved aside + unreachable URL: non-strict rc 0 `installed-fallback`; strict rc 1 FAIL · C empty HOME (no asar), offline: non-strict rc 0 with `print-twin delta SKIPPED`; strict rc 1 FAIL · D sheet removed after the early check: strict rc 1 `shots strict: FAIL (1 skipped gates: print-twin delta SKIPPED …)`.

## 5. T5 — CI job `shots-freeze` (`.github/workflows/plugin-ci.yml`, +82 lines, `test`/`e2e` untouched)
ubuntu-24.04, `permissions: contents: read`, pull_request-only concurrency (`shots-freeze-` group), job timeout 30, sweep step timeout 20; steps: checkout, setup-node 24 + npm cache, `npm ci`, Playwright cache (same key as `test`) + `npx playwright install --with-deps chromium`, `actions/cache` of `visual-harness/dist/obsidian-1.13.7.asar.gz` keyed on `hashFiles('visual-harness/obsidian-app-css.pin.mjs')` (3 lines; the harness re-verifies the sha256, a cold cache just downloads), `npm run shots 2>&1 | tee shots.log` (`shell: bash` for pipefail, `DSE_SHOTS_STRICT: '1'`), `npm run freeze -- --collect=freeze-out`, and on failure/cancel an upload `shots-freeze-out-${{ github.run_attempt }}` (14 days) of `shots.log`, `visual-harness/shots/*--ERROR.png`, `freeze-out/`. No retries, no continue-on-error. The job passed the YAML parse and ran.

Probe branch `gh323-probe` = `gh323-ci-gates` HEAD (efade940) + one probe-only commit (adds `gh323-probe` to `on.push.branches`; the probe workflow file is not on it). Run **50541697177**:
| attempt | VM | test | e2e | shots-freeze | sweep step | cache | freeze line | strict line |
|---|---|---|---|---|---|---|---|---|
| 1 | 21:25:51 | success 4m12s (15606 passed/4 skipped) | success 9m28s (1017/1030 ok, 0 failed, 13 known-bug, 564/564 pairs) | success **11m19s** | 10m00s | `pinned-fetch` | `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)` | `shots strict: OK (0 skipped gates; app.css pinned-fetch; host-copy pin PARTIAL (no pinned Obsidian asar here))` |
| 2 (rerun) | 21:37:30 | success 5m38s | success 11m05s | success **10m08s** | 8m58s | `pinned-cache` | same | same with `pinned-cache` |
Earlier run 50541068814 (same shots code, 78704964): shots-freeze success 11m10s, e2e success 10m34s, **`test` FAILED**: my `freezeCheck.test.ts` CLI test asserted exact stdout while `GITHUB_ACTIONS=true` (set by Actions in the test job) makes the checker add `::error` lines. Fixed in efade940 (tests run with `GITHUB_ACTIONS` cleared); reproduced green locally with `GITHUB_ACTIONS=true CI=true`. e2e red/flake: none in these runs.

## 6. Gates (fresh worktree, all through script files)
- `npm run tsc` rc 0, clean. `npm run lint` rc 0: 0 errors, 1 warning (the known `CompendiumDestination.ts` one). `npm run lint:review` rc 0: 0 errors, 42 warnings (unchanged; 0 new).
- `npx jest` (after `dist/obsidian-app.css` cached): Test Suites 339 passed + 1 skipped; Tests **15609 passed, 1 skipped** (15588 + my 21: hermeticFonts 10, freezeCheck 11). CI `test` job: 15606 passed / 4 skipped.
- `DSE_SHOTS_STRICT=1 npm run shots`: rc 0, 656 PNGs, 692 s; button host-leak 165 kinds / 990 comparisons; modal button host-leak 12 scenarios / 11 classes / 46 kinds / 276; capture clip 152 screen + 42 print; print-twin delta 160 ids; `shots strict: OK (0 skipped gates; app.css pinned-cache; host-copy pin checked)`.
- `npm run freeze`: 320/320. `npm run parity` (run last): rc 0, 0 gaps, 0 undeclared warnings, 24 declared deferrals.

## Decision needed (owner)
**Emoji.** The set has no emoji font, so `featureblock*--steel-dark/light.png` (10 files, 5 fixtures × 2) now show the missing-glyph box where the ⭐ / ❇ icons were, on every machine (the runner agrees with local). Options: (a) vendor `NotoColorEmoji.ttf` (11,085,148 B, OFL 1.1; set → 16.6 MB, and the config would also need it listed) — restores 656/656 against r1b but adds 11 MB to every clone; (b) vendor a subset of it (needs fonttools, a modified font under OFL; unverified that Chromium draws the bitmaps identically); (c) accept the boxes: only 10 non-frozen camera shots, no gate looks at them. I did (c) and stopped, as the brief says for a set over ~6 MB. Everything frozen is unaffected either way.

## Other notes for the owner
- Consequence for Scott's flow (D4): `freeze/baseline.sha256` in the plugin repo replaces the machine-local file; a sanctioned rebaseline is a commit there. Changing a font file, `fonts.conf.in` or the vendored set moves pixels and is a rebaseline event (said in `fonts/README.md`).
- The wording of the dse-verify skill's CURRENT numbers (button 165/990, modal 46/276, clip 152+42, freeze 320) is for the docs round; I touched no workspace file.
- The throwaway branch `gh323-probe` is still on origin (HEAD `18c0806c`); not deleted (not authorised in my brief).

Drive-by fixes: none outside the task. (`visual-harness/README.md` "no CI pixel gates" sentence in the v1-limits section was edited because this change makes it false.)

Follow-ups (left alone):
1. `visual-harness/README.md:24-37` still says print and realprint are asserted byte-identical (superseded by the SC-202 r6c print-twin delta) — r1b's follow-up 1, unchanged.
2. Chromium gives no signal when it cannot load `FONTCONFIG_FILE`; the self-check is the only guard. Other harness entry points that launch Chromium (`parity`, `docs-shots`, `shot-url`) still read the host fontconfig, by instruction.
3. `shoot.mjs:51` `file://` + `path.join` is not Windows-safe (r1b follow-up 4).
4. `host-copy pin PARTIAL` stays allowed in strict until the lifecycle round gives CI a pinned asar.
5. `installed-pinned` (hash-verified installed Obsidian 1.13.7) fails strict; probably should pass.
6. Upload of the freeze evidence was not exercised on a real failure (the job never failed on final code); `--collect` itself is tested.
7. Artifacts vanish when `gh run rerun` is clicked before downloading them (cost me VM 1's hash list); the probe workflow named them per attempt, and they still disappeared.

## Artifacts
- Plugin worktree / branch (unpushed): `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, `gh323-ci-gates` @ `efade940`.
- Next to this report (`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/`): `gh323-r2b-shots-hermetic.sha256` (local, 656), `gh323-r2b-runner-50538586831.sha256` (runner, attempt 2, 656), `gh323-r2b-freeze-proof.log`, `gh323-r2b-strict-proof.log`, `gh323-r2b-baseline-additions.names`, `gh323-r2b-hermetic-narrow-and-hostile-compare.txt`, `gh323-r2b-glyph-matrix-default-and-hermetic-noserif.txt`, `gh323-r2b-glyph-matrix-hermetic-with-serif.txt`.
- Scratch `$S`: `full1..4.{log,sha256}`, `n3.*`, `hostile-*3.*`, `localvar/`, `localvar2/`, `diffview/` (PNG comparisons), `art-50532416905/`, `art-50533711271/`, `art-50535069900/`, `art-50538586831-2/`, `log-50541697177*.txt`, `test-failed-50541068814.log`, helper scripts `r2b-*.sh`.
- Probe clone: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1c-probe/dse` (branch `gh323-probe`).
- CI runs: 50532416905, 50533711271, 50535069900, 50536901338 (red: self-check expected DejaVu Serif for the generic serif after Liberation Serif was added; fixed in 3a12e72c), 50537439980 (3a12e72c probe: attempt 1 green; attempt 2 cancelled by me), 50538586831 (probe workflow, attempts 1+2), 50541068814, 50541697177 (real workflow, attempts 1+2).
