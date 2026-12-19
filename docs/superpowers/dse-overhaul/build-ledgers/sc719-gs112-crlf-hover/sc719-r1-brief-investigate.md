# SC-719 round 1 brief: why does lifecycle scenario G-S112 fail on Obsidian 1.16.1? (investigation only)

You are an independent investigator. This round changes NO tracked code: you probe, measure and report.
Temporary probe edits in the worktree are fine, but leave the worktree's git state clean when you finish
(`git -C <path> status` must show nothing), and commit nothing.

## 1. Context loading (read these first)

- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-decisions.md`
- Gate skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` is very long. Do NOT read
  it whole. `grep -n` it for `G-S112`, `SC-619`, `tail --pid`, `SC-725` and read only those lines.
- Project footguns: `/home/scott/code/steelCompendium/workspace/.claude/orchestrate/PROJECT.md` section 8 (short; read it).
- Prior claim (verify, do not trust): INFO-2 in
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc693-ds-list-enter-stale-token/sc693-r10-rereview-report.md`
  and that reviewer's pin script `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r10-rereview/lc.sh`
  (pins Obsidian 1.15.1 by pointing `HOME` at a folder that holds only `obsidian-1.15.1.asar`; its `fakehome` dir is beside it).
- SC-619's own ledger (how and why G-S112 was built): `ls /home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/ | grep sc619`.
  Read executive summaries only.

Worktree: `/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover`. The plugin is the submodule
`/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements`, on branch
`sc719-gs112-crlf-hover`, currently at `fc741146`. **First step:** inside that submodule clone,
`git -C <that path> fetch origin` then `git -C <that path> rebase origin/develop`; the expected develop tip is
`6f067850` (e2e-test-only commit on top of `fc741146`). Then `npm ci` (no `node_modules` yet).
Verify `pwd`/paths before any write. Never write under `/home/scott/code/steelCompendium/workspace/` except the
report path in section 4. The main checkout's `draw-steel-elements` has Scott's uncommitted demo-vault edits: leave them alone, do not report them.

**Workers never call the tracker** (no Linear, no GitHub issue reads or posts). Everything you need is in files.

Baseline at dispatch: lifecycle is 63/64 on clean develop; G-S112 is the one failure, in all 7 cells, message
"the hover's part does not start with the heading line's LF … the CRLF slice was not reached". G-S112 lives in
lifecycle part 7: `--only=G-S108,G-S112,G-S115`. It is defined in `visual-harness/obsidian-lifecycle.mjs`
(header comment near line 217, vault notes near line 710, scenario near line 9017). The product code SC-619
changed is `cardLinkLine` (grep `src/`). Installed Obsidian app packages on this host:
`~/.config/obsidian/obsidian-1.15.1.asar` and `obsidian-1.16.1.asar`; the lifecycle harness launches the newest.
`manifest.json` `minAppVersion` is `1.13.0`.

## 2. The task

The dispatcher's instruction, verbatim from the ledger:

> Not known: whether the failure is a real product regression under Obsidian 1.16.1 (CRLF heading hover writes
> broken for users) or the scenario's harness assumptions breaking. Establish which, with evidence, before
> fixing. If it is a product bug, fix the product and keep the scenario honest; do not weaken the scenario to
> get green.

Answer these, each with measured evidence (log lines, file bytes, code locations). Say "not measured" where you did not measure.

**Q1. Reproduce.** On the rebased clean branch: G-S112 alone under 1.16.1 (default) and under 1.15.1 (HOME pin). Report
the summary line and real exit code of each. Record how long G-S112 takes alone, with and without the build.

**Q2. Is the product correct on 1.16.1?** Do not rely on the scenario's own pass/fail text. For each of the scenario's
phases (a) to (g), establish from the note's BYTES on disk after the click (hex or `JSON.stringify`) that:
the hovered counter was written (or, for the refusal phases, nothing was written and exactly one Notice showed);
the twin / other identical counter was NOT written; every line break in the note is still CRLF; content above and
below the written block is byte-identical. Also determine whether the scenario, as written, stops at the failed
precondition or still runs and checks these outcomes on 1.16.1. If any phase's outcome is wrong on 1.16.1, that is a
product bug: report it as the headline, with a minimal reproduction.

**Q3. What exactly changed in Obsidian between 1.15.1 and 1.16.1?** Capture, in both versions, the raw data the plugin
receives for a heading hover of a CRLF note: what `cardLinkLine` (and its callers) are given (section info text,
line numbers, the "part" string, first chars as char codes). State precisely which value differs. If cheap,
locate the responsible code in the two asars (extract `app.js`, find the subpath / heading slice function) and quote
the changed lines. Time-box the asar digging to about 30 minutes; the runtime capture is the required evidence, the asar
diff is a bonus.

**Q4. Is the SC-619 CRLF branch dead on 1.16.1, or still reachable?** On 1.16.1, try the neighbouring shapes and
report for each whether the stray leading LF appears: hover of `[[note#Heading]]` (the scenario's case), hover of a
block id `[[note#^id]]`, an embed `![[note#Heading]]` in Reading view and in Live Preview, a heading that is the
note's first line vs later, a note with MIXED line endings, a note with a lone-CR. The point: find out whether any
real user path on 1.16.1 still needs the branch, and whether any CRLF path on 1.16.1 is now WRONG in a new way
(for example a slice that is offset by the count of CRs, or that now ends with a stray CR). For each shape also
press + once and check the note bytes as in Q2. A new wrong write here is a product bug and outranks everything else.

**Q5. Recommend the scenario change (do not implement).** The scenario's failing check is an anti-vacuity precondition.
The owner's constraint is that the scenario stays honest: it must not turn into "accept whatever Obsidian does".
Give 2 or 3 concrete options with trade-offs. One candidate to evaluate: detect the running Obsidian version
(how? what does the harness already know?) and assert the exact known behaviour for that version (1.15.x and older:
part starts with the stray LF and the CRLF branch is reached; 1.16.1 and newer: part does NOT start with it), failing
on anything else, while every write / refusal outcome is asserted on both. Say whether jest already covers the
`cardLinkLine` CRLF branch well enough that losing real-Obsidian coverage of it on 1.16.1 is acceptable, and whether the
harness could cheaply run G-S112 against an older installed asar when one is present. Name every file and line that
would change, including comments and docs that state the old assumption.

**Q6. Facts for a later CI ticket (report only, no work).** (i) Which Obsidian does the lifecycle harness launch and how
does it choose (file:line)? Does anything pin it? (ii) Which Obsidian does `npm run e2e` use (see `e2e/wdio.conf.mts`,
`wdio-obsidian-service`), and is it pinned? (iii) Host dependencies of lifecycle (Xvfb? an installed
`/opt/Obsidian`? a display? network?). (iv) Does any other lifecycle scenario carry a comment tying its behaviour to
a specific Obsidian version (grep the harness for `1.15`, `1.16`)? List them; do not run them.

## 3. Gates and command shapes

- Node, npm are NOT on the system PATH. Run through devbox with an explicit project dir and never `cd` inside a
  compound command: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements -- bash <script file>`.
  Put commands in script FILES (written with the Write tool) that record the exit code themselves
  (`node … > log 2>&1; echo "RC=$?" >> log`): devbox's wrapper eats `$?`, and piping a gate into `tail` hides failures.
- Build once with `npm run build-no-check`, then `node visual-harness/obsidian-lifecycle.mjs --only=G-S112`.
  Expected today on 1.16.1: `OBSIDIAN-LIFECYCLE done: 0/1 ok, 1 failed`; on 1.15.1: `1/1 ok, 0 failed`.
- A lifecycle call can run longer than the tool limit. One blocking foreground call per run, output to a log file.
  If the tool moves the call to the background, poll YOUR OWN node pid (`readlink /proc/<pid>/cwd` must be inside your
  worktree) with `timeout 100 tail --pid=<pid> -f /dev/null`, then read the log. Do not wait for a notification.
- Do not run the other lifecycle parts, e2e, shots or parity this round.

## 4. Report

Write the report to
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-r1-investigation-report.md`.
It must OPEN with an executive summary of at most 10 lines: verdict (PRODUCT BUG / HARNESS ASSUMPTION / BOTH), the one
value that changed between Obsidian versions, whether any CRLF write is wrong on 1.16.1, and your recommended option.
Then one section per question. If the report-file write is blocked by your harness, return the report inline.

## 5. Return contract

Your final text goes to the ticket-owner, not a human: raw facts only (verdict, shas, measured numbers, exit codes),
no prose, plus the absolute filesystem path of every evidence artifact you produced (logs, screenshots, probe
scripts, the report). End with a `Follow-ups:` list of anything you noticed and left alone.

## 6. Footguns (each one has cost real time here)

- Scratch: use ONLY your own private folder `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r1-investigate/` (create
  it; uniquely named scripts and logs inside). The scratchpad parent is shared by other agents: never use a generic
  name like `gate.sh` at its top level.
- Never key a wait-loop on a scratch filename or its contents: scratch dirs are pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it: the 600 s stream watchdog kills silent agents.
- Never `pkill`/`killall` by pattern, and never `rm -rf` a `/tmp` glob such as `/tmp/dse-obsidian-lifecycle-*`: other
  efforts run the same gates. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree; delete only literal
  paths you created. No `rm` with a shell-variable target (the safety check holds it and nobody answers the prompt).
- Use `git -C <absolute path>` for every git command; never `cd X; git …`.
- No background jobs and no Monitor: a job you start in the background does not wake you.
- You cannot `SendMessage` me: a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the
  TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT`
  and the question in your report; I see your completion notification and will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be the ticket key (`SC-719:`).
- You cannot spawn agents. A task that needs a sub-dispatch comes back to me.
- No tags, no releases, no pushes this round.
