# SC-719 round 4 brief: review fixes, workspace docs, full gate battery on the final sha

You are the implementer (the round-2 author, resumed; or a fresh replacement briefed from these files).

## 1. Context loading

- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-decisions.md`
  (read the "Round 3 result and rulings" section at the end; it is new).
- Review report, same dir: `sc719-r3-review-report.md` (executive summary, LOW-1, LOW-2, INFO-1, INFO-3, INFO-4, INFO-5).
- Your round-2 brief and report, same dir (`sc719-r2-*`): command shapes and footguns there still apply in full
  (devbox script files that record `RC=$?`, one blocking foreground call per gate, poll your own pid, no background
  jobs, no pattern kills, no `/tmp` glob deletes, no `rm` with a variable target, `git -C <abs path>` always, no
  tracker calls, no pushes, no tags, **no AI attribution or co-author trailers**).

Worktree superproject: `/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover` (branch
`sc719-gs112-crlf-hover`, cut at workspace `e3562184`). Plugin submodule: `…/draw-steel-elements`, branch
`sc719-gs112-crlf-hover`, head `b53ea027` on develop `060eff11`. First: `git -C <submodule> fetch origin`; if
`origin/develop` is no longer `060eff11`, rebase onto it and report the new base. Scratch: ONLY
`/tmp/claude-1000/s/064837149387/scratchpad/sc719-r4-implement/`.

**Workspace-level files live in YOUR worktree's superproject** at
`/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/…` (for example
`/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/.claude/skills/dse-verify/SKILL.md`), never under
`/home/scott/code/steelCompendium/workspace/`. The only paths you may write under `/home/scott/code/steelCompendium/workspace/`
are your report (section 6) and nothing else.

## 2. Part A: review fixes in the plugin submodule (the reviewer's findings, verbatim)

> **LOW-1** `src/framework/host/ReadingModeBlockHost.ts:1135-1136`: the comment "is read from the card's CRLF snapshot" reads as if the write is built from the snapshot. Reword: the snapshot only confirms placement, the write goes into the fresh file text, and LF→CRLF still refuses on 1.15.

> **LOW-2** `CHANGELOG.md:6-7`, two fixes:
> - **Trigger:** the bug needs the line under the heading to be an *empty* line ending in LF only. When that line is the fence itself (mixD), the pre-fix bundle already saved.
> - **Line endings:** "every line keeps its own line ending" is only true outside the counter. In mixD the counter's own LF line comes back CRLF (existing rule).
> - **Optional:** mention that a CRLF note converted to LF while the hover is open now saves.

> **INFO-1:** below 1.16.0, the G-S112 check for (a)-(g) only requires the head to start with `\n`. That matches ruling 2 and mutations turn it red; it could be made exact.

> **INFO-3:** the README and harness comments say "1.16.0 and later"; only 1.16.1 was measured.

> **INFO-4:** the asar choice trusts the filename. With a fake HOME, a file named 1.16.10 that was really the 1.15.1 app was picked. G-S112 still saw 1.15.1, the version actually running, so it is not fooled.

> **INFO-5:** `semverParts` (`obsidian-lifecycle.mjs:9400`) is not end-anchored, so `1.16.1-beta` compares equal to `1.16.1`. Harmless.

Owner rulings (all six are folded into this round):

- LOW-1: reword as prescribed. Measured facts to state: the write is built from the fresh file text `Vault.process`
  hands over; the snapshot only confirms which block the card was drawn from; LF→CRLF while open saves on 1.16.1 and
  is still refused on 1.15.1.
- LOW-2: fix both wording points and take the optional one as a second sentence or bullet, in the file's plain
  Before / Now voice. Keep it short; a user should understand it without knowing what a "slice" is.
- INFO-1: make the below-1.16.0 head check exact for (a)-(g) and (h), the same way the 1.16 side is. Keep the failure
  message naming version and head.
- INFO-3: say "measured on 1.15.1 and 1.16.1; the 1.16.0 boundary is assumed, not measured" wherever the README and
  harness comments state the boundary.
- INFO-4: when `DSE_LIFECYCLE_ASAR` is set and the version Obsidian reports at start-up differs from it, fail the
  run before any scenario, naming both versions.
- INFO-5: end-anchor `semverParts`; a string that is not `x.y.z` is rejected where a version is required.
- INFO-6 and the reviewer's "second + inside the Notice rate-limit window" follow-up are dropped: do not touch them.

Commit in the submodule (conventional subjects, mention `#287`). No drive-bys beyond files this task touches.

## 3. Part B: workspace docs, in the worktree superproject

First bring the superproject branch up to date: `git -C /home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover fetch origin`
then `git -C … merge --ff-only origin/main` (expected `c82c9903` or later; it moves `AGENTS.md` and the plugin pin).
The worktree shows ` M draw-steel-elements` (your submodule head); that is expected and must stay as it is. If the
fast-forward is refused, do NOT force, stash or reset: stop and return `STATUS: NEEDS_CONTEXT` with git's message.
Do not run `git submodule update` and do not let any command move the submodule checkout.

Then edit, in the worktree superproject only:

1. `.claude/skills/dse-verify/SKILL.md` (very long: edit by exact line, do not rewrite paragraphs you were not asked to):
   - Line 35 (lifecycle row): the count is 64/64 again; it read 63/64 on Obsidian 1.16.1 from 2026-12-09 until
     SC-719 / GitHub #287. The harness launches the newest installed `~/.config/obsidian/obsidian-*.asar` by semver
     compare, or the one named by `DSE_LIFECYCLE_ASAR=<x.y.z>`; G-S112 asserts the slice of the version that is
     running, so part 7 should also be run once with `DSE_LIFECYCLE_ASAR=1.15.1` when `cardLinkLine` or G-S112 changes
     (that run is what holds the 1.13-1.15 path in real Obsidian). G-S112 now has 8 cells; part 7 timing as you measure it.
   - Line 509 ("A CRLF heading hover (SC-619, measured in Obsidian 1.15.1)"): state both measured slices (the Q3
     numbers in the r1 report), the as-is-first rule, that the mixed note is `"\n\n```…"` on 1.15.1 and `"\n```…"` on
     1.16.1 and saves on both, and that the old residual (CRLF converted to LF while the hover is open: refused) is
     gone (it saves, built from the fresh file text; LF→CRLF while open saves on 1.16.1, still refused on 1.15.1).
     Update the jest test count and what the suite holds.
   - Line 512 ("Heading hover shape"): the CRLF stray-LF shape is the 1.15.1 slice; add the 1.16.1 shape; a jest model
     of a CRLF heading hover must run on both slice models (name the helpers in the test file).
   - "Current expected numbers": demote the present `**CURRENT — dse develop @ fc741146 …**` block to `**PREVIOUS …**`
     and add a new CURRENT above it in the same shape, for the final submodule head of this round, dated 2026-12-19,
     naming SC-719 / GitHub #287, with the numbers you measure in Part C. Say which were run and which carry
     (shots, freeze, parity carry: no stylesheet or fixture change; say so). Mention develop `6f067850` (#317, e2e
     tests only) and `060eff11` (docs, `.gitignore`) as the steps between `fc741146` and this head.
2. `CHANGELOG.md` (workspace): one bullet under `## Unreleased`, plain words, user-visible consequence first:
   DSE plugin, Obsidian 1.16, + / - in a heading's hover preview was refused in a note with mixed line endings; fixed;
   GitHub #287 (SC-719). One more clause: the lifecycle gate is 64/64 again.
3. `docs/handoffs/HANDOFF.md`: read only its first 20 lines and the newest dated entry near the top to match the
   shape; add one short dated entry (2026-12-19) for SC-719 / #287: what was wrong (two things), what the branch
   holds (sha, worktree name), gate numbers, that it is land-ready and NOT landed (the dispatcher lands), and the
   CI-bearing facts: lifecycle follows the newest local Obsidian asar (1.16.1 here) while e2e and Plugin CI pin
   1.14.4; `DSE_LIFECYCLE_ASAR` now pins lifecycle; on 1.16+ only jest and a pinned 1.15.1 run hold the SC-619 drop
   path; lifecycle host needs: Xvfb, an installed Obsidian at `/usr/bin/obsidian` (or `DSE_LIFECYCLE_BIN`), at least
   one local asar, bash, tar, no network; per-part wall times.
4. Preserve the ledger in the repo: copy the files of
   `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/` (decisions, briefs, reports)
   into `docs/superpowers/dse-overhaul/build-ledgers/sc719-gs112-crlf-hover/` in the worktree superproject, plus these
   small evidence files from the scratch folders: `sc719-r1-investigate/r1-asar-slice-diff.txt`,
   `r1-probe-analysis-mixed-and-nobranch.txt`, `r1-gs112-analysis.txt`; `sc719-r3-review/r3-fixed-vs-prefix.txt`,
   `r3-fuzz-diff.txt`, `r3-model-vs-runtime.log` (skip any file over 300 KB and list what you skipped). Use `cp` with
   literal paths. Do this LAST, after your own report is written, so the copy includes it.

Commit in the superproject: the docs as `docs(dse-verify): …` / `docs: …`, and the plugin pin as its own commit
`chore: bump draw-steel-elements to <sha8> (SC-719 / #287: mixed-ending heading hover fix, G-S112 version-exact)`.
The pin commit is made last, after Part C is green, with the submodule at its final head. No push.

## 4. Part C: gates on the FINAL submodule head (after Part A; rerun anything a later commit invalidates)

Expected numbers (measure and report each; a number that differs is reported, not adjusted):

1. `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings.
2. `npx jest`: all green, 15587 passed / 2 skipped plus any tests you add (state the delta).
3. Lifecycle on the default Obsidian (1.16.1): all seven parts, each its own call under
   `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock`, one `npm run build-no-check` first. Parts as you ran
   them in round 2 (part 6 is `G-S92,G-S96,G-S97,G-S99`). Expected union **64/64 ok, 0 failed**, 64 distinct ids.
4. Lifecycle part 7 with `DSE_LIFECYCLE_ASAR=1.15.1`: **3/3 ok**, log shows 1.15.1.
5. The INFO-4 check: a run where the pin and the running version differ fails before any scenario (show the message).
6. **Full e2e** (required to land any plugin change): `npm run e2e`, under the same flock, output to a log, RC
   recorded. Read `e2e/README.md` for the run shape and `grep -n "e2e" ` the dse-verify skill's table rows for its
   footguns; check `uptime` first (above load 15 the run is unreliable). Expected: `OBSIDIAN-E2E done: … 0 failed …
   coverage: 564/564 pairs`. The skill's CURRENT reads `1017/1030 ok, 0 failed, 13 known-bug` at `fc741146`; `6f067850`
   (#317) changed e2e tests after that, so report the line you measure. A failure in a test unrelated to hover /
   line endings under load is a flake suspect: rerun that test alone, report both runs, and if it passes alone run the
   full e2e once more for a clean `0 failed` line. If it will not come clean in two full runs, stop and report.
7. NOT run: shots, freeze, parity (carry).

Record wall time and `cat /proc/loadavg` at the start of every lifecycle part and of e2e.

## 5. Extras

`Drive-by fixes:` and `Follow-ups:` lists as before.

## 6. Report and return contract

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-r4-implement-report.md`,
opening with an executive summary of at most 10 lines. If blocked, return it inline. Final text to the ticket-owner:
raw facts only (status, submodule head and superproject head shas, commit subjects, every gate's summary line and
real exit code, per-part times), plus absolute paths of all evidence. You cannot `SendMessage` me (`to: 'main'` reaches
the dispatcher, not me); if you need input, end with `STATUS: NEEDS_CONTEXT` and the question; any stray message must
start with `SC-719:`. If the report-file write is blocked by your harness, return the report inline. Never key a
wait-loop on a scratch filename or its contents; read the process's own output or a per-run unique path. Redirect
long-running output to a file: the 600 s stream watchdog kills silent agents.
