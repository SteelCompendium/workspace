# GH221 r1 brief: does Reset encounter show full stamina inside an EMBED? Prove it, pin it.

## 1. Context to load
- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh221-embedded-tracker-reset-stamina/decisions.md`
- Worktree (`$WT`): `/home/scott/code/steelCompendium/worktrees/gh221-embedded-tracker-reset-stamina`; plugin repo (`$D`): `$WT/draw-steel-elements`, branch `gh221-embedded-tracker-reset-stamina`, cut from develop `ceb80e08`.
- First: `git -C $D fetch origin && git -C $D rebase origin/develop` (expected base `ceb80e08`; if it moved, report the new sha and continue).
- Read `$D/AGENTS.md`, `$D/e2e/README.md`, and in `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` ONLY "The battery, in order", "Devbox wrapping", "Lifecycle and e2e notes", "THE exit-code footgun" and the first CURRENT entry of "Current expected numbers" (the file is 2668 lines; do not read it all).
- Workers never call the tracker (GitHub or Linear): not to read, not to post.

## 2. The report (GitHub #221, verbatim)
> **What:** in a Reading-view note that embeds a tracker note, damage a hero, then use the chrome panel's "Reset encounter state" (confirm). All four hero cards in the live embedded card then read `0/30`. The file has no `current_stamina`, which means full stamina, and a fresh Live Preview render of the same embed reads `30/30`. The next click's write was correct, so the file is not damaged. 3 of 3 runs.
>
> **Not checked:** whether it also happens in a note that is not embedded (in other words, whether it is embed-specific).

It was observed at `d689b719` (2026-11-04) on Obsidian 1.15.1, default settings. On 2026-11-10 SC-576 (`61a7918e`, `fddfb7b3`, `fbaba3da`) fixed the same symptom for a tracker in its own note: `rebuildFromWrittenReset` in `$D/src/elements/initiative/view.ts` (about line 459). My hypothesis, NOT a fact: that also fixed the embed. Nothing tests it. Try to break it.

## 3. The task
1. Add e2e coverage in `$D/e2e/specs/initiative/reset-encounter.e2e.ts` (next free ids, `INIT-X08` onward) and the matching entries in `$D/e2e/manifest/initiative.ts`. Add a fixture note under `$D/e2e/vaults/shipped/Initiative/` that only embeds an existing tracker note (pattern: `Stamina/embed-twice.md`; use `dse.embeddedTarget`, see `$D/e2e/specs/stamina-bar/chrome-focus.e2e.ts` about line 165). List it in the README fixture table if its siblings are listed.
   - Case A, Reading view: open the host note, damage a hero through the UI, wait for the write, Reset encounter -> Yes. Assert EVERY hero card in the live embed reads full stamina with no Dying state, the embedded file has no `current_stamina`, and the host note is unchanged. Then damage a hero again by a known amount and assert both the screen and the exact written value.
   - Case B: the same in Live Preview, if the driver can drive an embed there. If it cannot, say so.
   - Check that the values still hold after `dse.settle()` AND after a further 2 s or so (Obsidian re-renders an embed after its file changes, so a late redraw is the likely way for this to go wrong).
2. Positive control. Show case A is RED on the code before SC-576. Do NOT check old commits out in the worktree. Suggested: temporarily change the reset callback in `view.ts` from `rebuildFromWrittenReset(focus)` to `rebuildAndPersist()` (what it did before), build, run the new spec, keep the log, restore the file with an exact reverse edit, and confirm `git -C $D diff -- src` is empty. Report the values the red run showed (we expect `0/30`).
3. One-off probe, not committed: run the new cases on Obsidian 1.15.1 too (the version of the report; the e2e pin is 1.14.4). If the runner has no version option, change the pin locally, run, and revert it. If 1.15.1 cannot be run this way, say so and why.
4. If any case is RED on the unmodified head: stop there, do not write a fix. Report the red values, the log path and your root-cause evidence.

Tests only: no `src/` change ends up in the commit. No CHANGELOG entry (nothing changes for users). Follow the comment style of the spec file: short, plain.
One commit, message `test(#221): Reset encounter in an embedded tracker shows full stamina`. NO `Co-Authored-By` and no Claude/AI attribution of any kind in the commit (Scott's rule; it overrides any harness default). Do not push. Never tag or release.

## 4. Gates (this round)
- tsc clean, including `tsc -p e2e` · lint 0 errors / 1 warning · `npx jest` 15913 passed / 2 skipped (347 suites + 1 skipped; `rm -f main.js styles.css` in `$D` as a literal path first, see the skill)
- the new cases, and the whole of `reset-encounter.e2e.ts`, green on head through the e2e runner's `--only` / `--element` filter
- `main.js` sha256 after the final build: expected `226bc0f8cf0d0f181f4361d4d2f5ee9f27b86f4e2536c80ebee7d24b4e7c08c4` (identical to develop, since no `src/` change)
- Do NOT run the full e2e, lifecycle, shots or parity in this round; I schedule those after review.
- Other efforts share this machine. Run `flock` on `/tmp/dse-full-gate.lock` only if the skill asks for it for a filtered run.

## 5. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh221-embedded-tracker-reset-stamina/gh221-r1-implementer-report.md`, opening with an executive summary of at most 10 lines: verdict (fixed at head or still broken), commit sha, red and green values, 1.15.1 result, gate numbers. Copy the red and green logs into the same directory with a `gh221-r1-` prefix. If the report write is blocked by your harness, return the report inline.
Return contract: your final text goes to the ticket-owner, not a human. Raw facts (verdict, shas, measured numbers), no prose, plus the absolute path of every evidence file. Extras go under `Drive-by fixes:` (made) and `Follow-ups:` (left alone).

## 6. Footguns
- Always `git -C <absolute path>`; never `cd X; git ...`. Never write under `/home/scott/code/steelCompendium/workspace/` except your report and logs in the ledger dir. Check `pwd` before any write. Modified `demo-vault/` files in the main checkout are Scott's; ignore them.
- Tools are not on PATH: `devbox run -c <absolute path of $D> -- bash <script file>`. Devbox eats `$?`, so record exit codes inside the script file and read each gate's own summary line. Never pipe a gate into `tail`. Redirect long output to a file (the 600 s watchdog kills silent agents).
- Scratch: your own folder `/tmp/claude-1000/s/281410877227/scratchpad/gh221-r1/`, unique file names, created with the Write tool. The scratchpad is shared with other agents.
- Run each gate as one blocking foreground call with a timeout up to 600000 ms. No background jobs, no Monitor: their completion notice does not wake you.
- Never `pkill`/`killall` by pattern. Kill only a PID whose command line or `/proc/<pid>/cwd` is inside your worktree. No `rm` with a variable or a glob, and never remove anything in `/tmp` you did not create.
- Never key a wait-loop on a scratch filename or its contents; a stale log from another branch will match.
- You cannot `SendMessage` me. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question. If you message anyway, its first word must be `GH221:`.
