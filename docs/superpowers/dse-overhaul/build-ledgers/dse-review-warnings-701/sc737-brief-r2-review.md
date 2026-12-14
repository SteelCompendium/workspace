# SC-737 r2 — independent review brief

## 1. Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-review-warnings-701/decisions.md`
  (ledger: owner trace, decisions D1–D6), `scott-report-2026-12-14.md` (Obsidian's review output) and
  `sc737-r1-impl-report.md` (what the implementer did) in the same dir.
- Worktree: `/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701`. Plugin repo:
  `/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701/draw-steel-elements`, branch
  `dse-review-warnings-701`. Review range: `1c7300bd..530cd7b5`. Superproject worktree: `21936894` (CHANGELOG). Do NOT commit to the branch — you review.
- `git -C <absolute path>` for every git command; never `cd X; git …`.
- The main checkout's dse dirt (`demo-vault/Welcome.md`, `demo-vault/.obsidian/appearance.json`, untracked
  `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault — expected, ignore it.
- **You never call the tracker (Linear).**

## 2. Task — execute and probe, don't just read

1. **D1 (gray-matter out of the bundle).** Independently prove no DSE runtime path can reach the SDK's markdown
   readers (trace every runtime SDK import in `src/` + `main.ts`). Build `main.js` yourself and count
   `require("fs")`, `require("node:fs")`, `eval(`, `new Function`, `esprima`, `gray-matter`. Diff the bundle's
   `require(` externals against a clean `1c7300bd` build: only `fs` may disappear. Break the guard on purpose (a
   throwaway local edit, reverted) to show the build fails. Check the dev/watch build path. Judge whether the stub
   could read to a human reviewer as gaming a scanner (SC-736 F2 precedent) or as honest dead-code removal.
2. **D2.** `npm ls fast-uri` and `npm audit` on the branch; the lockfile diff touches only what it should.
3. **D3 was dropped** (ledger: the 12 duplicate pairs are deliberate `color-mix` fallbacks). Confirm
   `styles.css` is byte-identical to a clean `1c7300bd` build, and run shots 656, freeze 280/280, parity 0/0/24 anyway
   (main.js changed).
4. **D6.** Version 7.0.2 consistent across `manifest.json`, `package.json`, `package-lock.json`, `versions.json`;
   CHANGELOG entries accurate, plain, and match the 7.0.1 pattern. No tag, no release, nothing pushed.
5. **Full landing gates on the final sha** (adapter: lifecycle and e2e are required to land every dse change; main.js
   changed): full `npm run obsidian-lifecycle` (expected 63/64, the only failure G-S112 = SC-719) and full
   `npm run e2e` (expected `OBSIDIAN-E2E done: 1008/1024 ok, 0 failed, 16 known-bug, coverage: 560/560 pairs`).
   Plus tsc, lint, `lint:review` (0 errors / 41 warnings), jest (15477 passed / 1 skipped after a shots run, plus the 4 added guard tests = 15481 / 1). Follow the `dse-verify` skill
   (`/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`) for command shapes, the lifecycle
   `--only` parts, and the e2e gate lock.

Findings by severity (BLOCKER / HIGH / MEDIUM / LOW / INFO) with file:line, failure scenario, prescribed fix.

## 3. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-review-warnings-701/sc737-r2-review-report.md`,
opening with a ≤10-line executive summary (verdict LAND-READY / NOT LAND-READY, the sha reviewed, gate numbers).

## 4. Return contract

Final text goes to the ticket-owner, not a human: verdict, sha reviewed, finding counts by severity, measured gate
numbers, main.js / styles.css sha256 of your build, and the path of every evidence artifact. No prose.

## 5. Footguns

- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents — stale logs from other branches will match. Read the
  process's own output or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600 s stream watchdog kills silent agents.
- Each gate is ONE blocking foreground call; no `run_in_background`, no Monitor. Split lifecycle into the skill's
  `--only` parts to fit the 10-minute tool timeout.
- Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/dse-review-warnings-701/draw-steel-elements -- bash <script-file>`.
  Never `cd` inside a compound command. Devbox eats `$?`/`$PIPESTATUS` and `| tail` eats failures: run gates from
  script files that record exit codes to files; read each gate's summary line.
- Scratch: private subfolder
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc737-r2-review/`,
  uniquely named scripts/logs, written with the Write tool. A clean `1c7300bd` comparison build goes in a
  `git worktree add` / `git clone` at an absolute path inside that folder. No `rm` with a variable or glob target;
  never `rm -rf` under `.superpowers/` or a shared `/tmp` glob (e.g. `/tmp/dse-obsidian-lifecycle-*`).
- Never `pkill`/`killall` by pattern; kill only a PID whose command line or `/proc/<pid>/cwd` is inside your worktree.
- You cannot `SendMessage` me; `to: 'main'` reaches the dispatcher. Need input → end with STATUS: NEEDS_CONTEXT and
  the question. Any message you send anyway starts with `SC-737:`.
