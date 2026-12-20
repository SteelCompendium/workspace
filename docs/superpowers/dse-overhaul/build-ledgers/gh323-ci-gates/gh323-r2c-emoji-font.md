# gh323 r2c — pinned emoji font for the hermetic shots, strict accepts installed-pinned, CI cache step, README (implementation report)

**Executive summary**
1. DONE. 3 commits on `gh323-ci-gates` (plugin worktree, NOT pushed), `efade940..1589482a`: `2f6ac54d` emoji fetch + strict + tests + fonts README, `70838031` CI cache step, `1589482a` visual-harness/README.md. 12 files, +432/-59. `baseline.sha256` untouched (sha256 `3046f707…` unchanged, 0 lines in the diff).
2. Pin: googlefonts/noto-emoji tag **v2.047**, `https://raw.githubusercontent.com/googlefonts/noto-emoji/v2.047/fonts/NotoColorEmoji.ttf`, sha256 `39ee3c587e10e89669b9ff32703261d10d5f9c4dd5ad147b6b5a1c5200591817`, 10,643,852 B, OFL 1.1. NOT byte-identical to the installed Ubuntu file (11,085,148 B, `0f03293e…`, package 2.047-0ubuntu0.22.04.1): no upstream tag v2.028..v2.051 equals it. v2.047 is the one that DRAWS the same pixels (v2.034..v2.042, v2.048, v2.051 do not): the 10 featureblock dark/light shots are byte-identical to r1b's.
3. LOCAL full `DSE_SHOTS_STRICT=1 npm run shots`: rc 0, 656 PNGs, ~689 s. vs `gh323-r1b-shots-run1.sha256` (pre-change local bytes): **656/656 identical, 0 differ** (the 10 featureblock emoji files are back to r1b bytes; frozen 320/320). vs `gh323-r2b-shots-hermetic.sha256`: 646 identical, 10 differ = exactly the 10 `featureblock*--steel-dark/light.png` (r2b's boxed ones), frozen 320/320 identical. `npm run freeze`: `freeze OK (320/320 …)`.
4. Unavailable path (cache moved aside + `DSE_EMOJI_FONT_URL_OVERRIDE=http://127.0.0.1:1/…`): default narrowed run warns + rc 0 (line says `emoji UNAVAILABLE: emoji draw as boxes`); strict rc 1 `shots strict: FAIL (the pinned emoji font is unavailable (…); … Fix: go online and run \`npm run emoji-font\`.)`; `npm run emoji-font` rc 1. Boxed output regenerated = r2b's bytes exactly.
5. RUNNER (throwaway `gh323-probe` @ `80c0948b` = `1589482a` + one probe-only commit; run 50546387531): attempt 1 (VM `GitHub Actions 1000008089`) and attempt 2 (VM `…092`) both all-green; runner hashes vs my local list: **656/656 identical, frozen 320/320, in both attempts**. Attempt 1 cold cache (miss → both files `pinned-fetch`, cache saved 18.65 MB), attempt 2 cache hit (`pinned-cache`). `shots-freeze` 9m55s / 11m30s.
6. Gates: tsc clean · lint 0 err / 1 warn · lint:review 0 err / 42 warn (0 new under visual-harness: the 2 files with warnings are pre-existing `entry.ts`, `shim/obsidian.ts`) · jest 15619 passed / 1 skipped / 0 failed (r2b 15609 + 10 new) · shots strict button host-leak 165/990, modal 46/276, clip 152+42 · freeze 320/320 · parity (last) 0 gaps, 0 undeclared, 24 declared, rc 0.
7. New npm script `npm run emoji-font` primes the cache. Strict now accepts `pinned-fetch | pinned-cache | installed-pinned` (exported `STRICT_ACCEPTED_SOURCES`, tested), rejects `installed-fallback` / none.
8. Evidence is next to this report (`gh323-r2c-*`).

---

## 1. T1 — what was built
Files (plugin worktree `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`):
- `visual-harness/emoji-font.pin.mjs` — `EMOJI_FONT_PIN` {family, file, release `v2.047`, source (tag raw URL), sha256, bytes, licence}; header explains why v2.047.
- `visual-harness/emoji-font.mjs` — `resolveEmojiFont({pin, fetchImpl, urlOverride, distDir, timeoutMs})` → `{available, source: pinned-cache|pinned-fetch, dir, file, sha256}` or `{available:false, reason}`. Verified cache hit → use; bad cached file → delete + one fetch; absent → fetch (120 s timeout), sha256 verify, store atomically (`<file>.<pid>.tmp` + rename) in `visual-harness/dist/emoji-font/NotoColorEmoji.ttf` (own directory, so the fontconfig `<dir>` loads that one file); HTTP error / network error / hash mismatch → unavailable with the reason (a mismatching download is never stored). CLI (`npm run emoji-font`) exits 1 when unavailable and names the fix. Honours `DSE_EMOJI_FONT_URL_OVERRIDE` (the least invasive way to force the failure; same idea as `SC202_HOST_CSS_URL_OVERRIDE`).
- `visual-harness/fonts/fonts.conf.in` — a marked block (`<!-- @EMOJI:BEGIN@ --> … <!-- @EMOJI:END@ -->`): second `<dir>@EMOJI_DIR@</dir>`, `emoji` family alias, and `<accept>Noto Color Emoji</accept>` on sans-serif / serif / monospace (the distro's emoji aliases). `renderFontsConf(template, fontDir, cacheDir, emojiDir?)` keeps the block only when `emojiDir` is given. Template stays free of `--` in comments (r2b's trap); a jest test parses both renderings with a real XML parser.
- `visual-harness/hermetic-fonts.mjs` — `prepareHermeticFonts({emoji})`, start line `shots fonts: harness fontconfig (12 vendored files sha256-verified + emoji pinned-cache, rgba none) — …` / `(… + emoji UNAVAILABLE: emoji draw as boxes, rgba none)`. Self-check extended: when the emoji font is configured, U+2B50 and U+2747 U+FE0F (the latter is also a text glyph in DejaVu, so it proves the emoji route) must resolve, via CDP `CSS.getPlatformFontsForNode`, to `Noto Color Emoji`, else exit 1. The emoji probe runs AFTER the coloured-pixel screenshot (colour emoji would count as subpixel text). Start-up line now ends `…; emoji -> Noto Color Emoji, Noto Color Emoji)`.
- `visual-harness/shoot.mjs` (small): resolves the font before launching (Linux only); unavailable = `shots fonts: WARNING — …` rc 0, or under `DSE_SHOTS_STRICT=1` `shots strict: FAIL (…)` exit 1 before any capture; the end line is `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin checked)`.
- T1.5: `fetch-obsidian-app-css.mjs` exports `STRICT_ACCEPTED_SOURCES = ['pinned-fetch','pinned-cache','installed-pinned']`; `shoot.mjs` uses it (strict rejects only bytes that are NOT the pinned ones: `installed-fallback`, none resolved; skipped sweeps still fail at the end). The brief said "adjust the test": there was no existing strict test (r2b proved strict by hand), so one test is new.
- Docs inside the code dir: `fonts/README.md` rewritten the "Noto Color Emoji is not vendored … open decision" paragraph into an "Emoji: fetched, pinned, not vendored" section.

**Pin choice (T1.1).** `fc-list | grep -i emoji` → `/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf`, 11,085,148 B, sha256 `0f03293ecdd10b8956fecc084f96aff7adbe8692b93e89629a60a7dea7e34e60`, dpkg `fonts-noto-color-emoji 2.047-0ubuntu0.22.04.1`. Downloaded upstream `fonts/NotoColorEmoji.ttf` at v2.028, 2.034, 2.038, 2.040, 2.041, 2.042, 2.047, 2.048, 2.051 (sizes 9.66–10.67 MB; list in scratch `dl/`): none identical (the Ubuntu file is a distro rebuild). GitHub's release objects carry no font asset (only unicode18 3D zip), so the immutable URL is the tag's raw file. Pixel test: `--element=featureblock` with each candidate swapped into the cache, compared with r1b run 1: v2.047 → all 5 dark files identical; v2.048, v2.051, v2.034–v2.042 → 5/5 different. Then a clean fetch of v2.047 through the real code path and the full 24 `featureblock*` files: 24/24 identical to r1b.

## 2. T2 — CI
`.github/workflows/plugin-ci.yml`, `shots-freeze` job only: the existing app.css cache step was replaced by ONE `actions/cache@v4` step ("Cache the pinned downloads (Obsidian app.css, emoji font)"): paths `visual-harness/dist/obsidian-1.13.7.asar.gz` and `visual-harness/dist/emoji-font/NotoColorEmoji.ttf`; key `shots-pinned-downloads-${{ hashFiles('visual-harness/obsidian-app-css.pin.mjs', 'visual-harness/emoji-font.pin.mjs') }}`. Nothing else changed. Cold cache proven (attempt 1: `Cache not found for input keys: shots-pinned-downloads-6c6da420…`, job green); warm proven (attempt 2). The step name changed, so a required-checks list is unaffected (job names are what count).

## 3. T3 — `visual-harness/README.md`
- "SC-170 — the TWO print classes": removed the false "asserts byte-identical per capture id" (replaced in SC-202 r6c by the print-twin delta, `assertPrintTwinDelta`); both classes are named frozen class; "byte parity catches…" → "the delta catches…".
- "CI won't catch a shim regression" → `shots-freeze` would, after a push.
- New `## Fonts (#323)` section: the vendored set (12 files, 5.5 MB), the pinned emoji fetch (`npm run emoji-font`, warn vs strict), why (host fontconfig made bytes machine-dependent: subpixel rgba + font choice; 134/280 matched on the runner), the start-up self-check, Linux-only portability (macOS/Windows `NOT PORTABLE`; parity/docs-shots/shot-url/obsidian camera still read host fonts), `npm run freeze` is the byte check (`--allow-missing` for narrowed runs).
- Former "Portable PNG bytes…" heading is now `## npm run freeze and strict mode (#323)`; strict paragraph lists the accepted sources and the emoji font; the pin-bump step now says a rebaseline is a maintainer-approved commit to `freeze/baseline.sha256`.
- CONTRIBUTING.md and workspace docs untouched (later round).

## 4. T4 — proofs
### 4.1 Local full run (`DSE_SHOTS_STRICT=1 npm run shots`, detached, load ~0.4)
rc 0, 656 `ok` lines, started 16:58:14, rc written 17:09:43 (≈ 689 s). Start lines: `shots fonts: harness fontconfig (12 vendored files sha256-verified + emoji pinned-cache, rgba none)`, self-check OK incl. `emoji -> Noto Color Emoji, Noto Color Emoji`. In-run: button host-leak 165 kinds / 990 comparisons, modal 12 scenarios / 11 classes / 46 kinds / 276, capture clip 152 screen + 42 print, print-twin delta 160 ids, `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin checked)`. `npm run freeze`: `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`.

| list | identical | different |
|---|---|---|
| `gh323-r1b-shots-run1.sha256` (pre-change local) | **656** | **0** |
| `gh323-r2b-shots-hermetic.sha256` (r2b, boxed emoji) | 646 | 10: `featureblock{,-featstyle-flat,-narrow,-stats,-stats-ledger}--steel-{dark,light}.png` |
Frozen class (320 print + realprint): 320/320 identical against BOTH lists. The 10 featureblock dark/light PNGs are byte-identical to r1b run 1 (that is why 656/656). Local list: `gh323-r2c-shots.sha256` (656 lines, `sha256sum *.png | sort -k2`).
Look at it: BEFORE (boxed, regenerated through the unavailable path; bytes == r2b's `featureblock--steel-dark.png`, sha `03569ca6…`) `gh323-r2c-featureblock-steel-dark-before-boxed.png`; AFTER `gh323-r2c-featureblock-steel-dark-after.png` (⭐ yellow star on LEAPFROG, ❇ green sparkle on RESONATING CROAK, 🌀 on RAINFALL are drawn; viewed).

### 4.2 Unavailable path (`gh323-r2c-unavailable-proof.log`)
Switch: `mv dist/emoji-font` aside + `DSE_EMOJI_FONT_URL_OVERRIDE=http://127.0.0.1:1/NotoColorEmoji.ttf`; `--element=featureblock`. Default: rc 0, `shots fonts: WARNING — the pinned emoji font is unavailable (download failed (TypeError: fetch failed) from http://127.0.0.1:1/…); the ⭐ / ❇ icons in the featureblock review shots draw as boxes. Fix: go online and run \`npm run emoji-font\`.` then `… + emoji UNAVAILABLE: emoji draw as boxes, rgba none`, self-check OK (text families unaffected). Strict: rc 1, `shots strict: FAIL (…same message…)` before any capture. `npm run emoji-font`: rc 1 `emoji font UNAVAILABLE: … Go online and re-run \`npm run emoji-font\``. Cache restored afterwards (sha `39ee3c58…`, same as before); `shots/` regenerated (24/24 featureblock identical to the full-run list again; whole dir == `gh323-r2c-shots.sha256`).

### 4.3 Runner — run 50546387531 on `gh323-probe` @ `80c0948b` (= `1589482a` + probe-only commit `80c0948b`: `gh323-probe` in `on.push.branches` + `if: always()` hash step + `probe-hashes-<attempt>` artifact; never on `gh323-ci-gates`). Force-pushed `gh323-probe` only (was `18c0806c`); no PR, no comment. Each artifact downloaded before the next attempt.

| | attempt 1 | attempt 2 (rerun) |
|---|---|---|
| runner VM (`runner_name`) | GitHub Actions 1000008087/8/9 | GitHub Actions 1000008090/1/2 (different VMs) |
| `shots-freeze` | success **9m55s** (22:13:02–22:22:57; sweep step 8m49s) | success **11m30s** (22:24:52–22:36:22; sweep step 9m57s) |
| `test` | success 5m21s, 15616 passed / 4 skipped | success 5m31s, 15616 passed / 4 skipped |
| `e2e` | success 11m20s, 1017/1030 ok, 0 failed, 13 known-bug, 564/564 pairs | success 8m33s, 1017/1030 ok, 0 failed, 13 known-bug, 564/564 pairs |
| pinned-downloads cache | **miss** (`Cache not found for input keys: shots-pinned-downloads-6c6da420…`), saved 18,650,757 B | **hit** (`Cache restored from key: shots-pinned-downloads-6c6da420…`) |
| start line | `… + emoji pinned-fetch, rgba none`; `host sheet: pinned-fetch` | `… + emoji pinned-cache, rgba none`; `host sheet: pinned-cache` |
| `freeze` line | `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)` | same |
| `shots strict` line | `shots strict: OK (0 skipped gates; app.css pinned-fetch; emoji font pinned-fetch; host-copy pin PARTIAL (no pinned Obsidian asar here))` | `… app.css pinned-cache; emoji font pinned-cache; …` |
| self-check | OK incl. `emoji -> Noto Color Emoji, Noto Color Emoji` | same |
| runner hashes vs local list | **656/656 identical, 0 different, frozen 320/320** | **656/656 identical, 0 different, frozen 320/320** |
e2e had no red in either attempt. (Note on comparing hash lists: sort them with `LC_ALL=C`; plain `sort -k2` orders `-` vs `.` differently on the runner and locally, which made `cmp` of the raw files differ at line 69 though the content is identical. My compare script is `join` on the name.)

## 5. Gates (fresh, in the worktree, through script files)
- `npm run tsc` rc 0, clean.
- `npm run lint` rc 0: 0 errors, 1 warning (`CompendiumDestination.ts`, known).
- `npm run lint:review` rc 0: 0 errors, 42 warnings; the only visual-harness files with warnings are pre-existing `entry.ts` (2) and `shim/obsidian.ts`; 0 in `emoji-font*.mjs`, `hermetic-fonts.mjs`, `shoot.mjs`.
- `npx jest`: Test Suites 340 passed + 1 skipped; Tests **15619 passed, 1 skipped**, 0 failed (r2b 15609 + 10: `emojiFont.test.ts` 7, `hermeticFonts.test.ts` +3; two hermeticFonts assertions adjusted for the emoji block/start line).
- `DSE_SHOTS_STRICT=1 npm run shots` rc 0 (numbers in 4.1). `npm run freeze` 320/320. `npm run parity` (last): rc 0, `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)`. `git status` clean afterwards.

## Tests added (one per behaviour)
`test/unit/build/emojiFont.test.ts` (new, 7): pin shape (tag URL, sha, OFL) · absent → fetch+verify+atomic store (no temp left) · verified cache hit → zero network calls · bad cached file → deleted and re-fetched · hash-mismatch download → unavailable, named, never stored · network error / HTTP 404 → unavailable with the reason · strict accepts `pinned-fetch/pinned-cache/installed-pinned`, not `installed-fallback`. `test/unit/build/hermeticFonts.test.ts` (+3, 2 adjusted): emoji block kept only with an emoji dir · prepare with/without emoji (conf contents, start line, `emoji` flag) · self-check problems with emoji · template now 2 `<dir>` with exactly one after rendering without emoji, both renderings well-formed XML.

Drive-by fixes: none.

Follow-ups (left alone):
1. The pin is a tag URL on raw.githubusercontent.com; a tag can in principle be moved, but the sha256 is the guard (a moved tag = loud "unavailable", strict red). If upstream ever deletes the tag, the fix is a new pin + a look at the 10 featureblock shots.
2. `fonts/README.md` / README say featureblock shots equal the old bytes; a future font bump (v2.048+) changes emoji artwork (non-frozen), so those 10 shots would move and need a human look.
3. The first `shots-freeze` run on a cold cache downloads 19 MB from github.com (two files); there is no mirror, and an outage of raw.githubusercontent.com makes strict CI red (by design). 
4. Still open from r2b: `installed-pinned` with host-copy `PARTIAL`; `parity`/`docs-shots`/`shot-url` read host fonts; `shoot.mjs` `file://` + `path.join` not Windows-safe.
5. `gh run view --log` / job logs are unavailable until the whole run completes (relevant to anyone polling the `shots-freeze` job while `e2e` is still running); artifacts are available as soon as uploaded.

## Artifacts
- Plugin worktree / branch (unpushed): `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, `gh323-ci-gates` @ `1589482a`.
- Probe: branch `gh323-probe` on origin @ `80c0948b` (left in place; clone `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1c-probe/dse`); run https://github.com/SteelCompendium/draw-steel-elements/actions/runs/50546387531 (attempts 1+2).
- In `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/`: `gh323-r2c-shots.sha256` (local, 656), `gh323-r2c-runner-50546387531-a1.sha256`, `gh323-r2c-runner-50546387531-a2.sha256`, `gh323-r2c-runner-50546387531-a1-shots-freeze.log`, `…-a2-shots-freeze.log`, `gh323-r2c-local-proof.log`, `gh323-r2c-unavailable-proof.log`, `gh323-r2c-featureblock-steel-dark-after.png`, `gh323-r2c-featureblock-steel-dark-before-boxed.png`.
- Scratch `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r2c-impl/`: `full1.log` (full strict run), `freeze1.log`, `jestfull.log`, `parity.log`, `tsc.log`, `lint.log`, `lintreview.log`, `unavail-*.log`, `dl/` (upstream font candidates), `cand-*.log`, `art-a1/`, `art-a2/`, `log-a{1,2}-all.txt`, scripts `run.sh cmp.sh cmprunner.sh cand.sh unavail.sh ghwait.sh`.
