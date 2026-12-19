# gh323 r4 — integrate the lifecycle branch onto the effort branch, four small folds, full gates, push the branch

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger, and the executive summaries + commit tables of `gh323-r2b-shots-freeze-impl.md`,
`gh323-r2c-emoji-font.md` and `gh323-r3-lifecycle-impl.md` (read r3's CI section and r2b/r2c's CI sections in
full: you are joining their workflow edits).

You work in the effort worktree's plugin,
`/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, branch `gh323-ci-gates` (r2b + r2c's
commits on develop `230514d0`; confirm with `git -C <path> log --oneline 230514d0..HEAD` and `git -C <path> status`
clean). `git -C <path> fetch origin`: if `origin/develop` is no longer `230514d0`, report the new sha and its
commits' file list, and do NOT rebase onto it unless it touches a file this branch touches (then STOP and report).

## T1. Integrate r3

r3's five commits are on branch `gh323-lifecycle` in the clone
`/tmp/claude-1000/s/064837149387/scratchpad/gh323-r3-impl/dse` (`8c22205b`, `b88e16e6`, `3105eec1`, `1cb324eb`,
`67e8c212`, oldest first; also on origin inside the throwaway branch `gh323-probe-lifecycle` under one probe-only
commit that you must NOT take). Bring exactly those five onto `gh323-ci-gates` (`git -C <worktree plugin> fetch
<clone path> gh323-lifecycle` then cherry-pick in order). Expected conflicts: `.github/workflows/plugin-ci.yml`
(both sides add jobs; keep every job from both: `test` with r3's `--check-parts` step, `e2e` untouched,
`shots-freeze`, `lifecycle-part`, `lifecycle`) and `visual-harness/README.md` (different sections; keep both).
After integration prove nothing of r3's was lost: `git diff gh323-lifecycle HEAD -- visual-harness/obsidian-lifecycle.mjs
visual-harness/lifecycle-parts.mjs visual-harness/obsidian-lifecycle.pin.mjs test/unit/build/lifecycleParts.test.ts`
must be empty (fetch-head ref is fine), and `git diff 230514d0 HEAD -- .github/workflows/plugin-ci.yml` must
leave the `e2e` job byte-identical.

## T2. Four folds (one commit each)

1. **Cache save from one cell only.** In `lifecycle-part`, the "save the Obsidian cache" steps run only when
   `matrix.part == 1` (r3: on a cold run six cells log "Unable to reserve cache" and leave a "Cache save
   failed." warning annotation each). The other cells still restore. Comment in one line why.
2. **Declare `obsidian-launcher` as a direct devDependency** at exactly the version already installed (it is
   only transitive through `wdio-obsidian-service` today, and the lifecycle harness now imports it). The
   lockfile diff must be minimal: no other package may change version (`git diff -- package-lock.json` — report
   the line counts and confirm by listing changed `"version"` lines).
3. **The host-copy pin really runs in CI.** r1b: `npm run shots`'s host-copy pin prints `PARTIAL` with rc 0 when
   there is no `~/.config/obsidian/obsidian-<v>.asar` at or above 1.15.0 — every runner. In the `shots-freeze`
   job add a step BEFORE shots that fetches the lifecycle-pinned app asar (version read from
   `visual-harness/obsidian-lifecycle.pin.mjs`; app only, about 25 MB:
   `node node_modules/obsidian-launcher/dist/cli.js download app -v <pin> -c <dir>` or the launcher API — check
   the exact CLI spelling in r1a §2) and copies it to `~/.config/obsidian/obsidian-<pin>.asar` on the runner.
   Then make `DSE_SHOTS_STRICT=1` treat `host-copy pin PARTIAL` as a failure too, with a message naming what to
   provide. Local default behaviour is unchanged (non-strict: PARTIAL stays "expected"). Prove locally in both
   directions on a narrowed run with a private HOME: strict + no asar → non-zero naming PARTIAL; strict + the
   1.15.1 asar in `<private HOME>/.config/obsidian/` → `host-copy pin OK (…)` and rc 0 (copy the asar from
   `~/.cache/dse-e2e-obsidian/obsidian-app/obsidian-1.15.1.asar`, which r3's runs populated; read-only). Report
   the exact `host-copy pin OK` line for 1.15.1. If the pin check does NOT pass against 1.15.1 (a real
   `HOST COPY DRIFTED`), STOP this fold, leave PARTIAL allowed in strict, and report the output.
4. **`npm run` names.** `package.json` gains nothing new for lifecycle parts, but make sure these work exactly as
   written, because the docs round will print them: `npm run obsidian-lifecycle` (all 64, default pin),
   `npm run obsidian-lifecycle -- --part=3/7`, `npm run obsidian-lifecycle -- --check-parts`,
   `npm run obsidian-lifecycle -- --obsidian=installed`, `npm run shots`, `npm run freeze`,
   `npm run freeze -- --allow-missing`, and the emoji/app.css priming script r2c added. Report each command's
   one-line result (for the full lifecycle run see T3). No code change expected here; if one is needed, make it.

## T3. Full local battery on the integrated HEAD (state every number)

Through script files with rc files, summary lines read from the logs, in this order:
`npm run tsc` (clean) · `npm run lint` (0 errors, 1 warning) · `npm run lint:review` (0 errors; 42 warnings at
develop — report yours and where any new one is) · `npx jest` (0 failed; expected about r2c's count + r3's 11
tests — report passed/skipped and explain any skip beyond the 1–2 documented ones by test name) ·
lifecycle: all seven `--part=N/7` serial under the host lock (`/home/linuxbrew/.linuxbrew/bin/flock
/tmp/dse-full-gate.lock`), expected 21 / 16 / 9 / 4 / 7 / 4 / 3 ok, 0 failed, about 197 / 320 / 376 / 289 / 373 /
289 / 201 s; a red scenario is rerun ALONE 3 times and reported, never loosened ·
`DSE_SHOTS_STRICT=1 npm run shots` with a private HOME holding the 1.15.1 asar if fold 3 landed (rc 0, 656 PNGs,
button host-leak 165 kinds / 990 comparisons, modal 46 / 276, capture clip 152 + 42; about 700 s — detached +
poll the rc file) · `npm run freeze` (`freeze OK (320/320 …)`) · all 656 hashes equal to r2c's list
`gh323-r2c-shots.sha256` (report identical/different) · `npm run parity` LAST (0 GAPs, 0 undeclared WARNs).
e2e is NOT run locally this round (no product code, no stylesheet changed — prove it: `npm run build-no-check`
on HEAD and on a clean `230514d0` checkout in a scratch `git worktree`/clone give byte-identical `main.js` and
`styles.css`; report the four sha256). CI runs the full e2e on the push below.

## T4. Push the branch (authorized) — no PR

Push `gh323-ci-gates` to origin (`git -C <worktree plugin> push -u origin gh323-ci-gates`; a plain push, the
branch does not exist there yet). Do NOT open a pull request (the owner opens it and writes its text) and do not
comment anywhere. `plugin-ci.yml` only runs on `pull_request` and pushes to `main`/`develop`, so no run starts
from this push; that is expected. Do not delete the probe branches. Report the pushed sha.

## Stop rules

Never edit an existing line of `visual-harness/freeze/baseline.sha256`. No retries, no `continue-on-error`, no
loosened assertion. If a cherry-pick conflict is not the obvious "keep both" kind, stop and report the hunk.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r4-integrate.md` — executive summary
(≤10 lines): final commit list (sha + subject), the two "nothing lost" diffs, each fold's proof, every gate
number, the `main.js`/`styles.css` identity, pushed sha. Then details and artifact paths. Final text: raw facts
+ paths. `Drive-by fixes:` / `Follow-ups:` listed separately.
