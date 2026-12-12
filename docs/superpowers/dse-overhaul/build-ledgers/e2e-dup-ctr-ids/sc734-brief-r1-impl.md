# SC-734 r1 — implementer brief: comment-only fix for the "duplicate" CTR e2e ids

## 1. Context loading
- Read the ledger first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/e2e-dup-ctr-ids/sc734-decisions.md`.
- Worktree (YOUR ONLY place to write code): `/home/scott/code/steelCompendium/worktrees/e2e-dup-ctr-ids`.
  Plugin repo: `/home/scott/code/steelCompendium/worktrees/e2e-dup-ctr-ids/draw-steel-elements`, branch
  `e2e-dup-ctr-ids`, currently at `294372be` = `origin/develop`. First: `git -C <plugin> fetch origin` and confirm
  `origin/develop` is still `294372be`; if it moved, `git -C <plugin> rebase origin/develop` and say so.
- **Never write in `/home/scott/code/steelCompendium/workspace/`** (the shared main checkout) except your report
  file in the ledger dir. Use `git -C <absolute path>` for every git command — never `cd X; git …`.
  The main checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked `compendium-manifest.json` /
  `demo-vault/*.md`) is Scott's live vault and expected — ignore it.
- **You never call the tracker** (Linear) — not to read, not to post.

## 2. The task
Scott, 2026-12-12 (verbatim): "please just fix this now" — about `CTR-U01`, `CTR-W01`, `CTR-W02` each being used
twice on develop.

Owner diagnosis (verify it first, do not take it on trust): every `it('[CTR-…]` test title is unique; the second
occurrence of each id is the header comment of `e2e/specs/counter/counter-bugs.e2e.ts` lines 1-2, which writes
`[CTR-U01]` and `[CTR-W01] / [CTR-W02]` in the same bracketed `[ID]` form as test titles, so a `uniq -d` over
`[ID]` tokens in spec files counts them twice.

Step 0 (red): run a duplicate check over ALL e2e spec files and record its output, e.g.
`grep -rhoE '\[[A-Z]+-[A-Z]*[0-9]+\]' e2e/specs | sort | uniq -d` → expect exactly `[CTR-U01] [CTR-W01] [CTR-W02]`.
Also run a title-only check (`grep -rhoE "it\(['\"]\[[A-Z]+-[A-Z]*[0-9]+\]" e2e/specs | sort | uniq -d`) → expect empty.
If either differs from the expectation, STOP with STATUS: NEEDS_CONTEXT and the outputs.

Fix: reword the header comment of `e2e/specs/counter/counter-bugs.e2e.ts` so it no longer contains any bracketed
`[ID]` token (e.g. write `CTR-U01` without brackets, as line 8 of the same file already does). Keep the meaning of
the comment. **Comment-only: no test title, no code, no other file changes.** If you find any other comment in
`e2e/specs` that causes a bracketed duplicate, it is in scope; nothing else is.

Step 1 (green): re-run both checks → both empty. Commit in the plugin repo with message
`test(e2e): drop bracketed ids from counter-bugs header comment (SC-734)` — body: the three ids were counted twice
by a uniq -d over [ID] tokens because the header comment repeated them in title form; test titles were already unique.
No AI attribution / co-author trailers in the commit message.
Then bump the superproject pointer in the worktree superproject
(`git -C /home/scott/code/steelCompendium/worktrees/e2e-dup-ctr-ids add draw-steel-elements` + commit
`chore: bump draw-steel-elements to <sha> (SC-734: …)`). Do NOT push. Do NOT run wt-finish.

## 3. Gates (dse-verify skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` —
read "The battery, in order", "Devbox wrapping", "THE exit-code footgun", and "Lifecycle and e2e notes")
Owner gate-scope ruling is in the ledger. Run, in the plugin dir, each as ONE blocking foreground call (no
`run_in_background`, no Monitor), output redirected to a uniquely named log, exit codes recorded via a script FILE
run through devbox (`devbox run -c <plugin abs path> -- bash <script>`), never `bash -c '…; echo $?'`:
1. `npx tsc --noEmit` and `npx tsc -p e2e --noEmit` (or the exact tsc commands dse-verify lists) → clean.
2. `npm run lint` (as dse-verify lists) → clean.
3. Build (`npm run build`), then sha256 `main.js` and `styles.css`; build the base `294372be` the same way (e.g. a
   `git worktree add` of `294372be` into `<your private scratch>/base`, `npm ci` there if needed, or
   `git stash`-free alternative: check out the base commit in a scratch worktree) and show the two pairs of hashes
   are identical. Expected: identical (the change is a comment in a file not bundled).
4. Counter subset: `npm run e2e -- --element=counter` → 0 failed.
5. FULL e2e under the shared lock: `flock /tmp/dse-full-gate.lock npm run e2e` (inside the devbox script) → expected
   final line `OBSIDIAN-E2E done: 1006/1022 ok, 0 failed, 16 known-bug, coverage: 558/558 pairs`. Queueing for the
   lock can take a long time; the Bash tool may background a long call — then poll YOUR OWN pid with
   `timeout 100 tail --pid=<pid> -f /dev/null` and read the run's own log; never wait for a notification.
   If the counts differ from the expectation but show 0 failed, report them as-is. A failure: re-run that id alone
   with `--only=<ID>` and report both.
Skip lifecycle and jest (owner ruling, ledger) — only if step 3 shows identical bundles; if not identical, STOP with
NEEDS_CONTEXT.

## 4. Footguns (mandatory)
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc734-impl-<your agentId>/`
  — unique script and log names inside it; Write tool for script files.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions
  and branches. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600s stream watchdog kills silent agents.
- Never `pkill`/`killall` by pattern; kill only a PID whose `/proc/<pid>/cwd` or cmdline is inside YOUR worktree.
- Never `rm -rf` a shared `/tmp` glob or anything under `.superpowers/` except files you created; no `rm` with a
  shell-variable target (it hangs on a permission prompt).
- No `cd` inside compound commands; `devbox run -c <abs path> -- …`.
- You cannot `SendMessage` me. If you need input mid-task, end your turn with STATUS: NEEDS_CONTEXT and the question
  in your report. If you ever send a message anyway, its FIRST WORD must be `SC-734:`.

## 5. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/e2e-dup-ctr-ids/sc734-r1-impl-report.md`, opening
with a ≤10-line executive summary. If the report-file write is blocked by your harness, return the report inline.

## 6. Return contract
Your final text goes to the ticket-owner, not a human — raw facts, no prose: STATUS (DONE / NEEDS_CONTEXT / BLOCKED),
plugin sha + superproject sha, the step-0 and step-1 check outputs, tsc/lint results, the four sha256 values, counter
subset final line, full e2e final line, and the filesystem path of every log/evidence artifact. Plus `Drive-by fixes:`
and `Follow-ups:` lists (may be empty).
