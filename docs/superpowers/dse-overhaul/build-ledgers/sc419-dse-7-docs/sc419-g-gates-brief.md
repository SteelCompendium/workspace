# SC-419 G brief — gate round: shots/freeze/parity, e2e, G-S97 diagnosis

You are the gate worker for SC-419 (DSE 7.0.0 docs). Your final text goes to the SC-419
ticket-owner. **Do not edit docs or harness files** — two reviewers are reading the branch at
the same time. You run gates and diagnose; you change nothing committed (except as §3 allows).

## 0. Context
- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/decisions.md`
  (round log at the bottom). R3 report exec summary: `.../sc419-r3-report.md`.
- `dse-verify` skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`
  — battery order, exact command shapes, freeze/parity rules, Xvfb/CDP ownership. Read it.
- Worktree (dse): `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements`,
  branch `sc419-dse-7-docs`, head `d5901ce8`, on develop `1c7e9c73`. `git -C … fetch origin`
  first; if `origin/develop` moved past `1c7e9c73`, do NOT rebase — report it.
- **Workers never call the tracker.**
- Main checkout dse dirt (Scott's demo vault) is expected; leave it alone.

## 1. Expected numbers at develop 1c7e9c73 (dispatcher's)
shots **636**, freeze **280/280**, parity **0 / 0 / 24**; lifecycle **63/64** with G-S112
failing on clean develop too (SC-719, not ours); e2e
`OBSIDIAN-E2E done: 951/970 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs`.

## 2. Tasks
1. **Shots, freeze, parity** on the branch. The branch changes `visual-harness/entry.ts`: when
   a shot's `width` param is above 760 it lifts `#mount`'s 760px max-width cap. Any frozen
   shot with width > 760 would move. Expected: shots 636, freeze 280/280 OK, parity 0/0/24.
   If freeze FAILS, list each failing shot id and its width param, stop, and report — do not
   touch the baseline (it is shared and machine-local).
2. **e2e, full.** The last attempt failed only on infrastructure (Obsidian download/setup
   timeouts, `UND_ERR_HEADERS_TIMEOUT`) with host load 15–29 on 12 cores from other worktrees'
   runs. Before starting, check load (`cat /proc/loadavg`) and Obsidian renderer count
   (`pgrep -c -f "obsidian.*--type=renderer"`); if load > 10, poll every 60s (a blocking
   foreground loop with a hard cap, e.g. up to 9 minutes per call, repeated) until it drops
   or 45 minutes pass, then run anyway with fewer shards (dse-verify says how). Report load at
   start. Target line: `OBSIDIAN-E2E done: 951/970 ok, 0 failed, 19 known-bug, coverage: 540/540 pairs`.
   An infra failure is not a pass: rerun the failing specs alone (dse-verify shows how) until
   each has a clean result, and report which ones needed it.
3. **G-S97 diagnosis.** R3 saw lifecycle G-S97 fail on the branch three times after a
   `docs-shots` run in the same worktree; it passed with the git-ignored
   `demo-vault/DS Compendium` and `demo-vault/Harness` folders moved aside, and passed on a
   fresh develop worktree (which had never run docs-shots). Question: is this caused by THIS
   branch's harness changes, or does develop do the same after docs-shots?
   - Make a fresh develop worktree in your scratch (`git -C <dse> worktree add <scratch>/dev-wt origin/develop`,
     absolute path; `npm ci` there, or symlink node_modules by absolute path if package files
     match), run `npm run docs-shots` there, then lifecycle G-S97 alone (dse-verify shows how
     to run one id). Record pass/fail.
   - On the branch worktree: run lifecycle G-S97 alone now (folders present). Record.
   - If develop ALSO fails after docs-shots: pre-existing, not ours — say so, with the failure
     message. If only the branch fails: find what differs (diff the two
     `demo-vault/DS Compendium` / `Harness` trees; read G-S97's test in
     `visual-harness/obsidian-lifecycle.mjs`) and name the cause with file:line. Don't fix it.
   - Remove your develop worktree with `git worktree remove` when done.
4. Then run the full lifecycle (all parts) once on the branch; report per-part counts.

## 3. Footguns
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-g-<random>/`,
  unique script/log names.
- `git -C <abs path>` always. `devbox run -c <abs dir> -- bash <script file>` for gates;
  devbox eats `$?` — record exit codes from inside the script file; read each gate's summary
  line; never pipe a gate into `tail`.
- One blocking foreground call per gate; split lifecycle parts / e2e shards to fit the
  10-minute tool timeout. If something must run in the background, poll its own log or exit
  file yourself — never wait for a notification (it never comes). No Monitor.
- Never `pkill`/`killall` by pattern (other worktrees run the same commands). Kill only a PID
  you started, after `readlink /proc/<pid>/cwd` shows your worktree or scratch.
- No `rm` with a variable path, no glob `rm`; never `rm -rf` `/tmp/dse-obsidian-lifecycle-*`
  or anything under `.superpowers/`. Delete only literal paths you created.
- Moving `demo-vault/DS Compendium` / `Harness` aside is allowed (git-ignored, regenerated);
  put them back exactly afterwards, or regenerate with docs-shots.
- Write tool for scratch files, not heredocs.
- If the report-file write is blocked, return it inline. You cannot `SendMessage` me; if you need
  input, end with `STATUS: NEEDS_CONTEXT`. If you ever message anyway, the first word must be
  `SC-419:`.

## 4. Report and return
Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-g-gates-report.md`,
≤10-line executive summary first. Final text (raw facts): each gate's exact summary line vs
expected; freeze/parity lines; host load at e2e start; specs rerun for infra; G-S97 verdict
(pre-existing / branch-caused + cause file:line); absolute paths of every log.
