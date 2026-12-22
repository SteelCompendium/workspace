# gh331 r2: fix, forced red/green, GitHub probe, gates

## Executive summary
- r4 DONE_WITH_CONCERNS. Heads: submodule `9f30cf0c` (base develop `13b7cb06`), superproject `06f4d4a5` (base main `328b1bdc`); pointer not committed; nothing pushed or landed.
- All gates green on `9f30cf0c`: jest 15764/1 skipped, lifecycle 64/64, e2e 1026/1033 ok, 0 failed, 7 known-bug, 564/564.
- G-S7a ok on installed Obsidian 1.16.2; forced arm (b) 2/2 green on the final head.
- r2 evidence still stands for the cause and fix: forced 5/5 red to 5/5 green; GitHub run 51099428925 46/46 jobs green.
- CONCERN: develop moved again to `0cbf6d4a` (#332 landed; main `c985e5bb`). Not chased. Trial merge: doc conflicts in 5 files, harness merges clean; remaining flake count becomes one (#254).
- The sections below up to "r4" describe r2's now-superseded shas.

## 2. The change
- Commit `7ad2816a` on `gh331-gs7a` (base develop `5eca7d82`, origin/develop unchanged at fetch): 5 lines in `visual-harness/obsidian-lifecycle.mjs`.

## 4. GitHub probe
- Branch `gh331-probe-fix-1` (pushed once): head `597fb22c` = `70495987` (revert of `26f9e1fa`) on `7ad2816a`, plus the probe commit. Run id `51099428925`.
- The run list shows the workflow name "gh331 probe (G-S7a diag)" (GitHub keeps the name registered for that file path by r1); headSha is the probe commit.
- YAML validated with js-yaml before the push.

## 3. Forced red/green, local (`--only=G-S7a`, one `npm run build-no-check`, GPU process SIGSTOPped until N ms after spawn)
Instrumented copies: `visual-harness/obsidian-lifecycle.gh331r2dev.mjs` (develop `5eca7d82` + hold) and `obsidian-lifecycle.gh331r2.mjs` (the fix + hold), differing only by the 5 fix lines; both deleted after, never committed.
- (a) develop, hold 7000: 5/5 red `G-S7a FAIL: no Increase button on counter #1` (rc 1).
- (b) fix, hold 7000: 5/5 green `done: 1/1 ok` (rc 0).
- (c) fix, hold 60000: `OBSIDIAN-LIFECYCLE environment: Error: timed out waiting for the window's first animation frame`, rc 2, n=1; no scenario line; the stopped GPU pid was gone afterwards.
- Logs: `/tmp/claude-1000/s/064837149387/scratchpad/gh331-r2/arm-{a-dev-7000,b-fix-7000,c-fix-60000}/`; hold diffs `inject-dev.diff`, `inject-fix.diff` there. Machine load 24 to 36 during the arms.
- r1 timelines re-read for the 3900 ms threshold: cold click at 3742 to 3891 ms after plugin load (median 3767, n=80); the 17 reds had first frame 3971 to 7470 ms after plugin load, greens at most 3733.

### Probe result (run 51099428925, attempt 1: conclusion success, 46/46 jobs)
- Part 1, 40 cold VMs: G-S7a ok 40/40, FAIL 0; every cell `done: 21/21 ok, 0 failed`.
- `GH331-FIRST-FRAME waited` in part 1: min 2 ms, median 2152 ms, max 7686 ms. Above 3900 ms: 12 of 40 cells (approximately the cells the old harness would have turned red; r1 click offset 3742 to 3891 ms, so the cell at 3896 is borderline).
- Parts 2 to 7, once each: 16/16, 9/9, 4/4, 7/7, 4/4, 3/3, 0 failed (waits 2605, 84, 4624, 3738, 16, 84 ms). No red scenario anywhere in the run.
- Caveat: the Obsidian download cache was 'not found' in all 46 jobs, so each downloaded Obsidian before launch (develop's lifecycle jobs would normally restore it).
- Artifacts (14 days) and the table: `/tmp/claude-1000/s/064837149387/scratchpad/gh331-r2/probe-51099428925/`, `/tmp/claude-1000/s/064837149387/scratchpad/gh331-r2/probe-table.txt`.

```
part-1 cells (cell, waited ms, G-S7a, done, cache)
1 2922 ok 21/21 ok, 0 failed miss
2 85 ok 21/21 ok, 0 failed miss
3 84 ok 21/21 ok, 0 failed miss
4 82 ok 21/21 ok, 0 failed miss
5 84 ok 21/21 ok, 0 failed miss
6 168 ok 21/21 ok, 0 failed miss
7 2036 ok 21/21 ok, 0 failed miss
8 6298 ok 21/21 ok, 0 failed miss
9 246 ok 21/21 ok, 0 failed miss
10 1873 ok 21/21 ok, 0 failed miss
11 3896 ok 21/21 ok, 0 failed miss
12 4054 ok 21/21 ok, 0 failed miss
13 5624 ok 21/21 ok, 0 failed miss
14 3576 ok 21/21 ok, 0 failed miss
15 3977 ok 21/21 ok, 0 failed miss
16 4054 ok 21/21 ok, 0 failed miss
17 85 ok 21/21 ok, 0 failed miss
18 485 ok 21/21 ok, 0 failed miss
19 83 ok 21/21 ok, 0 failed miss
20 92 ok 21/21 ok, 0 failed miss
21 3400 ok 21/21 ok, 0 failed miss
22 2604 ok 21/21 ok, 0 failed miss
23 5079 ok 21/21 ok, 0 failed miss
24 737 ok 21/21 ok, 0 failed miss
25 7686 ok 21/21 ok, 0 failed miss
26 814 ok 21/21 ok, 0 failed miss
27 246 ok 21/21 ok, 0 failed miss
28 6037 ok 21/21 ok, 0 failed miss
29 2847 ok 21/21 ok, 0 failed miss
30 5457 ok 21/21 ok, 0 failed miss
31 2 ok 21/21 ok, 0 failed miss
32 6110 ok 21/21 ok, 0 failed miss
33 88 ok 21/21 ok, 0 failed miss
34 13 ok 21/21 ok, 0 failed miss
35 3165 ok 21/21 ok, 0 failed miss
36 4952 ok 21/21 ok, 0 failed miss
37 5801 ok 21/21 ok, 0 failed miss
38 406 ok 21/21 ok, 0 failed miss
39 2268 ok 21/21 ok, 0 failed miss
40 4 ok 21/21 ok, 0 failed miss
rest
gh331-fix-part2-1 2605 16/16 ok, 0 failed miss
gh331-fix-part3-1 84 9/9 ok, 0 failed miss
gh331-fix-part4-1 4624 4/4 ok, 0 failed miss
gh331-fix-part5-1 3738 7/7 ok, 0 failed miss
gh331-fix-part6-1 16 4/4 ok, 0 failed miss
gh331-fix-part7-1 84 3/3 ok, 0 failed miss
part1 n 40 G-S7a ok 40 FAIL 0 21/21 cells 40
waited min/median/max 2 2152.0 7686 >3900: 12
waited sorted [2, 4, 13, 82, 83, 84, 84, 85, 85, 88, 92, 168, 246, 246, 406, 485, 737, 814, 1873, 2036, 2268, 2604, 2847, 2922, 3165, 3400, 3576, 3896, 3977, 4054, 4054, 4952, 5079, 5457, 5624, 5801, 6037, 6110, 6298, 7686]
all 46 >3900: 13 rest waits [2605, 84, 4624, 3738, 16, 84]
reds []
```

## 5. Docs
- Submodule docs commit `94f80672` (visual-harness/README.md: #331 words + one bullet; .repo-docs/troubleshooting.md and ci-cd.md: #331 words). plugin-ci.yml's held-jobs comment also names G-S7a #331 and was left alone (brief: do not touch).
- Superproject docs commit `edb2e315` (dse-verify SKILL.md, HANDOFF.md), `<LANDED_SHA>` placeholders left; submodule pointer not committed.

## 6. Gates on `94f80672` (logs `/tmp/claude-1000/s/064837149387/scratchpad/gh331-r2/gates/`, each with head, load, rc)
- tsc rc 0. lint 0 errors / 1 warning. lint:review 0 errors / 42 warnings. `--check-parts` ok (7 parts, 64 scenarios).
- jest: first run 15681 passed / 2 skipped, because this worktree had no cached `visual-harness/dist/obsidian-app.css` (printTwinDeltaAllowedSet skips itself); after `npm run host-css` (gitignored file): 15682 passed / 1 skipped, 341 suites passed / 1 skipped. Load at the first static gates was 38 falling to 15.
- lifecycle, one call per part under `flock /tmp/dse-full-gate.lock`, pinned 1.15.1: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 3/3 ok, 0 failed, all rc 0 (= 64/64); lock-acquired to end 179 / 302 / 376 / 289 / 376 / 289 / 205 s; 1-min load 1.2 to 15.0 at the starts.
- e2e full under the lock: rc 0, `1022/1030 ok, 0 failed, 8 known-bug, coverage: 564/564 pairs`, 109/109 spec files, 8 min 36 s.
- Shots, freeze, parity not run (no style, fixture or src change).

## Left behind
- Branches: `gh331-gs7a` (local, not pushed); `gh331-probe-fix-1` on origin (`597fb22c`) and `gh331-probe-diag-1` (r1's) still there, for the owner to delete.
- Vault temp dirs with arm (a) FAIL screenshots: `/tmp/dse-obsidian-lifecycle-{CNwkCJ,BCMbIr,qat6C3,tb7T7e,3TP7RY}`.
- Both scratch harness copies deleted; no process of mine still running in the worktree.

## Follow-ups
- `plugin-ci.yml`'s held-jobs comment on develop still lists `G-S7a #331` among the flaky scenarios (not touched, per brief).

## r4 (fix round after review)
- Step 1: submodule rebased on develop `13b7cb06`. One conflict (`visual-harness/README.md`), resolved: `G-S7a` (#331) and `G-S115` (#237) fixed, two remain (#254, #332). Counts also updated in `.repo-docs/troubleshooting.md` (rows, a "two remain" line, the Fix sentence) and `.repo-docs/ci-cd.md`. `plugin-ci.yml` untouched.
- Step 2: superproject rebased on main `328b1bdc` (no textual conflict); submodule checkout kept, pointer not committed.
- Step 3 (MEDIUM-2): dse-verify SKILL.md (table row and CI bullet) and HANDOFF.md (#323 "Why held" line, #237 "Still open" line) now count two; only #254 is "prescribed, unproven"; #331 has its own sentence. `<LANDED_SHA>` kept. Amended into the superproject commit `06f4d4a5`.
- Step 4 (LOW-3): comment now says "up to 7.7 s after the plugin had loaded, measured on GitHub runners", rewrapped, folded into the fix commit. Submodule head `9f30cf0c` (fix `f29cae4b`, docs `9f30cf0c`). No code change.
- Step 5 (LOW-1): `--obsidian=installed --only=G-S7a` on `9f30cf0c`: Obsidian 1.16.2 (`/usr/bin/obsidian`, asar newest of 1.15.1, 1.16.2), `G-S7a ok`, 1/1. Forced arm (b), GPU hold 7000, n=2: 2/2 green (`arm-r4-b-fix-7000/`); scratch harness copy deleted.
- Step 6, gates on `9f30cf0c` (logs `/tmp/claude-1000/s/064837149387/scratchpad/gh331-r2/gates/r4-*.log` and `.rc`):
  - tsc rc 0; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; `--check-parts` ok (7 parts, 64 scenarios).
  - jest: 15764 passed / 1 skipped (15765), 344 suites passed / 1 skipped; ran 453 s with 1-min load rising to 46.
  - lifecycle, one call per part under `flock /tmp/dse-full-gate.lock`, pin 1.15.1: 21/21, 16/16, 9/9, 4/4, 7/7, 4/4, 3/3, 0 failed, all rc 0 = 64/64; lock to end 189 / 304 / 376 / 289 / 377 / 289 / 201 s; 1-min load at lock 44.7 (part 1), 1.3 to 6.5 (others).
  - e2e under the lock: rc 0, `1026/1033 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`, 109/109 spec files, 10 min 28 s.
  - shots, freeze, parity not run (no style, fixture or src change).
- Diff `13b7cb06..9f30cf0c --stat`: `.repo-docs/ci-cd.md` 4, `.repo-docs/troubleshooting.md` 9, `visual-harness/README.md` 3, `visual-harness/obsidian-lifecycle.mjs` 6 (4 files, +15 / -7). Superproject `328b1bdc..06f4d4a5`: dse-verify SKILL.md, HANDOFF.md (+11 / -8).

### develop moved during the battery (not rebased)
- submodule `13b7cb06..0cbf6d4a` (7.0.4 release + #332): `.repo-docs/architecture.md`, `.repo-docs/ci-cd.md`, `.repo-docs/troubleshooting.md`, `CHANGELOG.md`, `manifest.json`, `package-lock.json`, `package.json`, `src/framework/host/adoptView.ts`, `styles-source.css`, `test/dom/framework/chrome.test.ts`, `test/dom/framework/view-adoption.test.ts`, `versions.json`, `visual-harness/README.md`, `visual-harness/obsidian-lifecycle.mjs`. `src/` and `styles-source.css` changed, so this battery does not cover the merged tree.
- superproject main `328b1bdc..c985e5bb`: dse-verify SKILL.md, CHANGELOG.md, HANDOFF.md, gh332 and release-7.0.4 ledgers, `docs/working-preferences.md`, the dse pointer.
- Read-only trial merge: conflicts in `visual-harness/README.md`, `.repo-docs/troubleshooting.md`, `.repo-docs/ci-cd.md`, dse-verify `SKILL.md`, `HANDOFF.md`; `obsidian-lifecycle.mjs` merges without conflict (`trial-sub.txt`, `trial-super.txt` beside the gate logs' folder).
- `.claude/orchestrate/PROJECT.md:83` still lists the four scenarios as the history of why lifecycle was held (accurate as history, no "since fixed" note); left alone.
