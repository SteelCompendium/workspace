# gh323 r1c — GitHub-runner shots probe (report)

**Executive summary**
- Run 50524097825 (branch `gh323-probe` @ `d34414b29e082b13529bda76ffde2ca03bb0b33d`, ubuntu-24.04, image 20261129.29.1, 4 cores / 15.7 GB): job green, `npm run shots` rc 0 twice.
- Runner produced 656 PNGs in each run; run1 vs run2 sha256 lists are byte-identical (656/656, empty diff). The runner is deterministic with itself.
- Frozen class on the runner: 320 PNGs (160 print + 160 realprint). Against Scott's 280-line baseline: 134 identical, 146 different, 0 in baseline but not produced, 40 produced but not in baseline (20 fixtures added since the baseline was taken).
- Different: 131 of 140 baseline `--steel-print` names (only 9 match) and 15 of 140 `--steel-realprint` names (125 match; the 15 are all `montage*` and `negotiation*` plus `roll`). Same dimensions in all 3 sampled pairs; differences are anti-aliasing-level pixels (58 to 6139 differing pixels per image). Verdict: the frozen baseline is machine-dependent; a baseline from this machine cannot be enforced on GitHub's runner, and vice versa.
- shots wall-clock: run1 550 s, run2 554 s; job total 20 min 08 s (npm ci 47 s, playwright 34 s with cache hit, shots 2 x ~9m10s).
- In-run gates on the runner: 28 lines containing `OK`, 0 `FAIL`, 0 `DRIFT`, 0 `WARN`; one `PARTIAL` (host-copy pin: no installed Obsidian, expected in CI); no `capture-clip` problem (it printed OK). `shots` fetches the pinned Obsidian 1.13.7 app.css itself from the network (`pinned-fetch`, sha256 f612f1e8..., run 2 used `pinned-cache`); no committed baseline or step needed.
- r1b's `gh323-r1b-shots-run1.sha256` did NOT exist when I finished; the all-PNG four-way comparison was skipped.

## Runs

| run id | sha | result |
|---|---|---|
| 50524097825 | d34414b2 | success (only run; workflow worked first time) |

Branch `gh323-probe` is left on origin at `d34414b29e082b13529bda76ffde2ca03bb0b33d` (one commit on top of develop `230514d0`, adds only `.github/workflows/gh323-probe.yml`; no PR opened, nothing else pushed). Commit message has no attribution trailer.

Job step timings (from `gh run view`): job 18:32:17Z to 18:52:25Z = 20m08s; npm ci 47 s; Playwright install (cache hit) 34 s; env record 1 s; shots run 1 18:33:56 to 18:43:06 = 9m10s (script-measured 550 s); shots run 2 554 s. Whole job is dominated by the two shots runs.

## Runner vs itself

- PNGs: run1 656, run2 656. `run1.sha256` vs `run2.sha256`: identical; `run1-vs-run2.diff` empty.
- Logs: `shots-run1.log` vs `shots-run2.log` differ only in `Done in Nms` and the host-sheet source line (`pinned-fetch` run 1, `pinned-cache` run 2).

## Frozen class (`*--steel-print.png`, `*--steel-realprint.png`) vs Scott's baseline

Baseline: copy of `freeze-baseline.sha256` (280 lines: 140 print + 140 realprint). Runner: 320 (160 + 160).

| class | count |
|---|---|
| identical hash | 134 (9 print + 125 realprint) |
| different hash | 146 (131 print + 15 realprint) |
| in baseline, not produced | 0 |
| produced, not in baseline | 40 |

- Identical print names (9): ancestry, career, chrome-collapsed-rollout, chrome-collapsed-trio, chrome-placement-trio, class, horizontal-rule-edit-btn, horizontal-rule, perk-narrow.
- Different realprint names (15): montage, montage-done, montage-failed, montage-guide-open, montage-mid, montage-narrow, montage-old-shape, montage-strip-pinned, negotiation, negotiation-appeal, negotiation-checked, negotiation-ended, negotiation-narrow, negotiation-pr-checked, roll.
- Produced but not in baseline (40 = 20 fixtures x print+realprint): feature-ability-provenance, feature-trait-provenance, featureblock-narrow, initiative-not-set, initiative-not-set-live, initiative-refused-companion, initiative-refused-minion, initiative-rival-squad, prose, prose-chapter, prose-chapter-empty, prose-god, prose-monster, prose-movement, prose-negotiation, prose-project, prose-saint, prose-skill, prose-skill-group, statblock-narrow. The baseline (280) predates these fixtures at develop `230514d0`, so the existing local baseline is stale relative to develop even on Scott's machine; r1b should confirm.
- Full name lists: `produced-not-in-baseline.names`, `baseline-not-produced.names` (empty), `frozen-identical.names`, `differ.names` in the scratch folder below.

## Three differing pairs (local PNG verified equal to the baseline line before use)

Local PNGs read from `.../worktrees/gh323-ci-gates/draw-steel-elements/visual-harness/shots/` (r1b was still running `shoot.mjs` when I read them; each local sha256 equalled its baseline line). Pairs saved in `pairs/`.

| name | baseline/local sha (12) | runner sha (12) | dims local / runner | differing px (ImageMagick `compare -metric AE`) | bbox of difference | max channel delta |
|---|---|---|---|---|---|---|
| characteristics--steel-print | 1ead29cd440e | 71cecd0d38b5 | 1520x122 / 1520x122 | 6139 (3.3%) | 1329x79+107+21 | 0.91 |
| chrome-border-dying--steel-print | 91cde8632301 | b96188656ea7 | 1520x328 / 1520x328 | 2552 (0.51%) | 1149x85+96+90 | 0.41 |
| montage--steel-realprint | 38fb2cbdd633 | f13d04aea892 | 1520x2586 / 1520x2586 | 58 (0.0015%) | 19x19+431+2033 | 0.12 |

I looked at both characteristics images: same layout, same glyphs and wording, differing only in text anti-aliasing weight. The differences sit in text areas (bbox is the text band), not in layout. I did not investigate the cause beyond the environment table; do not read the following as established: the local machine is Ubuntu 22.04 with Arimo as `Arial` and 526 fonts, the runner is Ubuntu 24.04.5 with Liberation Sans as `Arial` and 90 fonts; both use Playwright 1.61.1 / chromium-1228. A font fallback difference for print (`--font-print` ends in `'Arial'`) is a candidate for the print class; the 15 realprint differences (58 px for `montage`) look like a different, smaller effect.

## Environment on the runner (`env.txt`, `fc-list.txt`)

- Ubuntu 24.04.5 LTS, ImageVersion 20261129.29.1, nproc 4, RAM 15701 MB, swap 3071 MB, LANG=C.UTF-8, TZ unset, `~/.config/obsidian` absent. Playwright 1.61.1 (chromium-1228, chromium_headless_shell-1228, ffmpeg-1011).
- 90 fonts: DejaVu (Sans/Serif/Sans Mono), Liberation (Sans/Serif/Mono), Lato, Noto Color Emoji, FreeSans/FreeSerif/FreeMono, WenQuanYi Zen Hei, IPAGothic/IPAPGothic, Unifont, Loma, Bitstream Charter, Courier 10 Pitch. No Arimo, Cantarell, Noto Sans Mono, Roboto, Inter, Consolas, Source Code Pro, Source Serif 4 (Source Serif 4 and the glyph font are embedded `@font-face` data URIs in `styles-source.css`, so they do not depend on the host).
- `fc-match` on the runner (local value in brackets where I measured it):

| family | runner | local (Scott machine, measured now) |
|---|---|---|
| serif | DejaVu Serif | DejaVu Serif |
| sans-serif | DejaVu Sans | DejaVu Sans |
| monospace | DejaVu Sans Mono | Noto Sans Mono |
| system-ui, ui-sans-serif | DejaVu Sans | DejaVu Sans (system-ui) |
| Arial | Liberation Sans | Arimo |
| Helvetica | Liberation Sans | Liberation Sans |
| Segoe UI / Segoe UI Variable / BlinkMacSystemFont | DejaVu Sans | Cantarell (Segoe UI) |
| Menlo / Monaco / ui-monospace / SFMono-Regular / Cascadia Mono / Roboto Mono | DejaVu Sans | DejaVu Sans (Menlo); Noto Sans Mono (Roboto Mono) |
| Apple Color Emoji / Segoe UI Emoji | Noto Color Emoji | not measured |
| Source Serif 4 / DSE DrawSteelGlyphs / Inter | DejaVu Sans (not installed; embedded face is used by the page) | DejaVu Serif (Source Serif 4) |
| Georgia / Times New Roman | DejaVu Serif / Liberation Serif | not measured |

  Families used: those in `styles-source.css` and `visual-harness/vars.css` (`--font-text`, `--font-monospace`, `--dse-font-*`: `-apple-system`, BlinkMacSystemFont, Segoe UI Variable, Segoe UI, Helvetica, Arial, Apple Color Emoji, Segoe UI Emoji, ui-monospace, SFMono-Regular, Cascadia Mono, Roboto Mono, Menlo, Monaco, Source Serif 4, DSE DrawSteelGlyphs) plus Inter, Georgia, Times New Roman. The fetched Obsidian app.css (pin 1.13.7) additionally names Roboto, Inter Variable, Google Sans Flex, Segoe UI Symbol, DejaVu Sans Mono, Liberation Mono, Consolas, Source Code Pro, Flow Circular and `--font-print: ... 'Arial'` (full list in `env.txt`, bottom). The probe did not `fc-match` that second list; `fc-list.txt` tells which are installed.
- Probe bug (cosmetic): `fc-match "-apple-system"` was parsed as an option and printed usage; no other effect. (A local fc-match for `-apple-system` was not taken either.)
- `visual-harness/dist/obsidian-app.css`: absent before run 1; present after (637,090 bytes, sha256 `f612f1e8f36486fa57f3b8bd45f0c848409d5b168002e757a13c6d286a7b4c41` = the pin's hash). So `npm run shots` fetches it itself (`host sheet: pinned-fetch, Obsidian 1.13.7`), needs outbound network on a cold checkout, and verifies the hash. A `dist/` cache is only an optimisation (run 2 printed `pinned-cache`).

## In-run gate lines (`shots-run1.log`; run 2 has identical counts)

Counts, run1 (run2 same): `OK` 28, `PARTIAL` 1, `FAIL` 0, `DRIFT` 0, `WARN` 0, `host-copy` 1, `host-leak` 10, `capture-clip` 0 literal (the gate prints `capture clip OK`, with a space). rc 0 both.

- chrome placement OK; turn mark parity OK; portrait mark parity OK; pressed toggle parity OK; pipette selected look OK; title line stable OK; montage track widths OK; montage quick-trio containment OK; montage board scroll OK
- chrome host-leak OK (18 combos); SC-127 light island OK (1096 tokens, 295 differ); button host-leak OK (990 comparisons); modal button host-leak OK (276); input host-leak OK (176); table host-leak OK (278); list host-leak OK (352); inline host-leak OK; link token-override probe OK (1099 samples); checkbox host-leak OK (116); prose host-leak OK
- modal text-scale anchoring OK; text scale OK (1626); text scale once OK (114672 comparisons, 54 s); print-twin delta self-test OK; print-twin paper-exemption self-test OK; print-twin delta OK (160 capture ids, max vertical drift 2.00px); nested corner-radius OK; capture clip OK (152 screen + 42 print captures grown)
- **PARTIAL:** `host-copy pin PARTIAL` — the `[SC205-HOST-RULES]` listing agrees with the model, but the model could not be compared against Obsidian itself: "no installed Obsidian found (looked for ~/.config/obsidian/obsidian-<version>.asar and /opt/Obsidian/resources/obsidian.asar). OBSIDIAN_HOST_BUTTON_CSS (extracted from Obsidian 1.15.0) is UNVERIFIED on this machine". It is exit-code neutral (rc 0); it would turn into a real comparison if CI installs an Obsidian asar (e.g. the lifecycle pin), which also means the job could then fail for a different reason.
- Last line: `all shots written to .../visual-harness/shots`.

## Skipped / not verified

- All-PNG (656) four-way comparison against r1b's local list: `gh323-r1b-shots-run1.sha256` did not exist when I checked; skipped per brief. The runner's list is at `gh323-r1c-runner-run1.sha256`, so that comparison is one `join` away.
- Only one CI run (two shots passes inside it). Run-to-run identity within a job is measured; identity across different runner VMs / image versions is not (a second job would be needed).
- Cause of the print-class divergence is not established.

## Drive-by fixes / Follow-ups

- Drive-by fixes: none.
- Follow-ups: (1) the freeze baseline in the workspace is 280 lines but develop at `230514d0` now produces 320 frozen PNGs (20 new fixtures, listed above) — the maintainer baseline is stale on the machine it came from. (2) A CI freeze gate needs a runner-generated baseline stored in the repo (or a same-job base-vs-head comparison), since the maintainer baseline cannot match GitHub's bytes; the runner is self-consistent so either works. (3) `host-copy pin PARTIAL` appears in CI by design today.

## Artifacts

- Scratch root: `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1c-probe/`
- Downloaded artifact (`gh323-probe-out`, run 50524097825): `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r1c-probe/artifact-50524097825/` (`env.txt`, `fc-list.txt`, `run1.sha256`, `run2.sha256`, `run1-vs-run2.diff`, `shots-run1.log`, `shots-run2.log`, `*.rc`, `timing.txt`, `frozen-run1/` 320 PNGs)
- Copy of the baseline used: `.../gh323-r1c-probe/baseline.sha256`; runner frozen list `.../frozen-runner.sha256`; name lists `.../differ.names`, `.../frozen-identical.names`, `.../produced-not-in-baseline.names`, `.../baseline-not-produced.names`
- Image pairs + diff images: `.../gh323-r1c-probe/pairs/` (`local-*`, `runner-*`, `diff-*`); metrics `.../gh323-r1c-probe/pixdiff.out`; local fc-match `.../local-fcmatch.txt`, `.../local-fc-list.txt`
- Probe workflow clone: `.../gh323-r1c-probe/dse/` (`.github/workflows/gh323-probe.yml`)
- Runner hash list next to this report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r1c-runner-run1.sha256`
