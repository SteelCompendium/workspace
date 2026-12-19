# SC-719 round 4 implementation report

## Executive summary

- Status DONE. Submodule head `230514d0` (on develop `060eff11`, unchanged). Superproject head `6b9f205a` (pin commit last). Nothing pushed, no tag, no tracker call.
- Part A: all six folded findings done in one submodule commit (LOW-1, LOW-2, INFO-1, INFO-3, INFO-4, INFO-5); `main.js` is byte-identical to round 2 (sha `a1ded33f…b3af`, only a comment changed in `src/`).
- Part B: workspace docs in the worktree superproject (dse-verify SKILL lines 35, 509, 512 and a new CURRENT block; CHANGELOG; HANDOFF entry; ledger preserved). The superproject fast-forwarded to `c82c9903` cleanly; the submodule checkout did not move.
- Gates at `230514d0`: tsc RC 0; lint 0 errors / 1 warning; `lint:review` 0 errors / 42 warnings; jest **15587 passed / 2 skipped** (no tests added this round, delta 0 from round 2).
- Lifecycle 1.16.1: **64/64 ok, 0 failed** (21 + 16 + 9 + 4 + 7 + 4 + 3; 183 / 324 / 403 / 294 / 391 / 292 / 203 s). Part 7 pinned 1.15.1: **3/3 ok** (202 s, log shows 1.15.1).
- INFO-4 check: fake HOME with a file named `obsidian-1.16.10.asar` that holds 1.15.1, pinned: exit 2 before any scenario, `DSE_LIFECYCLE_ASAR=1.16.10 launched Obsidian 1.15.1: the pinned file does not hold the version it is named for`.
- Full e2e: `OBSIDIAN-E2E done: 1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs`, RC 0, 496 s, loadavg 0.21 at start (one run, clean).

## Commits

Submodule (`/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements`), on top of round 2's `b53ea027`:

- `230514d0` fix(hover): reword the converted-line-endings comment; test(lifecycle): exact old-slice heads, end-anchored semver, fail when the pinned asar runs another version (#287). Touches `ReadingModeBlockHost.ts` (comment only), `visual-harness/obsidian-lifecycle.mjs`, `visual-harness/README.md`, `CHANGELOG.md`.

Superproject (`/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover`, fast-forwarded to `c82c9903` first; head `6b9f205a`):

- `02230b6e` docs(dse-verify): SC-719 / #287 - both hover slices, as-is-first rule, lifecycle 64/64, DSE_LIFECYCLE_ASAR, new CURRENT numbers
- `a655e998` docs: changelog - mixed-ending heading hover fixed on Obsidian 1.16, lifecycle gate 64/64 again (SC-719 / #287)
- `1760b77b` docs: handoff entry for SC-719 / #287 (land-ready, not landed)
- `ae8b4d3a` docs: preserve the SC-719 / #287 ledger (decisions, briefs, reports, evidence) (the copy of this report in the ledger was taken before the superproject shas were known: this section is only in the workspace copy)
- `6b9f205a` chore: bump draw-steel-elements to 230514d0 (SC-719 / #287: mixed-ending heading hover fix, G-S112 version-exact)

Ledger files skipped for size: none (all six evidence files are under 25 KB).

## Part A, per finding

- **LOW-1** (`ReadingModeBlockHost.ts`): the comment now says the CRLF snapshot only confirms which block the card was drawn from (read as it is, it lines up with the redrawn LF part and is mapped line for line onto the note as it is now); the write is spliced into the note as `Vault.process` reads it, so the conversion and outside edits are kept; saved, not refused (refused before SC-719 until reopening); LF to CRLF while open is unchanged: saved on 1.16, refused on 1.15. Comment only: `main.js` sha unchanged.
- **LOW-2** (`CHANGELOG.md`, plugin): trigger is now "a heading line with a Windows (CRLF) line ending and, under it, an empty line with a Unix (LF) line ending"; "every line outside the counter keeps its own line ending"; added one sentence that a Windows-ending note converted to Unix endings while its heading preview is open now saves too (it showed the same notice until the preview was reopened).
- **INFO-1**: `HEADS` below 1.16.0 is exact: (a)-(f) `"\n\r\n"`, (g) `"\n``"`, (h) `"\n\n`"`; the check is `head !== headOld` and the message names version, expected head and actual head. Unchanged on the 1.16 side.
- **INFO-3**: harness header comment, the `HEADS` comment and the README say "measured on 1.15.1 and 1.16.1; the 1.16.0 boundary is assumed, not measured".
- **INFO-4**: after the version read, `if (pinned !== undefined && version !== pinned) envFail(...)` (exit 2, before any scenario). README says so. Demonstrated (`lc-pin-mismatch.log`, RC 2).
- **INFO-5**: `semverParts` is now `^(\d+)\.(\d+)\.(\d+)$`; a string that is not `x.y.z` throws naming the text. Effect: a running version such as `1.16.1-beta` fails G-S112's check with that message instead of comparing equal to `1.16.1`.
- INFO-6 and the rate-limit follow-up: not touched, as ruled.

## Part B, per file (worktree superproject only)

- `.claude/skills/dse-verify/SKILL.md`:
  - line 35 (lifecycle row): 64/64 again since SC-719 / #287 (read 63/64 on 1.16.1 from 2026-12-09); which asar it launches (semver newest, or `DSE_LIFECYCLE_ASAR`, exit 2 cases); the `asar:` / `start:` lines; run part 7 pinned to 1.15.1 when `cardLinkLine`, the SC-619 branch or G-S112 change; G-S112 has 8 cells; part 7 202-203 s on both versions.
  - line 509: both measured slices (84 / 83 characters, `lineStart` 2 / 1, the app.js expressions), the as-is-first rule and why the readings cannot both line up, the mixed note on both slices (`"\n\n```…"` / `"\n```…"`), the residual gone (fresh file text; LF to CRLF saves on 1.16.1, refused on 1.15.1), the jest suite (describe.each over both slices; 25 per slice, 50 in all, composition listed).
  - line 512: the 1.15.1 and 1.16.1 shapes, and "a CRLF heading-hover jest model must run on both slice models" naming `SLICES` and `hoverPart`.
  - new `**CURRENT — … @ 230514d0**` block dated 2026-12-19 (SC-719 / #287), the previous one demoted to `**PREVIOUS …**`; numbers below; says shots, freeze and parity carry and why; names `6f067850` (#317) and `060eff11` as the steps from `fc741146`.
- `CHANGELOG.md` (workspace): one bullet under `## Unreleased` (consequence first, the #287 / SC-719 reference, lifecycle 64/64 again, `DSE_LIFECYCLE_ASAR`).
- `docs/handoffs/HANDOFF.md`: one dated 2026-12-19 entry placed above the 2026-11-22 entry (the file keeps its newest dated sections near the top, after the standing-order banners).
- Ledger: copied into `docs/superpowers/dse-overhaul/build-ledgers/sc719-gs112-crlf-hover/` (list below).

## Part C: gates on `230514d0`

| Gate | Result | RC | Wall | loadavg at start | Log |
|---|---|---|---|---|---|
| `npm run tsc` | clean | 0 | | | `gate-tsc.log` |
| `npm run lint` | 0 errors, 1 warning | 0 | | | `gate-lint.log` |
| `npm run lint:review` | 0 errors, 42 warnings | 0 | | | `gate-lint-review.log` |
| `npx jest` | 15587 passed / 2 skipped (337 suites passed + 1 skipped) | 0 | | | `gate-jest.log` |
| `npm run build-no-check` | `main.js` sha256 `a1ded33f…b3af` (same as round 2) | 0 | | | `build.log` |
| lifecycle part 1 (21) | 21/21 ok | 0 | 183 s | 7.24 | `lc-part1.log` |
| part 2 (16) | 16/16 ok | 0 | 324 s | 0.55 | `lc-part2.log` |
| part 3 (9) | 9/9 ok | 0 | 403 s | 0.54 | `lc-part3.log` |
| part 4 (4) | 4/4 ok | 0 | 294 s | 0.46 | `lc-part4.log` |
| part 5 (7) | 7/7 ok (G-S59 passed) | 0 | 391 s | 0.43 | `lc-part5.log` |
| part 6 (4: G-S92,G-S96,G-S97,G-S99) | 4/4 ok | 0 | 292 s | 0.39 | `lc-part6.log` |
| part 7 (3) | 3/3 ok | 0 | 203 s | 0.53 | `lc-part7.log` |
| part 7 pinned `DSE_LIFECYCLE_ASAR=1.15.1` | 3/3 ok, `start: obsidian 1.15.1` | 0 | 202 s | 0.26 | `lc-part7-115.log` |
| INFO-4 mismatch demo | exit 2, message above | 2 | | | `lc-pin-mismatch.log` |
| full `npm run e2e` | `1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs` | 0 | 496 s | 0.21 | `e2e-full-1.log` |

The seven `--only` lists hold 64 ids, 64 distinct, and the seven logs show 21 + 16 + 9 + 4 + 7 + 4 + 3 = 64 `ok (` lines. The first-line `loadavg start:` of each lifecycle log holds the exact reading; part 1's 7.24 was the tail of my own jest / build / mismatch runs, the rest were under 1. NOT run (carry): shots, freeze, parity.

## Drive-by fixes

None.

## Follow-ups

1. The lifecycle harness accepts only `obsidian-<x.y.z>.asar` names now (a stray file such as `obsidian-1.16.1.asar.bak` was already excluded by the old regex and still is; an `obsidian-1.16.1-beta.asar` is ignored, not an error). No change needed; noted because it is a behaviour difference from the round-2 wording "installed asars".
2. `/tmp/dse-obsidian-lifecycle-a4UMLL` (empty, 11:22, not mine) and about 60 older `/tmp/dse-obsidian-lifecycle-*` dirs belong to other efforts; I left them.

## Evidence (all under `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r4-implement/`)

`gate-tsc.log`, `gate-lint.log`, `gate-lint-review.log`, `gate-jest.log`, `build.log`, `lc-part1.log` … `lc-part7.log`, `lc-part7-115.log`, `lc-pin-mismatch.log`, `e2e-full-1.log`, the generating scripts (`*.sh`, `edit*.py`), and `fakehome/` (the mislabelled asar used for the INFO-4 demo).
