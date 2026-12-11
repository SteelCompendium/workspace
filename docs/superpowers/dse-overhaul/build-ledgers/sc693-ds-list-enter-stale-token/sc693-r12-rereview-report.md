# SC-693 r12 scoped re-review and landing e2e (plugin `d767e92a` on `1c7e9c73`, superproject `4a711106`)

**Executive summary**
- VERDICT: **LAND-READY on the code**. The landing e2e gate is **not yet met by a single full run**, for host-load reasons only. No product finding.
- Counts: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0 · INFO 1.
- My r10 LOW-1 fix is in as measured (`schemaSuggest.ts:161`). Real-Obsidian nested probe on head, LP and Source, 59 cases, 0 page errors:
  - A second Enter at 0/10/30/45/80 ms behind the pick, a held Enter, a creature two lists deep, the nested enum: no list in any of them.
  - A typed `n` still opens `name`, and a nested `squad_role: ` still opens its value list.
  - Every case matches the r10 candidate-fix build.
- Tests that fail without the fix:
  - AUTH-K25/K26: `0/2 ok` on the `19add5b9` src (the nested list is on screen).
  - The new jsdom hero-entry test: 1 failed / 98 passed on the `19add5b9` src.
  - The S22/S23 new-line tolerance still fails on the `545a4804` src (`0/2 ok`: the `ds-hr` block plus a stray `zzzq`).
- Rebase: the range-diff `545a4804..b4c63989` against `1c7e9c73..d767e92a` is 12/12 `=`. SC-694 touches nothing in authoring: `src/data`, the sync tests and docs only.
- Gates: tsc + `tsc -p e2e` clean, lint clean · jest `test/dom/authoring` 1199/1199 · `styles.css` sha256 `50436d6b…7e98` on both the head and a clean `1c7e9c73` build.
- Full e2e, 2 runs on head:
  - Run 1, loadavg 17-21: `854/991 ok, 128 failed, 9 known-bug, 487/540`. All 128 failures are "did not run" (Obsidian session set-up timed out).
  - Run 2, a fresh worktree started at loadavg 1.8 when the host was quiet; other worktrees' e2e runs then pushed it to 36-50: `959/991 ok, 13 failed, 19 known-bug, 534/540`.
  - Run 2's 13 failures re-run alone (`--only`, loadavg 20): `13/13 ok`.
  - Together: 972 ok, 0 failed when re-run alone, 19 known-bug. That is the expected 972/991.

## Findings
- **INFO-1, the landing gate needs one clean full run in a quiet window.** Neither of my two full runs got through without load failures, and nothing I measured points at SC-693.
  - Run 2's failures:
    - AUTH-C12: the compendium search snapshot Shift-click inserted nothing. The branch does not touch the compendium search.
    - INIT-W09 and INIT-W10: "one Notice" received 0. This is the known load flake noted at SC-654 and SC-656.
    - SYNC-M01..M09 and M28: "did not run", because Obsidian's session set-up timed out.
  - All 13 pass alone.
  - Run 2 overlapped e2e runs from the `sc710`, `sc419`, `sc653` and `sc691` worktrees.
  - I stopped at two full runs, as you asked.
  - Suggestion: run one full e2e when no other e2e is running, checked with `pgrep -af "wdio.js run"`.

## Checked
- **The delta `19add5b9..b4c63989`:**
  - Fix: one line in `src/authoring/schemaSuggest.ts:161`: `if (leftover === 'early' && query === '') return null;` after `const query = nestedKey![3];`.
  - jsdom: `schemaSuggestMatrix.test.ts` +1 test (hero entry; mocked clock at 1000 → 1100 → 1200 ms; a typed `n` gives query `n`).
  - e2e: AUTH-K25 and K26 in `schema-suggest.e2e.ts`.
  - `ds-suggest-stale.e2e.ts` `noMatch`: accepts the token as typed, or the token plus exactly one new line (cursor 3:0). A written block or lost text still fails.
- **The 4 scratch worktrees** that existed before the usage-limit stop were removed. The second full run used a new worktree, `fullwt-r12b`. Run 1's interrupted log was kept and renamed `g-e2e-full-run1-envfail.log`.

## Artifacts
All under `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r12-rereview/`:
- Probe: `zz-r10probe.e2e.ts`, `probe.sh`, `logs/probe-head1.jsonl`, `logs/probe-head1.log`.
- Tests against older code: `logs/e2e-K25K26-pre.log`, `logs/e2e-S22S23-base.log`, `logs/jest-schema-pre.log`.
- Gates: `logs/g-tsc.log`, `logs/g-tsc-e2e.log`, `logs/g-lint.log`, `logs/g-tsc-lint.rc`, `logs/jest-authoring.log`, `logs/build-headwt.log`, `logs/build-cleanbase.log`, `logs/styles-sha.txt`.
- Full e2e: `logs/loadavg-before-full.txt`, `logs/g-e2e-full-run1-envfail.log`, `logs/loadavg-before-full-run2.txt`, `logs/g-e2e-full-run2.log`, `logs/e2e-rerun-13.log`.
- Working-tree record: `logs/status-before.txt`, `logs/status-after.txt`.
