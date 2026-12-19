# gh323 r1b — shots and the freeze check in CI (survey, read + measure)

**Executive summary**
1. Locally the whole run is deterministic: two full `npm run shots` runs at develop `230514d0` gave 656/656 byte-identical PNGs (707 s / 703 s, rc 0 both), the frozen class 320/320 identical, and the scratch copy of `check-freeze.sh` reads `freeze OK (280/280 …)`. Four narrowed re-runs also matched run 1 byte for byte.
2. The frozen bytes ARE machine-dependent. r1c's GitHub-runner hashes for the same tree match this machine on only 10/160 `--steel-print` and 145/160 `--steel-realprint` files (134/280 baseline lines). The runner also agrees with itself (656/656), so neither side is flaky: the two machines simply render differently.
3. Cause (measured): the fontconfig `rgba` (subpixel) setting that Chromium's bundled fontconfig reads from the host. With `FONTCONFIG_FILE` set to a runner-like font set plus `rgba=rgb`, this machine reproduces the GitHub runner's bytes **124/124** on a 4-element frozen subset (62 print + 62 realprint; with the default config, 61/124). So it is neither the CPU nor the runner image as such. Font CHOICE is a second host input: about half of the print pages draw visible text in a system font (`system-ui` → DejaVu Sans; `'Arial'` on paper). Changing the default sans moved 61/62 print twins.
4. Three things silently degrade with rc 0. (a) The host-copy pin prints `PARTIAL` when no `~/.config/obsidian/obsidian-<v>.asar` ≥ 1.15.0 exists, which is the case on any CI runner today. (b) The app.css pin: offline with no cache gives `installed-fallback` (a warning) or `SKIPPED` on 7 host-leak sweeps, the light-island check and the print-twin delta. (c) The freeze check skips missing files and ignores the 40 frozen-class files (20 ids) that are not in the baseline.
5. Network: shots fetches `obsidian-1.13.7.asar.gz` (8.77 MB, sha-pinned) from github.com/obsidianmd/obsidian-releases on the first run, then caches it in `visual-harness/dist/`. Nothing else is fetched.
6. Recommendation: (b) base-versus-head in ONE job on ONE runner, comparing the frozen class byte for byte, with no committed baseline. Both sides use head's `node_modules`/Chromium, so a toolchain bump never trips it. Sanctioned moves come from a reviewed in-repo list in the same diff. Cost: one extra capture pass. That is about +9 min on the runner if the base runs full shots (r1c: 550 s per run), or roughly +3–4 min with a new print-only/no-gates mode (estimate). Add (d) as well: a harness-pinned `FONTCONFIG_FILE` with vendored fonts and an explicit `rgba`. It is now shown to make this machine match the runner, so local PNGs equal CI's. (d) plus a committed baseline is the cheaper alternative (+0 min), but it is Linux-only and needs a full rebaseline on every Chromium bump.

Evidence folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1b-survey/`, written `$D` below. Hash lists:
`gh323-r1b-shots-run1.sha256`, `gh323-r1b-shots-run2.sha256` (next to this report). Worktree `gh323-ci-gates`
@ `230514d0`, `git status --porcelain` empty before and after. I made no tracked edits and pushed nothing. The shots dir ends
byte-identical to run 1 (`$D/r1b-shots-final-state.sha256` = run1).

---

## 1. What `npm run shots` needs

`npm run shots` = `npm run harness:build && node visual-harness/shoot.mjs` (package.json:13). The rc of
`shoot.mjs` is the rc of the script.

**Obsidian app.css (the only network use).** `shoot.mjs:7564` awaits `ensurePinnedObsidianAppCss()` before
it launches the browser. The recipe is in `visual-harness/fetch-obsidian-app-css.mjs:17-52` and `:206-362`. The pin is
`visual-harness/obsidian-app-css.pin.mjs:42-47`: Obsidian **1.13.7**, pinned by content (app.css sha256 `f612f1e8…`,
asar.gz sha256 `69253e39…`), source
`https://github.com/obsidianmd/obsidian-releases/releases/download/v1.13.7/obsidian-1.13.7.asar.gz`. It needs no token.
- First run: `host sheet: pinned-fetch, Obsidian 1.13.7, sha256 f612f1e8…` (run 1 log line 9). It writes
  `dist/obsidian-1.13.7.asar.gz` (8,773,048 B), `dist/obsidian-1.13.7.asar` (25.8 MB), `dist/obsidian-app.css` (637,090 B) and
  `.meta.json` (`$D/r1b-shots-run1.distls`).
- Later runs: `pinned-cache`, with no network; the whole chain is re-verified (run 2, `$D/r1b-shots-run2.meta.json`).
- A completed HTTP error (404/403/5xx): a loud `PIN VERIFICATION FAILED`, exit 1 (`:351-360`, `:397-404`). This is good.
- **Offline (fetch throws) with no cache: a silent degrade with rc 0.** If any `~/.config/obsidian/obsidian-x.y.z.asar` exists, the run uses ITS
  app.css as `installed-fallback`, with a WARNING (`:284-306`). If none exists, nothing is resolved: 7 host-leak sweeps (input, table, list, inline,
  link-token, checkbox, prose; `shoot.mjs:5079,5455,5823,6397,6608,6960,7307`), the SC-127 light island (`:7798`) and
  the print-twin delta (`:8637`) print `SKIPPED (no resolved Obsidian app.css sheet)`, and the run exits 0. Worse, the
  captures themselves change. Every screen capture AND the print twin load the sheet (`snap()` sets `sheet=1` for every
  non-realprint combo, `shoot.mjs:621-638`; realprint forces it on, `entry.ts:2646-2652`). The `<link>` simply errors
  (`entry.ts:2535-2557`), so the frozen class renders without app.css. A freeze compare would catch that. Shots alone does not.
- CI has the network, so it gets `pinned-fetch`. Cache `visual-harness/dist/obsidian-1.13.7.asar.gz`, keyed on
  `hashFiles('visual-harness/obsidian-app-css.pin.mjs')`, to cut the download and to survive a github.com blip. A blip
  on a cold cache falls to outcome 3 or 4 (rc 0), so CI must grep for the degrade lines (see 5).
- `PIN DRIFT` (installed 1.16.1 ≠ pinned 1.13.7) is printed whenever a newer Obsidian is installed. It is informational, rc 0.

**Host-copy pin (`obsidian-host-pin.mjs`).** `findObsidianAsar()` (`obsidian-host-pin.mjs:85-123`) takes the
NEWEST `~/.config/obsidian/obsidian-<x.y.z>.asar`, with a floor of `PINNED_OBSIDIAN = '1.15.0'` (`:56`).
- Here (1.15.1 and 1.16.1 installed) it printed: `host-copy pin OK (6 button-reaching rules + 14 tokens × dark/light + the styles-source.css listing:
  the host model is verbatim Obsidian 1.16.1; 19 further rules … excluded …, 0 unclassifiable)`.
- With no asar ≥ 1.15.0, or no asar at all (any GitHub runner): `host-copy pin PARTIAL …`, rc 0 (`shoot.mjs:1928-1960`). r1c saw
  exactly this on the runner. The in-repo sheet-vs-model check still runs unconditionally (`:1913-1926`).
- Linux-only path: macOS keeps asars under `~/Library/Application Support/obsidian`, so a macOS run is PARTIAL too.
- Machine-dependent by design: it compares against whatever is newest locally. A contributor on a future Obsidian could get
  `HOST COPY DRIFTED` from a change that is not theirs.
- For CI to really run it, CI must place exactly one pinned asar ≥ 1.15.0 at `~/.config/obsidian/obsidian-<v>.asar`. The e2e cache holds only 1.14.4 (< floor), so
  the lifecycle pin (r1a) is the natural source if it is ≥ 1.15.0. Otherwise this check stays PARTIAL in CI by
  construction, and that should be stated, not hidden.

**Browser.** `chromium.launch()` with no options (`shoot.mjs:7566`), a context of 900×1200 at `deviceScaleFactor: 2`
(`:7567-7570`). Playwright 1.61.1 (`package-lock.json:12017-12039`), browsers.json revision **1228** =
Chromium 149.0.7827.55. Headless mode uses **`chromium-headless-shell`** (`~/.cache/ms-playwright/chromium_headless_shell-1228`;
the launch command line in `$D/r1b-gpuprobe.log`). Playwright's default switches include `--force-color-profile=srgb`,
`--enable-unsafe-swiftshader`, `--headless` and `--hide-scrollbars`. CDP `SystemInfo.getInfo` reports `rasterization:
disabled_software`, `gpu_compositing: disabled_software`, WebGL = SwiftShader. So **the GPU is never used**: every
pixel is Skia CPU raster. Timezone and locale are inherited (America/New_York, en-US here). Nothing in the harness renders a date
(grep: no `toLocale*`/`Intl`/`new Date` on a rendered path), so they do not matter.

**Fonts.** The repo ships Source Serif 4 (400/600/700, **Latin subset**) and "DSE DrawSteelGlyphs" as base64
`@font-face` in `styles-source.css:7086-7140`. Everything else is a system font, picked by Chromium's **bundled**
fontconfig. `/usr/bin/ldd` on the headless shell shows no libfontconfig, libfreetype or libharfbuzz, only `libexpat`, so
FreeType, HarfBuzz, Skia and the PNG encoder are all inside the pinned Chromium build. It reads `/etc/fonts/fonts.conf` (and so
`~/.config/fontconfig`, `~/.local/share/fonts`) unless `FONTCONFIG_FILE` is set. It honours `FONTCONFIG_FILE`; I measured that.
A CDP `CSS.getPlatformFontsForNode` probe over all 99 element:fixture pages, in both print surfaces
(`$D/r1b-fontprobe-default.txt`, nodes in `$D/r1b-fontnodes.log`), found:
- Web fonts carry ~71k glyphs. **System fonts render visible text on 45/99 pages in each print surface**:
  - print twin: DejaVu Sans Bold 1652 glyphs, DejaVu Sans 215, DejaVu Sans Mono 48.
  - realprint: Arimo Bold 1651, Arimo 187, DejaVu Sans 31, DejaVu Sans Mono 48.
- Where those glyphs come from:
  - every `.dse-collapse__title` ("Villain Actions", the skill group names, "Test tiers"), the initiative Malice / stamina
    readouts and the montage guide. They resolve through Obsidian's `--font-default` (`ui-sans-serif, -apple-system,
    BlinkMacSystemFont, system-ui, …`), and `system-ui` is the first one Chromium/Linux resolves: the fontconfig default sans.
    On paper, Obsidian's print block sets `--font-print: …, 'Arial'`.
  - characters outside the Source Serif subset fall back the same way: `≤` in the power-roll badge (SC-121 B-3), `◆ ✓ ✕`, `’`.
  - negotiation digits come from `--font-monospace-default` (`ui-monospace, SFMono-Regular, "Cascadia Mono", "Roboto Mono",
    "DejaVu Sans Mono", …`). A contributor with Roboto Mono or Cascadia Mono installed would get different bytes.
- This machine: `Arial` → **Arimo**, from `~/.local/share/fonts` (user-installed). Stock runner: `Arial` → Liberation Sans.
  `/usr/bin/fc-match` defaults here: serif DejaVu Serif, sans DejaVu Sans, mono DejaVu Sans Mono. The runner's defaults are the
  same (r1c `env.txt`). The devbox puts linuxbrew's `fc-match` first on PATH, which reports different matches (mono → Noto Sans Mono). Chromium does
  not use it. Devbox/nix provides no fonts and no fontconfig to the run (no `FONTCONFIG_*` in the devbox env, `$D/r1b-env-probe.out`).

**In-run gates, as measured locally (run 1 = run 2).** Each prints a line containing `OK`. Each FAIL path is
`process.exit(1)`, or a `failures` entry that leads to `exit(1)` at `shoot.mjs:8626-8630`. An exception thrown inside the gate block is caught at
`:7848-7853`, pushed as `FAIL sweep (exception)`, and exits 1 at the end, but it skips the gates after it.
- chrome placement OK (7)
- turn mark 20
- portrait mark 6
- pressed toggle 96
- pipette
- title line 52
- montage track widths
- quick-trio 6
- montage board scroll (#208 family, SC-326/490)
- chrome host-leak 18
- host-copy pin OK (vs 1.16.1)
- SC-127 light island (1096 tokens, 295 dark≠light)
- **button host-leak 165 kinds / 990 comparisons**
- **modal button host-leak 12 scenarios / 11 classes / 46 kinds / 276**
- input 176
- table 278
- list 352
- inline
- link token-override 1099 samples
- checkbox 116
- prose
- modal text-scale anchoring
- text scale 1626
- text scale once 114,687 over 246 loads
- print-twin delta self-tests ×2
- **print-twin delta 160 capture ids, max vertical drift 2.00 px**
- nested corner-radius
- **capture clip 152 screen + 42 print grown**

656 PNGs, 0 FAIL. The brief's "shots 592, host-leak 163/978, modal 40/240, capture clip 147" are older entries.
CURRENT in the skill says 656. The host-leak/modal/clip counts above are newer than any skill entry I found.
Soft-degrading lines (rc 0): `host-copy pin PARTIAL`, `… SKIPPED (no resolved Obsidian app.css sheet)` ×9,
`OBSIDIAN APP.CSS FETCH UNAVAILABLE … installed-fallback`, `PIN DRIFT`.

## 2. Local determinism (measured)

| | run 1 | run 2 |
|---|---|---|
| wall-clock | 707 s | 703 s |
| rc | 0 | 0 |
| sheet | pinned-fetch | pinned-cache |
| PNGs | 656 | 656 |

Machine: i7-8750H, 6C/12T, AVX2 (no AVX-512), Ubuntu 22.04, `nproc` 12, loadavg 0.2–3.4 during the runs (r1a ran
lifecycle parts concurrently; my font probe ran during run 2).
- run1 vs run2: **656/656 byte-identical**: 168 dark, 168 light, 160 print, 160 realprint, all identical.
- Frozen class: 320 files (160 `--steel-print` + 160 `--steel-realprint`), 320/320 identical.
- Against a scratch copy of the baseline: `bash $D/check-freeze.sh <worktree>/visual-harness/shots` →
  `freeze OK (280/280 frozen print PNGs byte-identical — steel-print twin + steel-realprint since SC-170)`, rc 0. Run 1's list also gives 280/280 by
  join.
- **40 frozen-class files are not in the baseline** (20 ids: `feature-ability-provenance`, `feature-trait-provenance`,
  `featureblock-narrow`, `initiative-not-set`, `initiative-not-set-live`, `initiative-refused-companion`,
  `initiative-refused-minion`, `initiative-rival-squad`, `prose` and its 10 `prose-*` siblings, `statblock-narrow`).
  `sha256sum -c` ignores them by construction, so today they have no byte protection at all.
- Narrowed re-runs (`--element=statblock,skills,initiative,roll`, 124 frozen-class files) ×2 with default fonts: 0
  differ from run 1 (`$D/r1b-fcexp-restore*.cmp.txt`).

## 3. What makes the bytes machine-dependent

Cross-machine evidence comes from r1c's runner run (GitHub, ubuntu-24.04 image 20261129.29.1, same tree;
`gh323-r1c-runner-run1.sha256`) compared with my run 1. I computed it here:

| class | identical, runner vs this machine |
|---|---|
| steel-dark | 62/168 |
| steel-light | 62/168 |
| steel-print (frozen) | **10/160** |
| steel-realprint (frozen) | **145/160** |

- The realprint files that differ are exactly the 15 `montage*`, `negotiation*` and `roll`. Those are the pages whose paper text uses DejaVu
  (`◆ ✓ ✕`, DejaVu Sans Mono digits).
- The print twins that match: ancestry, career, class, horizontal-rule ×2, chrome-collapsed-rollout/-trio, chrome-placement-trio,
  perk-narrow, prose-monster.
- r1c reports the differences as text anti-aliasing weight, in text bands, with the same dimensions. They are not layout.

Single-variable font experiments here (`$D/r1b-fcexp-*.cmp.txt`; 4 elements, 124 frozen-class files, 112 baseline
lines; each one set `FONTCONFIG_FILE` and changed one thing):

| experiment | fontconfig | frozen files moved | baseline lines that would FAIL |
|---|---|---|---|
| B "runner-ish" | DejaVu + Liberation + FreeFont + TLWG + Noto Color Emoji only, the distro conf.d rules, no user fonts | **0** (Arial → Liberation Sans instead of Arimo: same pixels) | 0 |
| C "no DejaVu" | B minus DejaVu (+TLWG), so the default sans = FreeSans | **63** (61 print twin, 2 realprint) | 57 |
| A "empty" | no fonts at all | 70 of 72 shot (initiative timed out) | 68 |
| D hintstyle | B + `hintstyle=hintfull` | **0** | 0 |
| E rgba | B + `rgba=rgb` (subpixel text) | **63** (all 62 print twin + `roll` realprint) | 57 |

**Experiment E against the runner:** all 124 frozen-class files of E are **byte-identical to r1c's GitHub-runner
hashes** (62 print + 62 realprint). With the default config and with B it is 61/124 (realprint only, 0 print twins).
E's realprint mover, `roll`, is one of the runner's 15. So the runner difference is reproduced on this
Intel AVX2 laptop by fontconfig settings alone, and **the CPU is not a factor** for this subset. Where the runner
gets `rgba=rgb` (an image conf.d file, or a fontconfig default) is unverified. Next probe on the runner:
`ls /etc/fonts/conf.d; fc-match -v sans-serif | grep -E 'rgba|lcdfilter|hintstyle'`. On this machine `/etc/fonts/conf.d`
has `10-antialias`, `10-hinting-slight` and `11-lcdfilter-default`, and no `10-sub-pixel-*` file.

Reading:
- **Font CHOICE is a real, measured host input.** A machine whose default sans is not DejaVu (Fedora, Arch with Noto
  or Cantarell, and so on), or one that has the msttcorefonts real Arial, or Roboto Mono or Cascadia Mono, renders different frozen bytes.
- Font choice does NOT explain the runner. The runner resolves the same families (r1c `env.txt`: sans and mono → DejaVu;
  Liberation present), yet its screen-media text differs even in Source Serif (the repo's web font).
- **Font rendering parameters do** (experiment E, below): subpixel `rgba` changes every screen-media text glyph, web
  fonts included. Print media renders text without it, which is why realprint is mostly stable.
- Things I ruled out:
  - Chromium version (same lockfile, the same revision 1228 on both sides).
  - GPU (software raster on both).
  - fontconfig hintstyle (experiment D).
  - The CPU, for the 124-file subset: E reproduces the runner exactly on this Intel machine.

Docker is not installed here (`docker: command not found`, no podman), so I could not run the
`mcr.microsoft.com/playwright:v1.61.1-noble` proxy.

## 4. Freeze in CI: options

Gate meaning to keep: "an existing frozen print shot changed bytes", without anyone rebaselining to get green.

**(a) Baseline generated on the GitHub runner, committed.**
- Contributor: cannot reproduce locally (10/160 print twins match), so the run is "push and read CI".
- CI: shots plus `sha256sum -c` against the committed file. +0 extra capture passes.
- Risks:
  - The runner image updates weekly (r1c ran 20261129.29.1), and the move to Ubuntu 26.04 is announced.
  - Any change to the image's fontconfig defaults (rgba, see 3) or fonts moves bytes. Cross-runner stability is unmeasured
    (r1c ran one runner twice); the CPU looks irrelevant (experiment E).
  - Every sanctioned change needs CI-produced hashes copied into the repo.
- Maintainer: the local baseline and the CI baseline diverge; two rebaseline rituals.
- Not recommended.

**(b) Base-versus-head in one job (recommended).**
- CI:
  - check out with history.
  - shoot head (`npm run shots`, all gates).
  - `git worktree add` the base: `github.event.pull_request.base.sha` for PRs, `github.event.before` for pushes.
  - give the base worktree HEAD's `node_modules` (symlink), so both sides use the same Playwright/Chromium. A
    toolchain bump then never shows up as a freeze move; only plugin source/CSS/fixture changes do. If the
    base's harness cannot build with head's toolchain, fail loud.
  - copy `dist/obsidian-1.13.7.asar.gz` in.
  - shoot the base.
  - compare the frozen class name by name.
- Rules:
  - same name with different bytes = FAIL, unless the name is listed in a sanction file the same diff adds (for example
    `visual-harness/freeze-sanctioned-moves.txt`, names only; hashes are machine-dependent).
  - a listed name that did not move = FAIL (a stale sanction).
  - a name only in base (a retirement) = FAIL unless listed.
  - a name only in head = new, allowed (today's widening).
- It is meaningful on any machine, macOS included: both sides render on the same host, so fonts, CPU and runner image cancel out.
- Contributor: the same script locally (`node visual-harness/freeze-compare.mjs --base=origin/develop`).
- Cost: one more capture pass.
  - Full shots on the base: about +9 min on the runner (r1c: 550 s per run; here ~705 s per run, of which captures ~5 min and
    gates ~6.5 min).
  - A new `--frozen-only` mode (print + realprint captures, no gates) would cut the base pass to roughly 3–4 min (estimate).
  - Base and head could run concurrently in the one job (unmeasured on 4 vCPU).
- Sanction: the maintainer reviews the sanction file in the PR, with before/after PNGs uploaded as an artifact. That
  replaces "dispatcher applies hash lines at landing" (PROJECT.md §7, skill "Freeze semantics"). The machine-local
  baseline can stay as the maintainer's own extra check or be retired; agents would no longer touch any hash file.
- It catches only what the change itself moved. That is the gate's meaning.

**(c) Pinned container (Playwright Docker image) everywhere, committed baseline.**
- It pins fonts, fontconfig and the OS libs.
- It does not pin the CPU path. On Apple Silicon the arm64 image is a different Chromium build unless it runs under amd64 emulation (slow).
- Contributors need Docker.
- A one-time sanctioned rebaseline of up to 280 lines.
- Unmeasured here (no Docker).

**(d) Vendor every font and pin fontconfig (`chromium.launch({ env: { FONTCONFIG_FILE: <repo fonts.conf> } })` plus DejaVu and
Liberation in `visual-harness/fonts/`).**
- Small change: ~4-6 font files (DejaVu Sans/Mono, Liberation Sans; free licences) plus a fonts.conf that has `<dir>` only for
  them and sets `antialias`/`hintstyle`/`rgba`/`lcdfilter` explicitly. Experiment B (DejaVu+Liberation only) reproduces this
  machine's bytes (0/124 moved). Experiment E (the same plus `rgba=rgb`) reproduces the runner's (124/124). So a pinned config
  makes local and runner bytes equal on Linux x86-64.
- The `rgba` value to pin decides which side keeps its bytes. `rgb` keeps the runner's; the current machine-local baseline
  would then need a one-time sanctioned rebaseline of about 131 print-twin + 15 realprint lines. `none` keeps the local baseline.
- This is a measured subset (124 of 320). Prove the full 320 with the vendored config on both machines before relying on it.
- Linux-only: macOS and Windows ignore fontconfig. A Chromium/Playwright bump still moves bytes.
- With (d), a committed baseline (a) becomes workable for Linux contributors at +0 CI minutes. Without (d), it does not.

## 5. Shots as a CI job

- Own job, `ubuntu-24.04`, parallel to `test` and `e2e`. Do not fold it into `test`: that job already takes 6 m 43 s (run 50523391701) and
  runs on `ubuntu-latest`.
- r1c measured on the runner: shots 550 s / 554 s per run, npm ci 47 s, Playwright install 34 s (cache hit), job 20 m 08 s
  for two shots runs. Estimate: one job with shots + a full base pass is about 22 min; with `--frozen-only`, about 14–16 min.
- It can reuse the `test` job's Playwright cache key (`${{ runner.os }}-playwright-${{ hashFiles('package-lock.json') }}`) and
  `npx playwright install --with-deps chromium`. `--with-deps` installs fonts-liberation, freefont, unifont, ipafont,
  wqy-zenhei, tlwg and Noto Color Emoji (Playwright's ubuntu24.04 deps list).
- Degrade guard (required, or the job can be green with gates skipped): fail the step if the log contains `SKIPPED (no
  resolved`, `installed-fallback`, or `FETCH UNAVAILABLE`. Treat `host-copy pin PARTIAL` as expected unless CI provides a
  pinned asar ≥ 1.15.0 at `~/.config/obsidian/`. A `DSE_SHOTS_STRICT=1` env switch in `shoot.mjs` would be cleaner (code change).
- Upload on failure:
  - the shots log.
  - `visual-harness/shots/*--ERROR.png`.
  - for a freeze failure, the moved names' base and head PNGs plus both hash lists.
  - Not the whole dir: 273 MB, the frozen class alone is 51 MB.
- Exit codes: every gate FAIL reaches a non-zero exit (static read of every `process.exit(1)` path plus the final
  `failures` check). I ran no can-fail mutation this round. `--element=` narrowed runs skip the gallery and all cross-element
  gates (`shoot.mjs:7774`), so CI must run unnarrowed.
- `npm run parity` alongside: both run `harness:build` (deterministic, the same `dist/harness.{js,css}`). Parity's
  `plugin-capture.mjs` loads the page without `sheet=1` and writes only `parity/plugin-inventory.json`. Sequential in one job:
  no interference. Concurrent: a race on `dist/harness.js` being rewritten, so avoid that. jest's
  `printTwinDeltaAllowedSet` skips until `dist/obsidian-app.css` exists (the 2 skipped in CI's `test` job today).
- Concurrency footgun (seen here): `npm run build-no-check` (lifecycle) writes `main.js`/`styles.css` at the root.
  The harness reads `dist/harness.css` built from `styles-source.css`, so it cannot affect shots.

## 6. macOS / Windows

- `shoot.mjs` is plain Node + Playwright with no Xvfb, so the gates should run on macOS. The host-copy pin is PARTIAL there
  (Linux-only asar path), and fonts resolve through CoreText/DirectWrite. So the frozen bytes cannot match any Linux
  baseline. The computed-style host-leak gates are largely font-independent; the geometry gates (capture clip, montage)
  depend on font metrics and may behave differently. All of this is unverified: I had no macOS or Windows machine.
- Windows: `pageUrl = 'file://' + path.join(dir, 'index.html')` (`shoot.mjs:51`) builds `file://C:\…`, which is likely broken.
  Unverified; `url.pathToFileURL` would fix it.
- Under (b), a macOS contributor CAN run the freeze compare locally, because base and head render on the same Mac. Under (a) and
  (c) without Docker, they cannot.

## Not verified
- Where the runner's `rgba=rgb` comes from (a conf.d file vs a default). The full 320-file equivalence under a pinned config
  (only a 124-file subset was measured against the runner).
- Cross-runner stability (several GitHub hosts).
- The Docker proxy.
- macOS and Windows.
- The minutes for a `--frozen-only` base pass.
- Can-fail proofs of each gate's exit code.

## Drive-by fixes
None.

## Follow-ups (left alone; for the owner to file)
1. `visual-harness/README.md:24-37` still says shots asserts print and realprint are **byte-identical**. That was superseded by
   the SC-202 r6c print-twin delta. `:138-141` says "no CI pixel gates", which is stale once this lands.
2. 40 frozen-class files (20 ids, listed in 2) are outside the freeze baseline, so they have no byte protection. Widen the baseline, or make it moot via (b).
3. Shots' degrade paths exit 0 (app.css offline fallback or skip, host-copy PARTIAL). Add a strict mode for CI.
4. `shoot.mjs:51` `file://` + `path.join` is not Windows-safe.
5. The skill's CURRENT block lacks the current host-leak, modal and capture-clip counts (165/990, 46/276 over 12 scenarios / 11 classes,
   152+42). The brief's 163/978 and 40/240 are stale.
6. The host-copy pin compares against the newest installed Obsidian, which differs per contributor. Consider pinning it to an
   exact version, as lifecycle's `DSE_LIFECYCLE_ASAR` does.
