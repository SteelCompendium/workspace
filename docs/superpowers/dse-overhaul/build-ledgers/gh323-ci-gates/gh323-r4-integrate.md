# gh323 r4: integrate lifecycle onto gh323-ci-gates, four folds, full local battery, branch pushed

**Executive summary**
1. DONE. `gh323-ci-gates` pushed to origin, head `b2905b840c45e1d73991b597b561afcd6dd49a97` (plain push, new branch, no PR, no comment). `origin/develop` still `230514d0` (no rebase). 19 commits `230514d0..b2905b84`: r2b/r2c's 11, r3's 5 cherry-picked (`a09a377a`, `6ebd63ff`, `698d3cfb`, `9fcd3457`, `c73a41da`), then the folds `0cf25245` (cache save from part 1 only), `b3cc74e7` (obsidian-launcher devDependency), `b2905b84` (host-copy pin in CI + strict fails on PARTIAL).
2. Nothing lost: `git diff 67e8c212 HEAD -- obsidian-lifecycle.mjs lifecycle-parts.mjs obsidian-lifecycle.pin.mjs test/unit/build/lifecycleParts.test.ts` is empty. `plugin-ci.yml` vs `230514d0`: 2 hunks, 0 removed lines, the `e2e` job byte-identical (both hunks are insertions around it: the `test` step at line 53 and everything after `e2e`'s last line). Jobs: test, e2e, shots-freeze, lifecycle-part, lifecycle. Only conflict was plugin-ci.yml (keep both); README merged cleanly.
3. Fold 3 proven both ways on FULL runs (the host-copy pin runs only in an unnarrowed sweep; a narrowed `--element=statblock --bg=dark` strict run ends rc 0 without ever reaching it): private HOME without asar: rc 1, `shots strict: FAIL (host-copy pin PARTIAL ...)`; private HOME with the 1.15.1 asar: rc 0 and `host-copy pin OK (6 button-reaching rules + 14 tokens x dark/light + ... verbatim Obsidian 1.15.1; 18 further rules ...excluded..., 0 unclassifiable)`. No HOST COPY DRIFTED.
4. Fold 2 lockfile diff: package.json +1 line, package-lock.json +1 line (root devDependencies entry only), 0 `"version"` lines changed; `npm ci --dry-run` rc 0, `npm ls obsidian-launcher` = 3.3.0 direct + deduped under wdio-obsidian-service.
5. Battery on HEAD: tsc clean; lint 0 errors / 1 warning; lint:review 0 / 42 warnings (= baseline); jest 15630 passed, 1 skipped (r2c 15619 + r3's 11); lifecycle 64/64 = 21/16/9/4/7/4/3 ok, 0 failed, 179/301/376/289/373/289/201 s (load 1.3-2.4 at the end of each, 4.5 at part 1 start); strict shots rc 0, 656 PNGs, 735 s; freeze OK 320/320; all 656 hashes IDENTICAL to r2c's list; parity 0 GAPs, 0 undeclared WARNs, 24 declared.
6. Host-leak numbers: button 165 kinds / 990 comparisons, modal 46 / 276, capture clip 152 + 42. e2e not run locally: `build-no-check` on HEAD and on a clean `230514d0` worktree give identical `main.js` `a1ded33f20fc...b3af` and `styles.css` `0e8d6e3c05fc...d536`.
7. Fold 4 (npm run names): all work as written, no code change (details below). The single 35-minute `npm run obsidian-lifecycle` (all 64) was NOT run as one invocation; the seven `--part=N/7` runs are the same code path and total 64/64. Not run on GitHub: nothing triggers from this push.

---

## 1. Integration (T1)

- `git fetch origin`: `origin/develop` = `230514d0` (unchanged). Worktree clean at `1589482a` at start.
- `git fetch <clone> gh323-lifecycle` (FETCH_HEAD `67e8c212`), cherry-picked in order. New shas: `8c22205b`->`a09a377a`, `b88e16e6`->`6ebd63ff`, `3105eec1`->`698d3cfb`, `1cb324eb`->`9fcd3457`, `67e8c212`->`c73a41da`. The probe commit `7ca04eb4` was not taken.
- Conflict: `.github/workflows/plugin-ci.yml` at `1cb324eb`, three adjacent regions (both sides add a job; the job headers, the shared `steps:`/checkout/setup-node/`npm ci` prefix and the "Upload failure evidence" step head interleave). Resolved mechanically as "keep both": the r2b/r2c file (with r3's `test` step, which merged cleanly) followed by r3's whole `lifecycle-part` + `lifecycle` block, built from the two sides of each region (script `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r4-impl/resolve.py`). Check: `git diff 1cb324eb -- plugin-ci.yml` after resolution is +85 lines (the shots-freeze job) and 0 deletions. README.md: auto-merged.
- Nothing-lost diff (empty): `git diff 67e8c212 HEAD -- visual-harness/obsidian-lifecycle.mjs visual-harness/lifecycle-parts.mjs visual-harness/obsidian-lifecycle.pin.mjs test/unit/build/lifecycleParts.test.ts`.
- `e2e` identical: `git diff 230514d0 HEAD -- .github/workflows/plugin-ci.yml` = hunks `@@ -53,6 +53,11` and `@@ -260,3 +265,236`, zero lines starting with `-`; both insertions lie outside the e2e job body.
- `baseline.sha256`: `git diff 230514d0 HEAD` shows 0 removed lines (280 old lines untouched). No Claude/AI attribution in any of the 19 commit messages (grep for claude/co-authored/anthropic: 0).

## 2. Folds (T2)

1. `0cf25245`: in `lifecycle-part`, "Check the Obsidian download is complete" gets `matrix.part == 1 &&` in its `if`; the save step needs that step's output, so it only runs on cell 1. The three comment lines say why (seven saves of one immutable key leave six "Cache save failed." annotations; every cell still restores). Not run on GitHub (cannot: the workflow runs only on PR / push to main, develop).
2. `b3cc74e7`: `"obsidian-launcher": "3.3.0"` in devDependencies (exact, like the other wdio/launcher pins) and the same line in the lockfile's root `packages[""].devDependencies`. I first ran `npm install --package-lock-only`, but this machine's npm rewrote ~44 unrelated lines (`"peer": true` flags, dropped `@emnapi/*` optional entries), so I reverted the lockfile and added the single line by hand. Result: `git diff --numstat` = `1 0 package-lock.json`, `1 0 package.json`; changed `"version"` lines: none. `npm ci --ignore-scripts --dry-run` rc 0; `npm ls obsidian-launcher`: `obsidian-launcher@3.3.0` direct, `deduped` under `wdio-obsidian-service@3.3.0`. The `node_modules/obsidian-launcher` lock entry already carried `"dev": true`.
3. `b2905b84`:
   - Workflow, `shots-freeze`, new step "Fetch the pinned Obsidian app asar for the host-copy pin" BEFORE "Screenshot sweep (strict)": reads `LIFECYCLE_OBSIDIAN.app` from `visual-harness/obsidian-lifecycle.pin.mjs`, `node node_modules/obsidian-launcher/dist/cli.js download app -v "$app" -c "$RUNNER_TEMP/obsidian-app-cache"`, copies `obsidian-app/obsidian-$app.asar` to `$HOME/.config/obsidian/obsidian-$app.asar`, `ls -l`. No cache step (about 25 MB). The CLI spelling `download app -v <v> -c <dir>` was run locally in a scratch dir: rc 0, `obsidian-app/obsidian-1.15.1.asar` 24,715,194 B, sha256 `42bf7f34...b2eb` (equal to the asar used for the proof below; `-i` is not needed for `app`). On a runner: NOT run (no run starts from this push).
   - `shoot.mjs`: in the existing strict console hook, a printed `host-copy pin PARTIAL` now prints `shots strict: FAIL (host-copy pin PARTIAL: the button host model was not compared with Obsidian itself. Provide ~/.config/obsidian/obsidian-<x.y.z>.asar at 1.15.0 or newer: CI fetches the lifecycle-pinned app asar into it, locally run Obsidian once or copy that file there)` and exits 1 at once (the pin runs at about minute 8 of a 12-minute sweep, so it does not wait for the end). `strictSeen.hostCopyOk` added; the final strict line says `host-copy pin OK` or `host-copy pin not run (narrowed run)` (before: `host-copy pin checked`, which was printed even when the pin never ran). Default (non-strict) behaviour unchanged. README strict paragraph updated.
   - Deviation from the brief: it said to prove on a narrowed run. The host-copy pin only runs in an unnarrowed sweep (`assertHostCopyPinnedToObsidian` sits in the block "skipped on a narrowed run"), so a narrowed strict run never prints PARTIAL: with a private HOME and no asar, `--element=statblock --bg=dark` ended `rc=0 ... shots strict: OK (... host-copy pin checked)`. I therefore proved both directions on full sweeps:
     - A (no asar): `HOME=<private empty> PLAYWRIGHT_BROWSERS_PATH=/home/scott/.cache/ms-playwright DSE_SHOTS_STRICT=1 npm run shots`: rc=1; log line 695 is the PARTIAL notice (found only `/opt/Obsidian/resources/obsidian.asar`, unusable), line 697 the strict FAIL line above. Log `fold3a-full.log`.
     - B (asar): same with `<private HOME>/.config/obsidian/obsidian-1.15.1.asar` (copied from `~/.cache/dse-e2e-obsidian/obsidian-app/`): rc=0, 735 s, exact line: `host-copy pin OK (6 button-reaching rules + 14 tokens × dark/light + the styles-source.css listing: the host model is verbatim Obsidian 1.15.1; 18 further rules whose subject is a plain button were excluded by documented ancestor scope, 0 unclassifiable — see EXCLUDED_ANCESTOR_SCOPES)`, ending `shots strict: OK (0 skipped gates; app.css pinned-cache; emoji font pinned-cache; host-copy pin OK)`. Log `fold3b-full.log`. This is also the T3 shots run (same code as HEAD: the commit after it changed only files already in the working tree; nothing else touched `shoot.mjs`).
   - No new jest test: `shoot.mjs` runs its sweep at import, so the hook cannot be unit-tested without a launch; the two full-sweep runs above are the proof. Say if you want a jest guard anyway.
4. npm names (each ran on HEAD-equivalent code): `npm run obsidian-lifecycle -- --check-parts` rc 0 `parts ok: 7 parts, 64 scenarios, each in exactly one part`; `npm run obsidian-lifecycle -- --part=N/7` for N=1..7 see T3; `npm run obsidian-lifecycle -- --obsidian=installed --only=G-S108` (narrowed; the bare `--obsidian=installed` would run all 64 for 35 min) rc 0, `start: obsidian 1.16.1 [installed /usr/bin/obsidian] ... 1 scenario(s)`, `done: 1/1 ok`; `npm run shots` (strict, full) rc 0; `npm run freeze` `freeze OK (320/320 frozen print PNGs byte-identical — steel-print twin + steel-realprint)`; `npm run freeze -- --allow-missing` same line rc 0; priming scripts: `npm run emoji-font` rc 0 `emoji font OK (pinned-cache): ... sha256 39ee3c58...1817`, `npm run host-css` rc 0 (prints the expected `OBSIDIAN APP.CSS PIN DRIFT` note: installed Obsidian is 1.16.1, the gate stays on the pinned 1.13.7, `host sheet: pinned-cache, Obsidian 1.13.7`). The default pin `npm run obsidian-lifecycle` (no args) was not run as one 35-minute invocation. No code change was needed.

## 3. Battery on HEAD (T3)

| gate | result |
|---|---|
| `npm run tsc` | rc 0, clean |
| `npm run lint` | rc 0: 0 errors, 1 warning (`CompendiumDestination.ts` hardcoded-config-path, existing) |
| `npm run lint:review` | rc 0: 0 errors, 42 warnings (= develop baseline; 0 new) |
| `npx jest` | rc 0: Test Suites 341 passed + 1 skipped (342); Tests 15630 passed, 1 skipped (15631). = r2c's 15619 + r3's 11. The 1 skip is one of the existing guards (`migrationCensus`, `token-coverage` or `printTwinDeltaAllowedSet`; a run of those three files shows `1 skipped, 35 passed`); r3 saw 4 skips on a bare clone, here only 1 because `visual-harness/dist` is populated. I did not pinpoint which. |
| lifecycle parts | 1: 21/21 179 s · 2: 16/16 301 s · 3: 9/9 376 s · 4: 4/4 289 s · 5: 7/7 373 s · 6: 4/4 289 s · 7: 3/3 201 s; every `done: n/n ok, 0 failed`, rc 0, 0 `FAIL` lines; run under `flock /tmp/dse-full-gate.lock`; load 1-min 4.5 at the start of part 1, 1.3 to 2.4 after each part; pin 1.15.1/1.15.1 cache hit in `~/.cache/dse-e2e-obsidian`. No reds, so no reruns. (Part 2 301 s vs 320 s expected; the others equal r3.) |
| `DSE_SHOTS_STRICT=1 npm run shots`, private HOME with the 1.15.1 asar | rc 0, 735 s wall, 656 PNGs; button host-leak OK 165 kinds x 3 states x dark/light = 990 comparisons; modal button host-leak OK 46 kinds / 276 comparisons (12 scenarios, 11 classes); capture clip OK 152 screen + 42 print; chrome host-leak 18 combos; `shots strict: OK (0 skipped gates ...)` |
| `npm run freeze` | `freeze OK (320/320 ...)` rc 0 |
| 656 hashes vs `gh323-r2c-shots.sha256` | IDENTICAL (`LC_ALL=C sort -k2` both, `cmp`); list: `gh323-r4-shots.sha256` |
| `npm run parity` (last) | rc 0: `0 gap(s), 0 undeclared warning(s), 24 declared deferral(s)` |
| `main.js` / `styles.css` identity (`npm run build-no-check`) | HEAD and clean `230514d0` (scratch `git worktree`, removed after): `main.js` `a1ded33f20fc27fe4d3b61e34d447e108b8104452309ecef47892642c3a5b3af` both; `styles.css` `0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536` both |

e2e not run locally (as briefed). The worktree was clean (`git status --short` empty) after every gate, including parity.

## 4. Push (T4)

`git -C .../draw-steel-elements push -u origin gh323-ci-gates`: `* [new branch] gh323-ci-gates -> gh323-ci-gates`; `git ls-remote --heads origin gh323-ci-gates` = `b2905b840c45e1d73991b597b561afcd6dd49a97`. No PR, no comment, no other branch touched; the probe branches are not deleted.

## Final commit list (`230514d0..b2905b84`, oldest first)

4f06d959 fonts (hermetic fontconfig) · f012523b freeze · 8c79a2c9 strict · 0458ad70 shots-freeze job · e9a85748, 9733eb0e, 3a12e72c font config fixes · efade940 freeze test fix · 2f6ac54d emoji fetch · 70838031 cache step · 1589482a README · a09a377a G-S52 · 6ebd63ff t.ev · 698d3cfb pin + launcher + parts + flags · 9fcd3457 Plugin CI lifecycle jobs · c73a41da lifecycle README · 0cf25245 cache save from part 1 · b3cc74e7 launcher devDependency · b2905b84 host-copy pin in CI + strict PARTIAL.

## Drive-by fixes
- In `b2905b84`: the strict summary line said `host-copy pin checked` even on a narrowed run where the pin never runs (and `host-copy pin PARTIAL` can no longer reach it); now `host-copy pin OK` / `host-copy pin not run (narrowed run)`. Local to the code the fold edits.

## Follow-ups
1. The `shots-freeze` asar fetch step and the part-1-only cache save are untested on GitHub (no trigger from a branch push). The PR's first run is their first run; the CLI command itself is proven locally.
2. The fetched 25 MB asar is downloaded from github.com on every `shots-freeze` run (no cache step); same network exposure class as the app.css fetch, but uncached.
3. `npm run host-css` prints a PIN DRIFT note on Scott's machine (installed Obsidian 1.16.1 vs the 1.13.7 pin): by design, rc 0.
4. Which of the three skip-guarded jest files holds the single skip was not pinpointed.
5. Docs still describe the old lifecycle default (skill, PROJECT.md, CONTRIBUTING.md): docs round.
6. Scratch worktree `base-wt` removed; scratch dirs under `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r4-impl/` (`home-a`, `home-b`, `dl-cache`, about 100 MB) are safe to delete.

## Artifacts
- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r4-integrate.md`
- Hash list (656): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r4-shots.sha256`
- Scratch (logs, rc files, scripts): `/tmp/claude-1000/s/064837149387/scratchpad/gh323-r4-impl/` : `fold3a-full.log|.rc` (strict, no asar, rc 1), `fold3b-full.log|.rc` (strict, with asar, rc 0, 735 s; `.start`), `fold3-a.log` (narrowed run, rc 0, never reaches the pin), `t3-{tsc,lint,review,jest}.log`, `t3a.rc`, `life{1..7}.log|.rc`, `freeze.log|.rc`, `parity.log|.rc`, `bld-{head,base}.log`, `bld.sha`, `bld.rc`, `dl.log|.rc` (launcher `download app`), `f4-*.log`, `f4.rc`, `f4b.log|.rc`, `resolve.py` (conflict resolution), `fold3{,b,c,d}.py`, `lock.before` (lockfile before the fold).
