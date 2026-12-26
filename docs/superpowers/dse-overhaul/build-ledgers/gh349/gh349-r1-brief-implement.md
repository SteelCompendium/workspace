# gh349 r1: implement (read `gh349-brief-common.md` and `gh349-decisions.md` first; D1 to D5 are the design)

Goal: `npm run shots` on a machine with Obsidian 1.16.2 installed compares the button host copy with the pinned 1.15.1 and passes, instead of exiting 1 with `HOST COPY DRIFTED`.

## Change
1. `visual-harness/obsidian-host-pin.mjs`: a function that finds the pinned asar per D2 (version from `LIFECYCLE_OBSIDIAN.app`), with injectable home/cache/version so jest can test it. Return what was found and where, or the paths looked at. The lifecycle harness computes the same cache dir in `pinnedFiles()` (`obsidian-lifecycle.mjs` about line 10054); same env rules, and share the helper only if that is a small clean edit (that file runs a lot at import, so never import from it).
2. Move the rule comparison (the loop that builds `drift` lines from `partitionButtonRules`) out of `assertHostCopyPinnedToObsidian` in `shoot.mjs` into a pure exported function in `obsidian-host-pin.mjs`, so jest can test it and both comparisons use it. Message texts of the drift lines stay.
3. `assertHostCopyPinnedToObsidian`:
   - in-repo check first, unchanged;
   - compare with the pinned asar: drift is exit 1 `HOST COPY DRIFTED` (D4). Its remedy text must fit the new situation: the pin only moves when someone bumps `obsidian-lifecycle.pin.mjs` (or edits the copy), so say so;
   - no readable pinned asar: `host-copy pin PARTIAL`, naming both places and a command that really fetches it. CI uses `node node_modules/obsidian-launcher/dist/cli.js download app -v <pin> -c <cache>`; run your exact command against a scratch cache to prove it;
   - then, in both cases, if the newest installed Obsidian is newer than the pin and readable, compare it too (rules and tokens) and, on a difference, print a notice (D3): version, the differences, that it does not fail the run, and that the copy is refreshed when the pin moves. Print nothing when it matches. Nothing here may throw or change the exit code, a truncated asar included. The notice must contain neither `SKIPPED` nor `host-copy pin PARTIAL` nor `host-copy pin OK` (strict mode greps for them), and should not contain `HOST COPY DRIFTED` or a `FAIL`.
   - keep the string `host-copy pin OK (` and the OK line's counts; it should name the version and where the asar came from.
4. `findObsidianAsar()` stays the "newest installed" lookup that `fetch-obsidian-app-css.mjs` uses (its behaviour must not change). Its `usable`/`why` floor logic becomes dead once the pin stops using it: remove it if nothing reads it, and fix the comments that describe it. `PINNED_OBSIDIAN` stays as the version the copy was extracted from (1.15.0); do not bump it. Add a jest check that the lifecycle pin is not older than it.
5. Strict mode's PARTIAL message and the comments above it (`shoot.mjs` about 7569 to 7600), and every other comment or doc that now says something false: "newest installed", "installed Obsidian", ">= 1.15.0", "at or above PINNED_OBSIDIAN". Look in `shoot.mjs` (1666 to 1702, 1819 to 1862), `obsidian-host-pin.mjs` header, `obsidian-lifecycle.pin.mjs` ("ON A BUMP"), `obsidian-app-css.pin.mjs`, `fetch-obsidian-app-css.mjs`, `obsidian-light-island.mjs`, `visual-harness/README.md` ("Strict mode" and a short statement of the rule), `CONTRIBUTING.md`, `.repo-docs/*`, `.github/workflows/plugin-ci.yml` (comment only, about line 327; the job's steps stay). Dated history paragraphs stay as they are. Leave `styles-source.css` alone (D5); if a comment there is now wrong, report it.
   Keep the text short and plain; the existing comments in these files are longer than they should be, do not add to that.

## Tests (jest, the child-process pattern of `test/unit/build/obsidianAppCssPin.test.ts`; no network, no real `~/.config`)
Finder: pinned in config dir; only in the cache; both (config wins); config copy unreadable, cache good; neither; only a newer one installed is NOT the pinned; `OBSIDIAN_CACHE` and `XDG_CACHE_HOME` honoured. Comparison: identical, a changed declaration, an added rule, a removed rule, an unclassifiable selector. Break each piece once in the source to see its test go red, restore, and note it.

## Prove it on the real thing
Full `DSE_SHOTS_STRICT=1 npm run shots` on this machine with the ordinary HOME (1.16.2 installed): exit 0, `host-copy pin OK`, the notice, `shots strict: OK`. First show the same command failing on `2ed07425` as the issue says (stop it once `HOST COPY DRIFTED` is out; the shots dir of this worktree is yours). If the pin check can be reached faster (it runs mid-sweep), use a scratch driver, not a new CLI flag.
Then with private HOMEs, at least by a driver that calls the real function: cache only; neither (default run passes with PARTIAL, strict fails); a tampered copy (pinned drift exits 1); a truncated newer asar (exit code and result unchanged).

## Gates for this round
tsc (also `-p e2e`), lint, `lint:review`, jest, build (`main.js` and `styles.css` sha256 must equal the base values), full strict shots, `npm run freeze`, `--check-parts`, parity last. Do NOT run full lifecycle or e2e: a later round does, on the reviewed commit.

Commit(s) on branch `gh349`, subject style `fix(shots): ... (#349)`. Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh349/gh349-r1-implement.md`, with the exact new output lines (OK, notice, PARTIAL, DRIFTED).
