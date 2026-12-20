# gh323 r7: fix round for the r5a / r5b findings, full battery, pushed

**Executive summary**
1. DONE. Plugin `gh323-ci-gates` pushed (plain fast-forward `b2905b84..90442d73`, 12 commits on top of `68ec9824`; 33 on develop `230514d0`; `origin/develop` still `230514d0`, no rebase). PR #326 run started: **50561713181** (queued at push; not waited for). Superproject (worktree, NOT pushed): `4b29d0c7` docs, `259078ba` ledger copy (the last commit; its copy of this report predates this one sentence).
2. M1 `f69beb3f` (fixed locale; narrowed 4-element run under `tr_TR` 64/64 identical to default and to r4, pre-fix 0/64) · M2 `5511c112` (sentinel; the reviewer's bypass now exits 1) · L1 `e02124a5` (unlisted file = start-up failure, both probes rc 1) · L2 `96542c4c` (exit 2) · L6 `745245d5` · LOW 1 `d521a201` · LOW 3 `7a074ea1` · L4 `9aaaf5fe` · L5 `37646a9e` · LOW 2 `c15556b9`. Docs: `ee738794` (README for M1/M2/L2/L6), `90442d73` (red-cell / drift-guard wording in `.repo-docs` + README).
3. Full battery at `90442d73`, all green: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings (0 new, 0 under `visual-harness/`); jest 15636 passed / 1 skipped (r4 15630 + 6 new); `--check-parts` ok (7 parts, 64 scenarios); lifecycle part 1 21/21 (178 s), part 7 3/3 (201 s); flag matrix: every case's exit code equals r5b's `flags.log`, the repeated `--part=` / `--only=` cases now exit 2 for the right reason.
4. `DSE_SHOTS_STRICT=1 npm run shots` FULL, private HOME with the 1.15.1 asar: rc 0, 707 s, 656 PNGs, button 165 kinds / 990, modal 46 / 276, capture clip 152 + 42, `host-copy pin OK`, `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)`; `npm run freeze` `freeze OK (320/320 ...)`; **656/656 hashes byte-identical to `gh323-r4-shots.sha256`** (`LC_ALL=C sort`; list `gh323-r7-shots.sha256`); baseline: 0 removed lines vs develop, never edited.
5. `build-no-check`: `main.js` `a1ded33f...b3af` and `styles.css` `0e8d6e3c...d536` unchanged. `npm run parity` (last): 0 gaps, 0 undeclared, 24 declared.
6. Nothing moved a shot byte under the default locale, so no stop. Not proven by jest (commands instead): L6 (shoot.mjs runs at import), LOW 3, LOW 2 (YAML).

Drive-by fixes and follow-ups are listed at the end.

---

## Evidence per finding

All scratch under `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r7-fix/` (`D` below). Commands run through `devbox run -c <plugin> -- bash <script>`; each script writes its own `.log` and `.rc`.

### M1 (`f69beb3f`): browser locale
Change: `hermetic-fonts.mjs` exports `HERMETIC_LOCALE_ENV = { LANG: 'C.UTF-8', LC_ALL: 'C.UTF-8', LANGUAGE: '' }` (merged into the browser env after the caller's variables) and `HERMETIC_BROWSER_ARGS = ['--lang=en-US']`; `shoot.mjs` launches with `{ env, args }`. `lang` on `index.html` not touched. Jest: browser env carries those values although the caller exports `tr_TR` (`hermeticFonts.test.ts`).
Proof (`D/narrow.sh`: `--element=negotiation`, `title`, `roll`, `featureblock`, 64 PNGs, 33 s; each compared to `gh323-r4-shots.sha256` by `D/cmpref.sh`):
- fixed code, default locale: `n=64 identical=64 differ=0` (`D/n-m1def.sha256`)
- fixed code, `LANG=tr_TR.UTF-8 LC_ALL=tr_TR.UTF-8 LANGUAGE=tr`: `n=64 identical=64 differ=0`; `cmp D/n-m1tr.sha256 D/n-m1def.sha256` equal (`D/n-m1tr.sha256`)
- pre-fix code (`git stash`), same tr_TR env: `n=64 identical=0 differ=64` (`D/n-m1trpre.sha256`) — the check can fail.
The tr_TR locale is not generated on this host (`locale -a` has none); Blink reads the variable regardless, as in r5a. FULL sweep under the default locale: 656/656 identical (see Gates).

### M2 (`5511c112`): sentinel family
Change: `fonts/fonts.conf.in` gets a `<match target="pattern">` that assigns `DejaVu Serif` strongly to the family `dse-hermetic-sentinel`; `EXPECTED_PLATFORM_FONTS` gets `'dse-hermetic-sentinel': 'DejaVu Serif'`, so `fontSelfCheckProblems` and the start-up self-check require it. Jest: template contains the match, the expected map has the entry, the runner-like case (six real families right, sentinel `Liberation Serif`) yields exactly one problem, empty report yields 7.
Reproduction of the reviewer's bypass (`D/bypass.sh`, `D/homeRunnerlike/.config/fontconfig/fonts.conf` = the reviewer's runner-like user config, copied; template made malformed with `--` in a comment; `--element=title`):
- BEFORE (code at `f69beb3f`): `badtpl-runnerlike` -> rc 0, `shots fonts: self-check OK (...)` (`D/bp-before-brl.log`). `badtpl` alone -> rc 1 (host config differs).
- AFTER: `badtpl-runnerlike` -> **rc 1**: `shots fonts: the harness fontconfig is NOT in force ...  font-family dse-hermetic-sentinel drew with "Liberation Serif", expected "DejaVu Serif"` (`D/bp-after-badtpl-runnerlike.log`); `badtpl` -> rc 1 with the 4 old lines + the sentinel (`D/bp-after-badtpl.log`); NORMAL config under the same runner-like HOME (`good-runnerlike`) -> rc 0, `self-check OK (... dse-hermetic-sentinel -> DejaVu Serif ...)`. Normal run unchanged: full sweep below prints `self-check OK` with the sentinel.
Drive-by in the same commit: the self-check page wrote `font-family:"Times New Roman"` (JSON quotes) inside a double-quoted `style="..."`, which truncated the attribute, so that row was answered by the page's default font (Times New Roman -> Liberation Serif) and passed by accident. Now single-quoted; the row still reads `Times New Roman -> Liberation Serif`.

### L1 (`e02124a5`): unlisted files fail the start-up
Decision: an unlisted file is a START-UP FAILURE (not ignored), because fontconfig scans `fonts/` and `dist/emoji-font/` by content and recursively. `prepareHermeticFonts` hashes every entry of `fonts/` except `README.md`, `SHA256SUMS`, `fonts.conf.in`, `LICENSE-*.txt` (any extension; the `FONT_EXT` filter is gone) and reports a subdirectory as a problem; with the emoji font on, `dist/emoji-font/` must hold exactly the one pinned file (a stray file or a missing file is a problem). `emoji-font.mjs` now writes its temp file next to the directory (`dist/emoji-font.<file>.<pid>.tmp`), so a crash cannot leave a stray file inside it. Header message reworded (it said "vendored font set" for an emoji problem). READMEs say what counts. Jest: stray `zz-extra.bin`, a subdirectory, the non-font names, a stray `.tmp` and a missing file in the emoji dir (3 new cases + 2 adjusted).
Probes (`D/extra.sh`, `shoot.mjs --element=title`): `fonts/zz-extra.bin` -> rc 1, `not in SHA256SUMS: zz-extra.bin`, no PNG; `dist/emoji-font/zz-extra.bin` -> rc 1, `unlisted file in the emoji directory ...: zz-extra.bin (delete it, or delete the directory and re-run npm run emoji-font)` (`D/l1-fonts.log`, `D/l1-emoji.log`). Both files removed afterwards.

### L2 (`96542c4c`)
`check.mjs`: `nothingChecked(r)` = not violated and `ok === 0`; main prints `freeze: nothing was checked: none of the 320 baseline files is in <dir> (0 frozen-class PNGs found there) ...` and returns 2. Without `--allow-missing` the same state stays the ordinary exit 1. Jest (CLI): all baseline files removed + an unbaselined frozen-class file -> exit 2, stdout has no `freeze OK`, stderr `nothing was checked: none of the 2 baseline files is in`; without the flag exit 1; one file back -> `--allow-missing` exit 0. Real baseline on an empty dir: `D/l2.rc` = `rc=2`, `D/l2.log`.

### L4 (`9aaaf5fe`) and L5 (`37646a9e`): comments and docs
`obsidian-lifecycle.pin.mjs` "ON A BUMP": the `shots-freeze` job's "Fetch the pinned Obsidian app asar" step reads this pin (run a full strict shots with that asar in `~/.config/obsidian/`, expect `host-copy pin OK`), and app == installer must stay equal (a truncated cached app asar is not detected; the fallback to the installer's bundled app is harmless only while the versions are equal). L5: `visual-harness/README.md` Freeze section and the `freeze/check.mjs` header say a Playwright / Chromium bump is a rebaseline event needing the maintainer's approval and that `npm ci` (lockfile, 1.61.1 / chromium-1228), not the `^1.61.1` range, decides the browser. `package.json` untouched.

### L6 (`745245d5`)
Under `DSE_SHOTS_STRICT=1`, `!hermeticFonts.portable` -> `shots strict: FAIL (the PNG bytes are not portable on <platform> ...)`, exit 1, before the browser launches. The summary's pin field: `host-copy pin OK` / `host-copy pin not run (narrowed run: --element=<id>)` / `host-copy pin not run (no OK line was printed by an unnarrowed run)` (the pin sits under `if (!args.element)`; `--bg` alone does not skip it). No jest (shoot.mjs runs at import); commands (`D/l6.sh`, node preload `D/fakeplat.mjs` sets `process.platform = 'darwin'`): strict -> rc 1, line 7 `shots strict: FAIL (the PNG bytes are not portable on darwin ...)` (`D/l6-darwin.log`); the same without strict carries on (`NOT PORTABLE ... Carrying on.`, then fails only because the mac browser binary does not exist here); real strict `--element=title` -> rc 0 `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin not run (narrowed run: --element=title))` (`D/l6-narrow.log`). The full run's line says `host-copy pin OK`.

### LOW 1 (`d521a201`)
`parseLifecycleArgs` remembers which value flags were seen; a repeat is `--part is given twice (--part=4/7); give it once, the last one would otherwise win without a word` (usage error, exit 2). Jest: `--part` x2, `--only` x2, `--obsidian` x2, an identical repeat -> exactly one error each; two different flags once each stay fine. Flag matrix (`D/flags.sh`, r5b's script re-pointed at the worktree; `D/flags.log`): every rc equal to r5b's `flags.log` (21 cases incl. `--check-parts` rc 0); `--part=3/7 --part=4/7` rc 2 `usage: --part is given twice` (r5b: rc 2 only because main.js was missing); `--only=G-S1 --only=G-S2 --check-parts` rc 2 with both messages.

### LOW 2 (`c15556b9`): YAML only
`lifecycle-part`'s "Check the Obsidian download is complete": `if [ ! -d "$c" ]` -> `echo "nothing was downloaded; not saving the cache"`, `elif` the old complete test, `else` the old warning. The `e2e` job's identical step is untouched (`git diff 230514d0 HEAD -- plugin-ci.yml`: 0 removed lines). The `run:` block extracted and executed with a scratch `OBSIDIAN_CACHE` (`D/low2-step.sh`): no dir -> rc 0, plain message, no `complete=true`, no `::warning`; only the asar -> `::warning::Obsidian download cache is incomplete; not saving it`; complete -> `complete=true`.

### LOW 3 (`7a074ea1`)
`resolveObsidian` returns `startHint`; both "exited during start-up" paths (the `CdpOwnershipError` with reason `exited`, and the CDP-target loop) append it. Pinned: `(the binary was <bin>; if that cached download is damaged, delete <Obsidian-1.15.1 dir> and <asar> (the cache directory is <cache>) and re-run: the pinned Obsidian is then downloaded again)`; installed: `(the binary was <BIN>)`. Proof (`D/low3.sh`): `OBSIDIAN_CACHE=D/fakecache` holding a fake `obsidian` (`exit 1`) and an empty asar, `--only=G-S7a` -> rc 2, `OBSIDIAN-LIFECYCLE environment: Obsidian exited during start-up (the binary was .../fakecache/obsidian-installer/linux-x64/Obsidian-1.15.1/obsidian; if that cached download is damaged, delete ... and .../obsidian-app/obsidian-1.15.1.asar (the cache directory is ...) and re-run ...)` (`D/low3.log`).

### Docs touch-ups
- The plugin docs (`e2e/README.md`, `.repo-docs/ci-cd.md`, `visual-harness/README.md`, `.repo-docs/*`) contained NO "never run on GitHub" sentences (r6 put them only in the dse-verify CI bullet and the HANDOFF entry); both are rewritten with the facts and run ids (50555779604, 50555484638, 50555807434). The plugin docs gained the measured facts (`ci-cd.md`) and the drift-guard wording: a scenario in no part turns `test` red at the JEST step (`lifecycleParts.test.ts`), which skips the later `--check-parts` step (`ci-cd.md`, `visual-harness/README.md`, `troubleshooting.md`).
- dse-verify: "Freeze semantics" paragraph (M1, M2, L5), "In-run gates" bullet (self-check, sentinel, locale, L1), row 5 (strict fails off Linux; sha), CI bullet (the four behaviours proven), CURRENT block (head `90442d73`, 33 commits, jest 15636 / 1, shots 707 s, the stability table of PR run 50555484638 attempts 1-3). HANDOFF #323 entry: same sha, counts and stability table; probe-branch list extended with the four review probes (`gh323-probe-red-a-2`, `-a-4`, `-b-1`, `-b-3`).
- The ledger copy under `docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/` is refreshed as the last superproject commit (text + the two existing PNGs, nothing over 1 MB; see commit list).

## Gates (on `90442d73`, worktree clean)

| gate | result |
|---|---|
| `npm run tsc` | rc 0 clean (`D/g-tsc.log`) |
| `npm run lint` | rc 0: 0 errors, 1 warning (`CompendiumDestination.ts` hardcoded-config-path, existing) |
| `npm run lint:review` | rc 0: 0 errors, 42 warnings = baseline (0 new; 0 under `visual-harness/`) |
| `npx jest` | rc 0: Test Suites 341 passed + 1 skipped (342); Tests **15636 passed, 1 skipped** (15637) = r4 15630 + 6 new (locale, sentinel template, unlisted fonts, emoji dir, allow-missing, repeated flag; the self-check / emoji tests were extended in place) (`D/g-jest.log`) |
| `npm run obsidian-lifecycle -- --check-parts` | rc 0: `parts ok: 7 parts, 64 scenarios, each in exactly one part` |
| lifecycle part 1 | rc 0, `done: 21/21 ok, 0 failed`, 19:36:43 -> 19:39:41 = 178 s, load 0.2 -> 0.7 (`D/life1.log`) |
| lifecycle part 7 | rc 0, `done: 3/3 ok, 0 failed`, 200 s (`time` 3m20.7s), load 4.7 at start (jest just ended) -> 0.2 (`D/life7.log`); both on `pinned app 1.15.1 + installer 1.15.1, cache hit` |
| flag matrix | see LOW 1 (`D/flags.log`) |
| `DSE_SHOTS_STRICT=1 npm run shots` FULL, `HOME=D/home-strict` holding `obsidian-1.15.1.asar` (sha256 `42bf7f34...`) | rc 0, **707 s** (19:39:56 -> 19:51:20, load 0.7 -> 1.5), 656 PNGs; `self-check OK (... dse-hermetic-sentinel -> DejaVu Serif; text grayscale-antialiased; emoji -> Noto Color Emoji, Noto Color Emoji)`; `host-copy pin OK (6 button-reaching rules + 14 tokens x dark/light ... verbatim Obsidian 1.15.1 ...)`; button host-leak OK 165 kinds x 3 x dark/light = **990**; modal 12 scenarios / 11 classes, **46 kinds / 276**; capture clip **152 screen + 42 print**; `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)` (`D/full-shots.log`, `.rc`) |
| `npm run freeze` | rc 0 `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`; `git diff 230514d0 HEAD -- freeze/baseline.sha256` removed lines: 0 |
| 656 hashes vs `gh323-r4-shots.sha256` | `cmp` of the two `LC_ALL=C sort -k2` lists: IDENTICAL (file sha256 `81ef54e4...ce7f` both); list `gh323-r7-shots.sha256` |
| `npm run build-no-check` | `main.js` `a1ded33f20fc27fe4d3b61e34d447e108b8104452309ecef47892642c3a5b3af`, `styles.css` `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536`: unchanged |
| `npm run parity` (last) | rc 0: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` |

## Push
`git -C .../draw-steel-elements push origin gh323-ci-gates`: `b2905b84..90442d73  gh323-ci-gates -> gh323-ci-gates` (fast-forward; `git merge-base --is-ancestor origin/gh323-ci-gates HEAD` true first). `git ls-remote --heads origin gh323-ci-gates` = `90442d73245b7d9f850d794207e15fe429569fc2`. `gh run list --branch gh323-ci-gates --limit 3`: `queued ... Plugin CI gh323-ci-gates pull_request 50561713181 2026-12-20T00:52:13Z` (the previous one is 50555484638, success). Nothing commented, edited, rerun or deleted on GitHub; the superproject is not pushed.

## Commit list (plugin, `68ec9824..90442d73`, oldest first)
`f69beb3f` M1 · `5511c112` M2 · `e02124a5` L1 · `96542c4c` L2 · `745245d5` L6 · `d521a201` LOW 1 · `7a074ea1` LOW 3 · `9aaaf5fe` L4 · `37646a9e` L5 · `ee738794` README for M1/M2/L2/L6 · `c15556b9` LOW 2 · `90442d73` docs (drift guard, measured behaviours). Superproject worktree: `4b29d0c7` (dse-verify + HANDOFF), then the ledger copy. No attribution trailers (the brief and the global rule: none).

## Drive-by fixes
- `hermetic-fonts.mjs` self-check page: `font-family` for names with a space was JSON double-quoted inside a double-quoted `style` attribute, so the `Times New Roman` row was answered by the default font; now single-quoted (in the M2 commit; the row's expected answer is unchanged). Local to the file M2 edits, cannot move a byte.
- The emoji download's temp file moved out of `dist/emoji-font/` (part of L1's design, not a separate fix).

## Follow-ups
1. L6's strict non-Linux failure and the pin-field wording, LOW 2 (YAML) and LOW 3 have no jest case (`shoot.mjs` and the harness run at import; the workflow is YAML): each is proven by the commands above. If a jest guard is wanted, the pure pieces would have to be extracted into a module first.
2. The plugin docs had no "never run on GitHub" sentences to replace (see Docs touch-ups); only dse-verify and the HANDOFF entry had them.
3. Owner at landing: the CURRENT block and the HANDOFF entry say "branch" and name `90442d73`; the `draw-steel-elements` gitlink in the superproject is NOT staged (as in r6). PR run 50561713181 at `90442d73` had not finished when this was written; the stability table in the docs is for run 50555484638 at `b2905b84`.
4. Left alone as ruled: r5a L3 (#330), r5b LOW 4, #324, #325, all INFO items.

## Artifacts
- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r7-fix-round.md`
- Hash list (656): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r7-shots.sha256` (also `D/gh323-r7-shots.sha256`)
- Scratch (`D` = `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r7-fix/`): `narrow.sh`, `n-m1def|m1tr|m1trpre.{log,rc,sha256}`, `cmpref.sh`; `bypass.sh`, `bp-before-brl|before-bad|after-badtpl-runnerlike|after-good-runnerlike|after-badtpl.{log,rc}`, `homeRunnerlike/`; `extra.sh`, `l1-fonts|l1-emoji.{log,rc}`; `l2.{sh,log,rc}`; `l6.sh`, `fakeplat.mjs`, `l6-darwin|l6-darwin-nonstrict|l6-narrow.{log,rc}`; `flags.{sh,log}`; `low2-step.sh`; `low3.{sh,log,rc}`, `fakecache/`; `gates1.sh`, `g-{tsc,lint,review,jest,parts}.{log,rc}`; `life.sh`, `life{1,7}.{log,rc,load0,load1}`; `full.sh`, `full-shots.{log,rc}`, `full.{start,end,load0,load1}`, `home-strict/`; `fz.sh`, `freeze.{log,rc}`; `bld.{sh,log,rc,sha}`; `par.sh`, `parity.{log,rc}`.
