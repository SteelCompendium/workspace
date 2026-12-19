# gh323 r2c — fix round: emoji in the hermetic shots fonts (pinned fetch), plus three small items

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger, and ALL of `gh323-r2b-shots-freeze-impl.md` (the round you continue: what
`visual-harness/fonts/`, the generated fontconfig, the start-up self-check, `npm run freeze`, `DSE_SHOTS_STRICT`
and the `shots-freeze` job are, and how r2b proved them). You are a fresh worker; r2b's author is not available.

You work in the effort worktree's plugin,
`/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, branch `gh323-ci-gates`, HEAD
`efade940` (8 commits on develop `230514d0`; not pushed). Commit after every coherent step (plain messages
citing `(#323)`, no attribution trailers). Another implementer (r3) works on lifecycle in its own clone; do not
touch `visual-harness/obsidian-lifecycle.mjs` and do not run lifecycle or e2e.

## Why

r2b made `npm run shots` byte-portable (runner run 50538586831: 656/656 identical to Scott's machine; all 280
existing freeze-baseline lines hold on both) by giving `shoot.mjs` its own fontconfig with 12 vendored font
files. But there is no emoji font in that set, so 10 non-frozen review shots
(`featureblock*--steel-dark.png` / `--steel-light.png`) now draw the ⭐ and ❇ icons as missing-glyph boxes on
every machine. r2b stopped there because vendoring `NotoColorEmoji.ttf` (11,085,148 bytes) would take the
vendored set past the ~6 MB limit in its brief.

**Owner ruling (ledger D6):** the review shots must keep drawing emoji — they are what the maintainer reviews
visual work from, and the real plugin draws these icons in Obsidian. Do NOT commit the 11 MB font. Fetch it,
pinned by sha256, into the gitignored `visual-harness/dist/` cache on first use — the same pattern the harness
already uses for Obsidian's app.css (`visual-harness/fetch-obsidian-app-css.mjs` + `obsidian-app-css.pin.mjs`:
pinned URL + sha256, cache, loud failure on a hash mismatch).

## Tasks

### T1. Pinned emoji font

1. A pin (URL of an immutable upstream release file of Noto Color Emoji — a tag or commit URL on
   `github.com/googlefonts/noto-emoji`, never a branch — plus its sha256, byte size and licence OFL 1.1) in a
   small pin module beside the other font metadata. Prefer the upstream release whose file is byte-identical to
   this machine's installed `NotoColorEmoji.ttf` (find it with `fc-list | grep -i emoji`, hash it, compare with
   upstream release files); if none is identical, take the newest tagged release and say so.
2. `shoot.mjs` (through a helper; keep `shoot.mjs` changes small) resolves the font before launching Chromium:
   verified cache hit → use it; absent → download, verify sha256, store atomically (temp file + rename), use it;
   download impossible or hash mismatch → the font is "unavailable". The generated fontconfig includes the
   cached font's directory ONLY when it is available, as the emoji fallback (do what the distro's
   `45-generic`/`60-generic` emoji aliases do: emoji code points resolve to it, text families are unaffected).
   Start line says which: e.g. `shots fonts: harness fontconfig (12 vendored + emoji pinned-cache, rgba none)`
   / `(… emoji UNAVAILABLE: emoji draw as boxes)`.
3. Unavailable is a warning with rc 0 in the default mode (an offline contributor can still shoot) and a
   FAILURE under `DSE_SHOTS_STRICT=1` (CI must never produce boxed shots). Extend the start-up self-check: when
   the font is available, an emoji code point (⭐ U+2B50) must resolve to it, else exit 1.
4. An npm script to fetch it explicitly (or extend `npm run host-css`'s script — your call; name it in the
   report) so a contributor can prime the cache while online.
5. Also accept `installed-pinned` (the hash-verified installed Obsidian 1.13.7 sheet) as a valid app.css source
   under strict: its content is hash-verified, so strict should only reject sources whose bytes are NOT the
   pinned ones (`installed-fallback`, `FETCH UNAVAILABLE`) and skipped sweeps. Adjust the test.

### T2. CI

In the `shots-freeze` job of `.github/workflows/plugin-ci.yml`: one `actions/cache` step for the pinned
downloads under `visual-harness/dist/` (the app.css `obsidian-1.13.7.asar.gz` and the emoji font — list the
exact files, not the whole `dist/`), keyed on `hashFiles` of the two pin modules. The job must still pass on a
cold cache. Nothing else in the workflow changes.

### T3. Stale docs in `visual-harness/README.md`

r1b/r2b flagged lines ~24–37: the claim that print and realprint must be byte-identical, and anything else the
fonts/freeze work made false. Correct them factually and add a short "Fonts" section: the vendored set, the
pinned emoji fetch, why (host fontconfig made bytes machine-dependent: subpixel `rgba` and font choice), that
bytes are portable on Linux only, and that `npm run freeze` is the byte check (`--allow-missing` for narrowed
runs). CONTRIBUTING.md and the workspace docs are a later round — do not edit them.

### T4. Prove

1. Local: full `DSE_SHOTS_STRICT=1 npm run shots` (about 700 s: start detached, unique log, rc written by the
   script, poll the rc file) → rc 0, 656 PNGs; `npm run freeze` → `freeze OK (320/320 …)`; compare all 656
   hashes with `gh323-r1b-shots-run1.sha256` (the pre-change local bytes) and with
   `gh323-r2b-shots-hermetic.sha256`: report identical/different counts and the names that differ from each. The
   frozen class must be 320/320 against both. For the 10 `featureblock*` dark/light PNGs: report whether they
   are now byte-identical to r1b's run 1, and give the absolute paths of ONE before (r2b, boxed — regenerate
   from r2b's artifacts if kept, else skip), and ONE after PNG (`featureblock--steel-dark.png`) copied into the
   ledger dir as `gh323-r2c-featureblock-steel-dark-after.png` so the owner can look at it.
2. Unavailable path: with the emoji cache moved aside and the URL made unreachable (find the least invasive
   switch; restore afterwards), a narrowed default run warns and exits 0; the same under strict exits non-zero
   with a message that names the fix command.
3. Runner: rebuild `gh323-probe` = your `gh323-ci-gates` HEAD + ONE probe-only commit adding `gh323-probe` to
   `on.push.branches` of `plugin-ci.yml` (in the scratch clone
   `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1c-probe/dse`; the probe-only commit never goes on
   `gh323-ci-gates`), and so that the hash list can be compared, make that probe-only commit ALSO add an
   `if: always()` step + artifact upload of `(cd visual-harness/shots && sha256sum *.png | sort -k2)` to the
   `shots-freeze` job. Force-push `gh323-probe` (authorized; nothing else is pushed, no PR). Two attempts (two
   VMs): DOWNLOAD each attempt's artifact BEFORE starting the next (`gh run rerun` discards access to the old
   attempt's artifact — r2b lost one that way). Report per attempt: conclusions of `shots-freeze` / `test` /
   `e2e`, `shots-freeze` wall-clock, the `freeze OK` and `shots strict` lines, cache hit or miss, and runner
   hashes vs your local list (required 656/656, frozen 320/320). If `e2e` is red, report the failing ids only
   (known ~14 % flake record, issue #325; out of scope).

## Gates before you report

`npm run tsc` clean · `npm run lint` 0 errors (1 warning) · `npm run lint:review` 0 errors, 42 warnings (new
ones only under `visual-harness/`; say how many) · `npx jest` — r2b measured 15609 passed / 1 skipped with the
shots cache present; yours = that plus/minus your test changes, 0 failed · shots strict rc 0 with button
host-leak 165 kinds / 990 comparisons, modal 46 / 276, capture clip 152 + 42 · `npm run freeze` 320/320 ·
`npm run parity` LAST: 0 GAPs, 0 undeclared WARNs, exit 0.

## Stop rules

Never edit a line of `visual-harness/freeze/baseline.sha256`. If any frozen-class file moves, stop and report
names. No tolerance, no retries. If no immutable upstream URL for the font exists, stop and report the options.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r2c-emoji-font.md` — executive
summary (≤10 lines): commits, the pinned URL + sha256 + whether it equals the installed file, local 656 / 320
numbers against both reference lists, the unavailable-path proof, runner numbers per attempt, gate numbers.
Local hash list beside it as `gh323-r2c-shots.sha256`, runner lists as `gh323-r2c-runner-<runid>-a<attempt>.sha256`.
Final text: raw facts + paths. `Drive-by fixes:` / `Follow-ups:` listed separately.
