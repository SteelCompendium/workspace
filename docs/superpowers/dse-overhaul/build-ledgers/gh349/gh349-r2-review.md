# gh349 r2 review: APPROVE

- Head `f0f847e3` on `2ed07425` (origin/develop, not moved). No HIGH or MEDIUM finding; 3 LOW, none blocking.
- The gate cannot print `host-copy pin OK` without comparing: 22 cases with private HOMEs, default and strict. Nothing is weaker than base except what D1 to D3 intend.
- Full strict `shots`, ordinary HOME (1.15.1 + 1.16.2): exit 0, 656 PNGs, 0 `FAIL`, pin OK + notice, `shots strict: OK`. Freeze 320/320.
- jest 16435 passed / 1 skipped; tsc (incl. e2e) clean; lint 0/1; lint:review 0/42; parts ok 7/66; build hashes equal base.
- L1: `diffButtonRules` can lose its selector/at-rule comparison and jest stays green (test gap; the code is right).
- L2: README.md:325 still names "SC-205's own version floor", which is gone; two smaller leftovers.
- L3: an empty `OBSIDIAN_CACHE` or `XDG_CACHE_HOME` looks in the plugin folder and tells you to download there. The expression is moved from lifecycle, not new.
- Not run: lifecycle, e2e, GitHub CI, non-Linux.

## Findings

### L1 (LOW, test gap): `visual-harness/obsidian-host-pin.mjs:452`
`else if (r.ctx !== m.ctx || r.sel !== m.sel)` has no test. Three mutants survive: the branch disabled, only `sel` compared, only `ctx` compared.
Failure scenario: someone edits this function and drops a half; Obsidian then moves `button:hover` to another selector or at-rule with the same declarations, and the pin prints OK. This is the kind of miss the pin exists for (SC-203, `@media`).
The shipped code does catch it: the 1.14.4 asar under the pinned name gives `rule #3`, `#5` and `#6` lines and exit 1.
Fix: add before `test/unit/build/obsidianHostPin.test.ts:148`. Tried in my clone: green unmutated, red on all three mutants.
```ts
	it('names a rule that moved to another selector or at-rule with the same declarations', () => {
		expect(diff('button{color:red}button:focus{color:blue}')).toEqual(['rule #2 is button:focus in Obsidian but button:hover in the copy']);
		expect(diff('button{color:red}@media(hover:hover){button:hover{color:blue}}')).toEqual([
			'rule #2 is @media(hover:hover) { button:hover } in Obsidian but button:hover in the copy',
		]);
	});
```

### L2 (LOW, stale wording)
- `visual-harness/README.md:325`: heading "Offline fallback, decoupled from SC-205's own version floor." No floor exists now, and the sentence that explained it was removed below. Fix: "**Offline fallback.**"
- `visual-harness/fetch-obsidian-app-css.mjs:141`: "cannot be compared against anything, pin or floor alike". Fix: end at "anything".
- `test/unit/build/obsidianAppCssPin.test.ts:100`: "NEWER than the floor" (and the name `floorVersion`, lines 81 and 89). Fix: "newer than the model's version"; rename optional.

### L3 (LOW, existing behaviour now reached by `shots`): `visual-harness/obsidian-host-pin.mjs:100`
`??` keeps an empty string. With `OBSIDIAN_CACHE=''` the cache dir is the plugin folder; with `XDG_CACHE_HOME=''` it is `<plugin>/dse-e2e-obsidian`. A good asar in `~/.cache` is then missed, the run says PARTIAL (strict: exit 1), and the printed command downloads 25 MB into the repo, where neither path is gitignored. `e2e/README.md:44` documents `${XDG_CACHE_HOME:-~/.cache}`, which treats empty as unset.
It is loud and consistent, never a false OK. Fix if wanted: `||` for both operators. `obsidian-lifecycle.mjs` uses the same function, so it changes there too. `e2e/run.mjs` was not changed or tested here.

### Seen, no action asked
- A newer asar whose own button CSS contains the text `host-copy pin PARTIAL` or `SKIPPED` would trip strict mode, because the notice prints that CSS. Only reachable with a fabricated asar.
- A newer installed asar that cannot be read gives no line at all (`shoot.mjs:1843`). That suits a download in progress.
- In 2 of 44 probe runs Chromium failed in `selfCheckBrowserFonts` (`Page.captureScreenshot: Unable to capture screenshot`, exit 1) while load reached 18. That is before the changed code and in a file this branch does not touch. Both cases passed when run again.

## Probes

### 1 and 2. When does it pass, when does it fail (real `assertHostCopyPinnedToObsidian`, private HOMEs)
| case | default | strict |
|---|---|---|
| only 1.15.1 in config (CI layout) | 0 OK | 0 OK |
| 1.15.1 + 1.16.2 in config | 0 OK + notice | 0 OK + notice |
| 1.16.2 in config, 1.15.1 only in cache | 0 OK + notice | 0 OK + notice |
| only 1.16.2 | 0 PARTIAL + notice | 1 PARTIAL |
| neither (`/opt` asar present on this machine) | 0 PARTIAL | 1 PARTIAL |
| both copies truncated | 0 PARTIAL | 1 PARTIAL |
| config truncated, cache good | 0 OK | 0 OK |
| empty app.css | 0 PARTIAL | 1 PARTIAL |
| blank app.css; no button rules; `--input-height` gone | 1 DRIFTED | 1 DRIFTED |
| 1.16.2 or 1.14.4 bytes under the 1.15.1 name | 1 DRIFTED | 1 DRIFTED |
| older 1.14.4 in config; newer with equal CSS; newer is a directory | 0 OK, no notice | 0 OK, no notice |
| `OBSIDIAN_CACHE` relative | 0 OK | 0 OK |
| `OBSIDIAN_CACHE` empty, or a literal `~/...`; `XDG_CACHE_HOME` empty | 0 PARTIAL | 1 PARTIAL |

0 against 0 rules would need both the model and the `styles-source.css` listing emptied, as on base. A token empty on both sides compares equal, as on base; all 14 resolve in the model today. The pinned file's version is trusted by name, as on base; wrong bytes are DRIFTED unless its button CSS is the same.

### 3. CI
Private HOME with only `~/.config/obsidian/obsidian-1.15.1.asar`: OK in strict. The job's download command into an empty cache: exit 0, bytes identical to the installed 1.15.1. The full sweep was not run under that HOME, only the pin function.

### 4. Notice
- Forced a throw inside the newer comparison: prints `the newer installed Obsidian was not compared: Error: Target crashed`, exit 0, default and strict. This is the `catch` r1 did not exercise.
- Truth about 1.16.2: one line, the base `button` rule, only `-webkit-user-select: none` added; no token line.

### 5. `fetch-obsidian-app-css.mjs`
Base and head run offline with no cache under 4 HOMEs: output identical, including the `installed-fallback` warning and `OBSIDIAN APP.CSS PIN DRIFT`.
"Delete an unreadable copy in the cache first" is true: the launcher left a 1000-byte file in place and exited 0.

### 6. Mutation (26 mutants of `obsidian-host-pin.mjs`, two pin test files)
17 red, 9 survived:
- three in L1;
- `path.resolve` dropped, default `env` ignored, excluded count always 0, pinned version missing from the notice: cosmetic, or seen only by the driver and the full run;
- `findObsidianAsar` returning the oldest, or sorting as text. It had no test on base either; it now only feeds the notice and the app.css drift line and fallback.

jest does not cover `compareWithObsidian` and `noteNewerObsidian` in `shoot.mjs` (not importable); probes 1 to 4 do.

### 7. Docs
Read every touched statement and grepped for the four phrases. All true except L2. `e2e/specs/stamina-bar/chrome-live-preview.e2e.ts:5` says lifecycle "runs the newest installed Obsidian": stale since #323, about lifecycle and not this pin, not in this diff.
No attribution trailer in either commit; `git diff --check` clean.

## Tree
Worktree clean at `f0f847e3`. `main.js` and `styles.css` were removed for jest and put back with the same sha256.

## Evidence (`/tmp/claude-1000/s/281410877227/scratchpad/gh349-r2-w8v3/`)
`shots.log` `freeze.log` `jest.log` `tsc.log` `lint.log` `lint-review.log` `check-parts.log` `build.log` (with `.exit` files), `build-sha.txt`, `probe.py` `probe.out` `probe-rerun.out` `probe-<case>-<strict>.log`, `throw-0.log` `throw-1.log`, `fbase-*.log` `fhead-*.log`, `mutate.py` `mutate.out`, `fixtest.py` `fixtest.out`.

# Re-review of `f0f847e3..ea499ce8`: APPROVE

One commit, 6 files, +19/-6. L1, L2 and L3 are closed, and so is the stale e2e comment. Two new LOW (L4, and L5 which is an older stale comment), neither blocking. Checked in my own clone; nothing run or touched in the worktree. origin/develop is still `2ed07425`.

| item | result |
|---|---|
| L1 | test added as prescribed; red on all three mutants (branch off, no at-rule, no selector), 1 failed / 15 passed each |
| L2 | README.md:325, `fetch-obsidian-app-css.mjs:141` and `obsidianAppCssPin.test.ts:100` corrected; no such wording left |
| L3 | `\|\|` for both variables; the new test is red with `??` put back on `OBSIDIAN_CACHE`, and red with it on `XDG_CACHE_HOME` |
| stale comment | `chrome-live-preview.e2e.ts:5` now says the pinned Obsidian: true |

- **Same path for non-empty values:** old and new `obsidianCacheDir` compared over 392 combinations (unset, empty, absolute, relative, `~`, a space, `0`, `false`, `/`). 362 equal, 30 differ, and each of the 30 has an empty variable.
- **Nothing else moved:** the only code change is the one return line at `obsidian-host-pin.mjs:101`; the rest is comments, README and tests. No attribution trailer; `git diff --check` clean.
- Both pin test files 28 passed; e2e tsc exit 0; eslint on the 5 changed code files exit 0; lifecycle parts ok 7/66.

### L4 (LOW, new): `e2e/run.mjs:464` still uses `??`
It builds the same path with its own copy of the old expression. With an empty variable, e2e now uses a folder inside the current directory while `shots` and lifecycle use `~/.cache/dse-e2e-obsidian`. Before this commit all three agreed. So for that case the comment at `obsidian-host-pin.mjs:98` ("the download cache `npm run e2e` and `npm run obsidian-lifecycle` use") is false, and so is `e2e/README.md:44`.
Scenario: `XDG_CACHE_HOME= npm run e2e` from the plugin folder downloads about 1 GB into `<plugin>/dse-e2e-obsidian`, which git does not ignore.
Fix: `const cache = obsidianCacheDir();` with an import from `../visual-harness/obsidian-host-pin.mjs`, or `||` twice on that line.
I missed this in the first review: grep skips `e2e/run.mjs` as binary. I searched again with `-a`, and no other copy of the expression turned up.

### L5 (LOW, stale since #323, outside the delta): `visual-harness/obsidian-lifecycle.mjs:229`
"The harness runs the newest installed Obsidian; `DSE_LIFECYCLE_ASAR=1.15.1` runs the 1.15 slice". By default it runs the pinned 1.15.1; the newest installed one needs `--obsidian=installed`. Same kind of comment as the two already folded.
Fix: "The harness runs the pinned Obsidian (1.15 slice); `--obsidian=installed` runs the newest installed one."

Not run: full jest, full lint, build, shots, lifecycle, e2e (r4 has them).
Evidence in `/tmp/claude-1000/s/281410877227/scratchpad/gh349-r2-w8v3/`: `equiv.mjs` `equiv.out` `mut2.py` `mut2.out` `re-tsc-e2e.log` `re-lint.log` `re-parts.log`.

# Re-review of `ea499ce8..c94b78ec`: APPROVE

One commit, 2 files, +3/-2. L4 and L5 are closed. No new finding. Own clone only; origin/develop is still `2ed07425`.

- **L4:** `e2e/run.mjs:465` calls `obsidianCacheDir()`. No copy of the `??` expression is left (searched with `grep -a`). `e2e/README.md:44` and the comment at `obsidian-host-pin.mjs:98` are true again, also with empty variables.
- **L5:** `obsidian-lifecycle.mjs:229` is correct: pinned by default, `--obsidian=installed` runs the newest installed one, `DSE_LIFECYCLE_ASAR=<x.y.z>` picks an installed version (matches `resolveObsidian`).
- **No side effects:** evaluating `obsidian-host-pin.mjs` leaves environment, cwd, globals, process listeners and active resources unchanged and prints nothing. The only file calls are Node loading the two modules; a control pair of empty modules makes the same six.
- **No import cycle:** `e2e/run.mjs` -> `x11-pointer.mjs`, `xvfb-owned.mjs`, `obsidian-host-pin.mjs` -> `obsidian-lifecycle.pin.mjs`, which imports nothing. Nothing imports `run.mjs`.
- **CI folder:** ran `run.mjs` before and after, stopped right after it computes the folder. With the CI value (`OBSIDIAN_CACHE=$HOME/.cache/dse-e2e-obsidian`) both give that folder, for `--shards=4`, `--shards=1` and no flag. It is computed once in the parent and handed to every shard as an absolute path in `OBSIDIAN_CACHE` and `DSE_E2E_CACHE`, so the cache restore, completeness and save steps still match. Unset, `XDG_CACHE_HOME` set and relative values: also the same (24 of 24 runs). Only the empty-variable runs differ (6 of 6), as intended.
- e2e tsc exit 0; eslint on both files exit 0; `lint:review` ignores `e2e/run.mjs` by config, before and after, so it says nothing about this file; lifecycle parts ok 7/66; an unknown e2e argument still exits 2.

Not run: a real e2e or lifecycle run, full gates, GitHub CI. No jest test covers the call in `run.mjs`; r4's e2e run does.
Evidence in `/tmp/claude-1000/s/281410877227/scratchpad/gh349-r2-w8v3/`: `graph.out` `hook.out` `hook-control.out` `cachecmp.py` `cachecmp.out` `re2-*.log`.
