# gh349 r1 implement: DONE

- Commit `10673630` on `gh349`, base `origin/develop` `2ed07425` (not moved at final fetch). Not pushed.
- Base run of `DSE_SHOTS_STRICT=1 npm run shots` here: exit 1, `HOST COPY DRIFTED` against 1.16.2. Same command on the commit: exit 0, `host-copy pin OK`, the notice, `shots strict: OK`, 656 PNGs, 0 `FAIL`.
- D1 to D5 implemented. Host copy, `styles-source.css`, frozen shots and baseline unchanged.
- tsc + e2e tsc clean; lint 0/1; lint:review 0/42; jest 16435 passed / 1 skipped (+14 new); freeze 320/320; parts ok 66; parity 0/0/24.
- `main.js` and `styles.css` sha256 equal the base values.
- Not run: full lifecycle, full e2e, CI.

## Change
- `visual-harness/obsidian-host-pin.mjs`: `findPinnedObsidianAsar` (config dir, then cache; unreadable falls through), `obsidianCacheDir`, `diffButtonRules`, `newerObsidianNotice`. `findObsidianAsar` still returns the newest installed; `usable`/`why` removed (no reader). `PINNED_OBSIDIAN` stays 1.15.0.
- `visual-harness/shoot.mjs`: `compareWithObsidian` (rules + tokens) used by the pinned comparison and by `noteNewerObsidian` (never throws, never changes the exit code).
- `visual-harness/obsidian-lifecycle.mjs`: `pinnedFiles()` now calls the shared `obsidianCacheDir()` (one import, one line). Checked with `--check-parts` and one real scenario, `--only=G-S1`: 1/1 ok, pinned 1.15.1 cache hit.
- Comments/docs: README (new "Button host-copy pin" section), CONTRIBUTING, `.repo-docs/ci-cd.md`, `plugin-ci.yml` (comment only), pin file headers, `fetch-obsidian-app-css.mjs`, `obsidian-light-island.mjs`. No CHANGELOG.
- Tests: new `test/unit/build/obsidianHostPin.test.ts` (14); describe title and comment fixed in `obsidianAppCssPin.test.ts`.

## New output lines
OK (real HOME, full strict run):
```
host-copy pin OK (6 button-reaching rules + 14 tokens × dark/light + the styles-source.css listing: the host model matches the pinned Obsidian 1.15.1, read from /home/scott/.config/obsidian/obsidian-1.15.1.asar; 18 further rules whose subject is a plain button were excluded by documented ancestor scope, 0 unclassifiable — see EXCLUDED_ANCESTOR_SCOPES)
```
Notice (same run):
```
OBSIDIAN HOST COPY NOTICE: the installed Obsidian 1.16.2 (/home/scott/.config/obsidian/obsidian-1.16.2.asar) is newer than the pinned 1.15.1 and differs from the button host model:
  button declares
      "--text-color: var(--text-normal); -webkit-app-region: no-drag; display: inline-flex; align-items: center; justify-content: center; color: var(--text-color); font-size: var(--font-ui-small); border-radius: var(--button-radius); corner-shape: var(--button-corner-shape); border: 0; padding: var(--size-4-1) var(--size-4-3); height: var(--input-height); font-weight: var(--input-font-weight); cursor: var(--cursor); font-family: inherit; outline: none; -webkit-user-select: none; user-select: none; white-space: nowrap; transition: var(--button-transition)"
    in Obsidian but
      "--text-color: var(--text-normal); -webkit-app-region: no-drag; display: inline-flex; align-items: center; justify-content: center; color: var(--text-color); font-size: var(--font-ui-small); border-radius: var(--button-radius); corner-shape: var(--button-corner-shape); border: 0; padding: var(--size-4-1) var(--size-4-3); height: var(--input-height); font-weight: var(--input-font-weight); cursor: var(--cursor); font-family: inherit; outline: none; user-select: none; white-space: nowrap; transition: var(--button-transition)"
    in the copy
This does not fail the run. The model is compared with the pinned Obsidian, and is refreshed when the pin (visual-harness/obsidian-lifecycle.pin.mjs) moves.
```
PARTIAL under strict (private HOME with neither; without strict the `shots strict` line is absent and exit is 0):
```
host-copy pin PARTIAL — the styles-source.css [SC205-HOST-RULES] listing agrees with the model (checked; that needs no Obsidian), but the model was not compared with Obsidian itself: no readable app asar of the pinned Obsidian 1.15.1 at /tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/homes/neither/.config/obsidian/obsidian-1.15.1.asar or /tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/homes/neither/.cache/dse-e2e-obsidian/obsidian-app/obsidian-1.15.1.asar. OBSIDIAN_HOST_BUTTON_CSS is UNVERIFIED on this machine; it is NOT known to be wrong. To fetch it, run this in the plugin folder (delete an unreadable copy in the cache first):
  node node_modules/obsidian-launcher/dist/cli.js download app -v 1.15.1 -c "/tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/homes/neither/.cache/dse-e2e-obsidian"

shots strict: FAIL (host-copy pin PARTIAL: the button host model was not compared with Obsidian itself. Provide the pinned Obsidian's app asar: the line above names where it is looked for and the command that fetches it)
```
DRIFTED (tampered pinned asar: base `button` rule `white-space:nowrap` changed to `normal`):
```
HOST COPY DRIFTED — the host model in visual-harness/shoot.mjs does not match the app.css of the pinned Obsidian 1.15.1 (/tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/homes/tampered/.config/obsidian/obsidian-1.15.1.asar):
  button declares
      "--text-color: var(--text-normal); -webkit-app-region: no-drag; display: inline-flex; align-items: center; justify-content: center; color: var(--text-color); font-size: var(--font-ui-small); border-radius: var(--button-radius); corner-shape: var(--button-corner-shape); border: 0; padding: var(--size-4-1) var(--size-4-3); height: var(--input-height); font-weight: var(--input-font-weight); cursor: var(--cursor); font-family: inherit; outline: none; user-select: none; white-space: normal; transition: var(--button-transition)"
    in Obsidian but
      "--text-color: var(--text-normal); -webkit-app-region: no-drag; display: inline-flex; align-items: center; justify-content: center; color: var(--text-color); font-size: var(--font-ui-small); border-radius: var(--button-radius); corner-shape: var(--button-corner-shape); border: 0; padding: var(--size-4-1) var(--size-4-3); height: var(--input-height); font-weight: var(--input-font-weight); cursor: var(--cursor); font-family: inherit; outline: none; user-select: none; white-space: nowrap; transition: var(--button-transition)"
    in the copy
The button host-leak sweep below is only as true as that copy, so fix this FIRST. The pin only moves when someone bumps visual-harness/obsidian-lifecycle.pin.mjs, so either the copy was edited (correct it) or the pin was bumped (re-extract from THIS asar, set PINNED_OBSIDIAN and the provenance comment). Keep the styles-source.css [SC205-HOST-RULES] listing in step, then re-run: the sweep may have real new leaks to close. (An unclassifiable-selector line means obsidian-host-pin.mjs cannot parse a selector Obsidian ships: teach the parser, do not re-extract around it.)
```
Base failure for comparison (first line):
```
HOST COPY DRIFTED — the host model in visual-harness/shoot.mjs no longer matches the app.css of the Obsidian installed here (/home/scott/.config/obsidian/obsidian-1.16.2.asar, version 1.16.2):
```

## Real function under private HOMEs
A temporary `visual-harness/_gh349-driver.mjs` (shoot.mjs up to its main `try`, plus one call to `assertHostCopyPinnedToObsidian`; deleted before the commit). Each ran default and strict.

| HOME | default | strict |
|---|---|---|
| cache only | 0, OK | 0, OK |
| cache + 1.16.2 in config | 0, OK + notice | 0, OK + notice |
| neither | 0, PARTIAL | 1, PARTIAL |
| only 1.16.2 | 0, PARTIAL + notice | 1, PARTIAL (stops before the notice) |
| tampered 1.15.1 | 1, DRIFTED | 1, DRIFTED |
| 1.15.1 good + truncated 1.16.2 | 0, OK, no notice | 0, OK, no notice |
| truncated 1.15.1 in config, good cache | 0, OK | 0, OK |

The fetch command was run as printed with `-c <scratch>/fetch-cache`: exit 0, bytes identical (`cmp`) to the 1.15.1 asar in `~/.config/obsidian`, and the driver with `OBSIDIAN_CACHE` there gave OK (default and strict). `obsidian-launcher` does not replace an existing file, hence "delete an unreadable copy in the cache first".

## Break-each-piece (each turned its test red; source restored)
No config location (3 red), no cache location (4), cache first, `existsSync` instead of readability, newest installed taken as pinned, `OBSIDIAN_CACHE` ignored, `XDG_CACHE_HOME` ignored, wrong default version, `PINNED_OBSIDIAN` newer than the lifecycle pin, no declaration compare, no added-rule, no removed-rule, no unclassifiable, `FAIL` in the notice (1 red each).

## Not verified
- Full lifecycle, full e2e, the GitHub `shots-freeze` job, non-Linux.
- The `catch` branch of `noteNewerObsidian` was not exercised.
- jest does not cover the two functions in `shoot.mjs` (not importable); only the driver and the full run do.

## Drive-by fixes
- `obsidian-lifecycle.pin.mjs`: "confirm 65/65" now 66/66 (named in the commit message).

## Follow-ups
- `styles-source.css` comments are now wrong, left alone per D5: about line 16443 ("the floor for the hand-maintained button-rule model"), 17682 to 17683 and 17790 (copy re-extracted from / compared with the "installed Obsidian").
- `obsidian-lifecycle.mjs` about line 8484 says lifecycle "runs the newest installed Obsidian (1.15.0)"; already stale before this change.

## Evidence (all under `/tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/`)
`base-shots.log` `base-shots.exit` `base-build.log` `base-sha.txt` `shots.log` `shots.exit` `shots.count` `freeze.log` `jest.log` `build.log` `sha.txt` `check-parts.log` `parity.log` `tsc.log` `tsc-e2e.log` `lint.log` `lint-review.log` `scenarios.log` `scenarios.py` `make-driver.py` `drv-*.log` `fetch.log` `fetched.log` `mutate.py` `mutate.log` `lifecycle-gs1.log` (each gate has a `.exit` file beside its log).

## r1b (both follow-ups folded, comments only)
- Commit `f0f847e3` on `10673630`; base `origin/develop` `2ed07425`, not moved. Not pushed. Worktree clean.
- `styles-source.css`: the three comments (about 16443, 17682, 17790) now say the copy is compared with the pinned Obsidian and that `PINNED_OBSIDIAN` is the version it was extracted from. Line count unchanged; fence and rules untouched.
- `obsidian-lifecycle.mjs` about 8484: "newest installed Obsidian (1.15.0)" is now the pinned Obsidian.
- Build: `styles.css` `663a73e9d504...`, `main.js` `39c8ccaa2392...` (both equal the base). tsc and e2e tsc exit 0; lint 0 errors 1 warning; lint:review 0 errors 42 warnings; jest 16435 passed / 1 skipped; parts ok, 7 parts, 66 scenarios.
- No new shots, freeze or parity run (built bytes unchanged). The follow-ups listed above are closed.
- Logs: `/tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/r1b-{tsc,tsc-e2e,lint,lint-review,check-parts,build,jest}.log` with `.exit` files, `r1b-sha.txt`.

## r3 (review findings L1 to L3 and the stale e2e comment)
- Commit `ea499ce8` on `f0f847e3`; base `origin/develop` `2ed07425`, not moved. Not pushed. Worktree clean.
- L1: added the reviewer's test (moved selector or at-rule). Red with the branch disabled, with only the selector compared, with only the at-rule compared.
- L2: the three "floor" wordings fixed (`floorVersion` name left; the reviewer called the rename optional).
- L3: `obsidianCacheDir` uses `||`, so an empty `OBSIDIAN_CACHE` or `XDG_CACHE_HOME` is unset (lifecycle too, through the helper). New test, red with both `??` and with either one alone.
- `chrome-live-preview.e2e.ts` comment: lifecycle runs the pinned Obsidian.
- tsc and e2e tsc exit 0; lint 0 errors 1 warning; lint:review 0 errors 42 warnings; jest 16437 passed / 1 skipped; parts ok, 7 parts, 66 scenarios; `main.js` `39c8ccaa2392...`, `styles.css` `663a73e9d504...` (equal the base).
- Not run: shots, freeze, parity, lifecycle scenarios, e2e (r4 runs the gates on the final head).
- Logs: `/tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/r3-{tsc,tsc-e2e,lint,lint-review,check-parts,build,jest,mutate}.log` with `.exit` files, `r3-sha.txt`, `mutate-r3.py`.

## r3b (re-review findings L4 and L5)
- Commit `c94b78ec` on `ea499ce8`; base `origin/develop` `2ed07425`, not moved. Not pushed. Worktree clean.
- L4: `e2e/run.mjs` calls the shared `obsidianCacheDir()`; no import removed (`os` and `path` are still used). Base and head cache lines compared over 16 combinations of unset / set / empty / relative: identical except where a variable is empty, which now counts as unset.
- One real run with `OBSIDIAN_CACHE=` and `XDG_CACHE_HOME=` empty, `npm run e2e -- --only=STAM-S01`: exit 0, 1/1 ok, pinned 1.14.4, no download line, no cache folder made in the plugin dir.
- L5: `obsidian-lifecycle.mjs` about line 229 now says the harness runs the pinned Obsidian, with `--obsidian=installed` and `DSE_LIFECYCLE_ASAR` for installed ones.
- tsc and e2e tsc exit 0; lint 0 errors 1 warning; lint:review 0 errors 42 warnings; jest 16437 passed / 1 skipped; parts ok, 7 parts, 66 scenarios; `main.js` `39c8ccaa2392...`, `styles.css` `663a73e9d504...` (equal the base).
- Not run: full e2e, lifecycle scenarios, shots, freeze, parity.
- Logs: `/tmp/claude-1000/s/281410877227/scratchpad/gh349-r1-k7q2/r3b-{tsc,tsc-e2e,lint,lint-review,check-parts,build,jest,e2e,cachedir}.log` with `.exit` files (no `.exit` for cachedir), `r3b-sha.txt`, `cachedir-check.mjs`.
