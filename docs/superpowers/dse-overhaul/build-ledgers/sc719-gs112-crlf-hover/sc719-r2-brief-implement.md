# SC-719 round 2 brief: fix the mixed-line-ending hover refusal on Obsidian 1.16, make G-S112 version-exact

You are the implementer. This brief is self-contained; a fresh worker must be able to pick it up from these files.

## 1. Context loading

Read, in this order:

1. Ledger (current rulings): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-decisions.md`
2. Round-1 investigation report, same dir: `sc719-r1-investigation-report.md`. Read the executive summary, then Q3, Q4
   and Q5 in full (they hold the measured slices, the reproduction, and the file:line list). Skip the rest.
3. Round-1 probe material you may reuse (fixtures for mixA / mixC, instrumentation, the 1.15.1 HOME pin):
   `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r1-investigate/` (`r1-probe.diff`, `r1-probe-fixtures.js.txt`,
   `r1-probe-scenario.js.txt`, `r1-lc.sh`, `home115/`). Read-only for you: do not write there.
4. `/home/scott/code/steelCompendium/workspace/.claude/orchestrate/PROJECT.md` section 8 (footguns).
5. The gate skill `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` is very long. Do NOT
   read it whole: `grep -n` for `G-S112`, `SC-619`, `tail --pid`, `SC-725`, `Lifecycle (real Obsidian` and read those lines.

Worktree: `/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover`. The plugin is the submodule
`/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements`, branch
`sc719-gs112-crlf-hover`, already rebased to develop `6f067850`, `node_modules` installed, git-clean.
First step: `git -C <submodule path> fetch origin` and confirm `origin/develop` is still `6f067850`; if it moved,
rebase onto it and say so in the report. Verify the path before every write. Never write under
`/home/scott/code/steelCompendium/workspace/` except the report path in section 5. The main checkout's
`draw-steel-elements` has Scott's uncommitted demo-vault edits: leave them alone, do not report them.

**Workers never call the tracker** (no Linear, no GitHub issues, no `gh`). No pushes, no tags, no releases.

## 2. The task

The governing instruction, verbatim from the ledger:

> If it is a product bug, fix the product and keep the scenario honest; do not weaken the scenario to get green.

Owner rulings 1 to 4 in the ledger define the work. Restated as tasks (the ledger wins if they differ):

### T1. Product fix (`src/framework/host/ReadingModeBlockHost.ts`, `cardLinkLine`, the SC-619 branch near line 1125)

Today: `crlfHover = hovered !== null && blockId === null && sectionText.startsWith('\n') && eols[start] === '\r\n'`,
and when true the leading LF is always dropped. On Obsidian 1.16.1 a heading hover's part no longer starts with a
stray LF, so in a mixed note (heading line CRLF, next line LF only) that LF is a REAL blank line and dropping it makes
`partStart` null: + is refused with a false "changed on disk first" Notice.

Make it alignment-based (ruling 1): when the condition holds, first read the part AS-IS (no drop) through the same
`partStart` choice and the same every-line compare; only if the as-is reading does not align, drop the leading LF and
read again exactly as today. No Obsidian version check anywhere in `src/`. Every existing refusal must still refuse:
the twin / `named` guards, the heading-name check, the block-id path, the embed path must behave exactly as before.
Keep `rel` consistent with whichever reading aligned. Rewrite the SC-619 comment to state both measured slices
(1.15.1: content end + 1; 1.16.1: content end + length of the line ending) and why the order is as-is first.
Prove to yourself, and say in the report, why the two readings cannot both align for a part that contains a fence.

### T2. Jest (`test/dom/framework/reading-mode-host-crlf-hover.test.ts`)

Its `hoverPart` model (lines 63-82) is the 1.15.1 slice only. Add the 1.16 slice model and run the suite's cases over
BOTH models (parameterise; do not copy-paste the file). The mixed-endings case (near line 364) must assert SAVED on
both models; on the 1.16 model it must be RED before T1 and GREEN after: capture that red run in a log. Add the mixC
shape (an LF note whose only CRLF is the heading line) and the single-counter mixA. Keep the refusal-parity cases on
both models. Update the file's header comment. The "CRLF converted to LF while the hover is open" residual: assert
what each model actually does after T1 and report it; do not change product behaviour to chase it.

### T3. Lifecycle scenario G-S112 (`visual-harness/obsidian-lifecycle.mjs`)

Ruling 2, option A:

- Expose the running Obsidian version to scenarios (it is already read near line 9484) and compare with a real
  semver compare.
- Replace the precondition at lines 9069-9071: below 1.16.0 the head must start with the stray LF (as today); from
  1.16.0 the head must be exactly the expected CRLF line-break form for that phase and must NOT start with `\n`;
  anything else fails, naming the version and the head. Do not write a check that accepts either slice on either version.
- Keep every outcome assert (bytes, twin untouched, all-CRLF, Notice counts) unchanged for (a) to (g).
- Add phase (h): the mixA note (CRLF note, heading line CRLF over an LF-only blank line), a real + in the hover,
  expected SAVED on both versions, no Notice, the twin and everything outside the written block byte-identical, and
  each line outside the written block keeping its own ending. Give (h) its own version-exact head check. (h) must be RED on 1.16.1
  with the pre-T1 bundle and GREEN after: capture both runs in logs.
- Update the header comment (lines 217-223), the fixture comment (near 710) and the scenario comment (near 9017).
  The scenario count stays 64; G-S112 gains one cell.

### T4. Harness pin (same file, lines 9410-9430) — ruling 3

- `DSE_LIFECYCLE_ASAR=<x.y.z>` launches `~/.config/obsidian/obsidian-<x.y.z>.asar`; if that file is absent the run
  fails at start with a message listing the versions found. Unset: the newest installed, chosen by a real semver
  compare (today's plain `.sort()` would pick 1.9.x over 1.16.x). Print the chosen version as today.
- Document it where the lifecycle harness is documented in the repo (`visual-harness/README.md`; grep `.repo-docs/`
  for `obsidian-lifecycle`).
- No automatic second run.

### T5. In-repo docs (plugin repo only this round)

- `CHANGELOG.md` in the plugin repo: add a `## Unreleased` section above `## 7.0.3` with one `[FIX]` bullet in the
  file's existing Before / Now shape, plain words: on Obsidian 1.16, pressing + or - (or saving the edit form) in a
  hover preview of a heading did nothing and showed "changed on disk first" when the note mixes Windows and Unix
  line endings around that heading. Mention GitHub issue #287.
- Any `.repo-docs/` text that states the old slice as a fact (grep `stray`, `SC-619`, `CRLF`).
- Workspace-level docs (dse-verify skill, handoff, workspace CHANGELOG) are NOT this round.

### Commits

Commit inside the submodule only (`git -C <submodule path> …`), after each coherent step, conventional messages like
the repo's log (`fix(hover): …`, `test(lifecycle): …`). **No Claude/AI attribution and no co-author trailers.** Do
not commit in the superproject. Do not push.

## 3. Gates (run all, report measured numbers)

Command shape for every gate: a script FILE (written with the Write tool into your scratch folder) run as
`devbox run -c /home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements -- bash <script>`;
the script redirects output to a uniquely named log and appends `RC=$?` itself. Never `cd` in a compound command.
Devbox's wrapper eats `$?`; a pipe into `tail` hides failures. One blocking foreground call per gate; if the tool
moves it to the background, poll YOUR OWN pid (`readlink /proc/<pid>/cwd` inside your worktree) with
`timeout 100 tail --pid=<pid> -f /dev/null`, then read the log. No background jobs, no Monitor.

1. **Before any edit:** run `npx jest` once on the clean tree and record the passed / skipped counts: that is your
   baseline (the skill's CURRENT reads 15560 passed / 2 skipped at `fc741146`; `6f067850` changed e2e tests only).
2. `npm run tsc` clean; `npm run lint` 0 errors (1 known warning); `npm run lint:review` 0 errors / 42 warnings.
3. `npx jest`: all green; passed = baseline + your new tests (state the delta).
4. Lifecycle, default Obsidian (1.16.1), all seven parts, each its own call, `npm run build-no-check` once first, then
   `node visual-harness/obsidian-lifecycle.mjs --only=<part>`. The parts' id lists are in the skill's table row 4
   (line 35): `G-S7a … G-S9a` (21), `G-S9b … G-S40` (16), `G-S45,G-S44,G-S42,G-S50,G-S53,G-S54,G-S52,G-S63,G-S64` (9),
   `G-S57,G-S62,G-S61,G-S56` (4), `G-S59,G-S49,G-S73,G-S77,G-S83,G-S87,G-S91` (7), `G-S92` (1),
   `G-S108,G-S112,G-S115` (3). Take the exact comma lists from the skill line or from the SCENARIOS order in the
   harness; the union must be 64 ids with none repeated (prove it in the report). Expected union: **64/64 ok,
   0 failed**. Wrap each part in `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock`. Check `uptime` first;
   G-S59 is known to fail under host load (SC-727): if it fails, rerun it alone on a quiet host and report both.
   This worktree has never run `docs-shots`, so the SC-725 G-S97 workaround should not be needed.
5. Lifecycle part 7 again with `DSE_LIFECYCLE_ASAR=1.15.1`: expected **3/3 ok**, and the log must show 1.15.1.
6. The red-then-green evidence from T2 and T3 (three logs: jest red, G-S112 (h) red on 1.16.1 pre-fix, green after).
7. Integrity (this code writes into user files): the G-S112 asserts cover it; additionally state from the green logs
   that in (h) the twin and all bytes outside the written block are identical.
8. NOT this round: full e2e, shots, freeze, parity (no CSS or fixture they read changes; e2e runs once on the final sha).

Record the wall time of each lifecycle part and the host load (`cat /proc/loadavg`) at its start.

## 4. Report extras

- `Drive-by fixes:` anything obviously correct you fixed in a file the task touched.
- `Follow-ups:` anything you noticed and left alone.

## 5. Report path and return contract

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-r2-implement-report.md`,
opening with an executive summary of at most 10 lines (status, head sha, each gate's measured number). If the write is
blocked by your harness, return the report inline.

Your final text goes to the ticket-owner, not a human: raw facts only (status DONE / BLOCKED / NEEDS_CONTEXT, commit
shas with one-line subjects, each gate's summary line and real exit code, per-part times), plus the absolute path of
every evidence artifact (logs, scripts, screenshots, the report).

## 6. Footguns

- Scratch: ONLY your own folder `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r2-implement/` (create it; unique
  script and log names). The scratchpad parent is shared: no generic names at its top level.
- Never key a wait-loop on a scratch filename or its contents: scratch dirs are pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it: the 600 s stream watchdog kills silent agents.
- Never `pkill`/`killall` by pattern; never `rm -rf` a `/tmp` glob such as `/tmp/dse-obsidian-lifecycle-*` (other efforts
  run the same gates). Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree; delete only literal paths you
  created; no `rm` with a shell-variable target.
- `git -C <absolute path>` for every git command; never `cd X; git …`.
- Never edit generated output; `main.js` / `styles.css` are build output, not committed by hand.
- You cannot `SendMessage` me: a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the
  TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT`
  and the question in your report; I see your completion notification and will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be the ticket key (`SC-719:`).
- You cannot spawn agents.
