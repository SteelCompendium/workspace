# SC-719 round 3 brief: independent adversarial review of the hover-slice fix and the G-S112 change

You are an independent reviewer. You did not write this code. **Execute and probe; do not just read.** You change no
tracked file and commit nothing; temporary probe edits are fine if you revert them and leave the submodule git-clean
at the head sha below with `main.js` rebuilt from the clean tree.

## 1. Context loading

1. Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-decisions.md` (rulings 1-7 define what was asked).
2. Same dir: `sc719-r1-investigation-report.md` (executive summary, Q3, Q4: the two measured Obsidian slices and the
   mixed-line-ending defect) and `sc719-r2-implement-report.md` (executive summary; the implementer's claims are
   claims, verify them).
3. The diff under review: `git -C /home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements diff 060eff11..HEAD`
   (expected head: see section 7). Files: `src/framework/host/ReadingModeBlockHost.ts` (`cardLinkLine`),
   `test/dom/framework/reading-mode-host-crlf-hover.test.ts`, `visual-harness/obsidian-lifecycle.mjs` (G-S112, the
   version exposure, the `DSE_LIFECYCLE_ASAR` pin), `CHANGELOG.md`, harness docs.
4. `/home/scott/code/steelCompendium/workspace/.claude/orchestrate/PROJECT.md` section 8 (footguns).
5. The gate skill `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` is very long: grep it
   for `G-S112`, `SC-619`, `tail --pid`; do not read it whole.
6. Reusable probe material from round 1 (read-only): `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r1-investigate/`
   (`r1-probe.diff`, `r1-probe-fixtures.js.txt`, `r1-probe-scenario.js.txt`: 24 hover / embed shapes with byte checks).

Worktree: `/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover`; plugin submodule at
`…/draw-steel-elements`, branch `sc719-gs112-crlf-hover`, based on develop `060eff11` (develop moved during round 2; docs and .gitignore only). Do not rebase, push, tag or
release. **Workers never call the tracker** (no Linear, no GitHub issues, no `gh`). Never write under
`/home/scott/code/steelCompendium/workspace/` except your report. The main checkout's `draw-steel-elements` has Scott's
uncommitted demo-vault edits: leave them alone, do not report them.

Installed Obsidian app packages: `~/.config/obsidian/obsidian-1.15.1.asar` (old slice: a CRLF note's heading-hover part
starts with a stray LF) and `obsidian-1.16.1.asar` (new slice: it starts with the CRLF line break). `minAppVersion` is 1.13.0.

## 2. What to establish

The governing instruction, verbatim from the ledger:

> If it is a product bug, fix the product and keep the scenario honest; do not weaken the scenario to get green.

**A. The product fix is correct and safe on BOTH slices.** This code decides which block in a user's note a hover-card
write lands in. A wrong alignment is a write into the wrong counter; that is the failure to hunt.

- Try to construct a note where the new "as-is first, then drop the LF" order aligns the WRONG reading: parts made of
  repeated identical lines, blank-line runs, a fence whose body lines equal the fence line, two adjacent identical
  sections, a heading directly followed by an identical heading, a part with only one non-blank line, trailing blank
  lines, a hover whose cache is stale (heading moved / deleted / renamed from outside while the preview is open).
  Probe the promising ones in real Obsidian on both 1.15.1 and 1.16.1, and by jest for the rest.
- Refusal parity: every case that was refused before the change (twin with two same-named headings, cache pointing at
  another section, block changed on disk) must still be refused with exactly one Notice and nothing written, on both
  versions. Confirm no previously-refused case now saves.
- Integrity probes (this writes into user files): content above and below the written block is byte-identical; two
  identical counters do not cross-talk; a note hand-edited from outside while the hover is open is refused, not
  overwritten; line endings outside the written block are preserved line by line.
- Re-run the round-1 shape matrix (or its high-value subset: CRLF twin RV/LP/`#Other`, first-line heading, no-gap,
  block id, embeds, CR-only, mixA, mixA single, mixC, mixB, mixD) on the fixed bundle on BOTH versions; no shape may
  write the wrong counter, and mixA / mixC must now save on 1.16.1 and still save on 1.15.1.
- Live Preview and Reading view both.

**B. The scenario is honest.** Read the new G-S112 precondition and phase (h).

- It must fail if Obsidian's slice is anything other than the known one for the running version. Mutation-test it: feed
  it the other version's head (or flip the comparison) and confirm it goes red; confirm it cannot pass vacuously
  (for example a null head, or a version string that fails to parse).
- With the product fix reverted (pre-fix `ReadingModeBlockHost.ts`, new harness), (h) must be red on 1.16.1 and
  (a)-(d),(g) red on 1.15.1 if the whole SC-619 branch is removed. Measure it; do not take the implementer's logs for it.
- Every outcome assert for (a)-(g) is unchanged from develop (diff them).
- `DSE_LIFECYCLE_ASAR`: an absent version fails loudly; the semver compare orders 1.9.9 < 1.16.1 < 1.16.10; the
  version the scenario sees is the version actually launched.

**C. The jest suite really runs both slice models** (not one model twice), and the 1.16 model matches the measured
1.16.1 slice byte for byte for the fixtures used (compare the model's output with a runtime capture).

**D. Gates, re-run by you:** `npm run tsc`, `npm run lint`, `npx jest` (compare with the implementer's numbers),
lifecycle part 7 `--only=G-S108,G-S112,G-S115` on 1.16.1 (default) and with `DSE_LIFECYCLE_ASAR=1.15.1` (expected 3/3
each). The other six lifecycle parts and the full e2e are not yours this round.

**E. Docs and comments** state both slices correctly and no comment still presents the 1.15 slice as the only one in
the touched files. The CHANGELOG bullet is true and plain. No AI attribution or co-author trailer in any commit
(`git log --format=%B 060eff11..HEAD`).

## 3. Command shapes

Node and npm are not on PATH. Script FILES (Write tool, in your scratch folder) run as
`devbox run -c /home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements -- bash <script>`;
each script redirects to a uniquely named log and appends `RC=$?` itself (devbox eats `$?`; a pipe into `tail` hides
failures). Never `cd` in a compound command. One blocking foreground call per run; if the tool moves it to the
background, poll YOUR OWN pid (`readlink /proc/<pid>/cwd` inside your worktree) with
`timeout 100 tail --pid=<pid> -f /dev/null`, then read the log. No background jobs, no Monitor. A single-scenario
lifecycle run takes about 65 s and needs no host lock.

## 4. Findings format

By severity (CRITICAL / HIGH / MEDIUM / LOW / INFO), each with file:line, a concrete failure scenario (the note bytes
and the steps), what you measured, and a prescribed fix. Say "not measured" where you did not measure. A finding
without a measurement is INFO at most.

## 5. Report and return contract

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-r3-review-report.md`,
opening with an executive summary of at most 10 lines: verdict (APPROVE / APPROVE WITH FIXES / REJECT), counts by
severity, the gate numbers you measured. If the write is blocked by your harness, return the report inline.

Your final text goes to the ticket-owner, not a human: raw facts only (verdict, findings by severity one line each,
measured gate lines with real exit codes, head sha reviewed), plus the absolute path of every evidence artifact. End
with `Follow-ups:` for anything out of scope you noticed.

## 6. Footguns

- Scratch: ONLY your own folder `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r3-review/` (create it; unique names).
- Never key a wait-loop on a scratch filename or its contents: scratch dirs are pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it: the 600 s stream watchdog kills silent agents.
- Never `pkill`/`killall` by pattern; never `rm -rf` a `/tmp` glob such as `/tmp/dse-obsidian-lifecycle-*`. Kill only a
  PID whose `/proc/<pid>/cwd` is inside your worktree; delete only literal paths you created; no `rm` with a
  shell-variable target.
- `git -C <absolute path>` for every git command; never `cd X; git …`.
- You cannot `SendMessage` me: a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the
  TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with `STATUS: NEEDS_CONTEXT`
  and the question in your report; I see your completion notification and will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be the ticket key (`SC-719:`).
- You cannot spawn agents.

## 7. Head under review

Head `b53ea027` (4 commits on develop `060eff11`): `cf83c2c5` fix(hover), `84fd8428` test(lifecycle), `118b835b` docs,
`b53ea027` test(lifecycle) correction to (h). Implementer's numbers: jest 15587 passed / 2 skipped (baseline 15560 / 2,
+27); tsc clean; lint 0 errors / 1 warning; `lint:review` 0 errors / 42 warnings; lifecycle 64/64 on 1.16.1 over seven
parts; part 7 with `DSE_LIFECYCLE_ASAR=1.15.1` 3/3. Implementer evidence (read-only):
`/tmp/claude-1000/s/064837149387/scratchpad/sc719-r2-implement/`.

## 8. One behaviour change the owner wants probed hard (priority)

The implementer reports a side effect of the fix: **a CRLF note converted to LF from outside while its heading hover is
open now SAVES on + (no Notice) on both slice models; before the change it was refused until the preview was
reopened.** The new code comment says the card reads the note "from the card's CRLF snapshot". Establish in real
Obsidian, on 1.15.1 and 1.16.1, from the note's bytes on disk after the +:

- Does the write keep the outside conversion (the note stays all-LF), or does it put the stale CRLF snapshot back
  (the outside change is overwritten)? Which text is the write built from: a fresh read of the file, or the snapshot?
- The reverse: an LF note converted to CRLF from outside while the hover is open.
- The conversion plus a second outside edit in the same save (a line added above the heading; the counter's value
  changed from outside; the twin's value changed): each must be refused or must write into the fresh text without
  losing the outside edit. Any case where an outside edit is lost is at least HIGH.
- The twin case: after the conversion, does + still land in the hovered counter and not the twin?

If the save is built from fresh file text and keeps the conversion, say so with the bytes; that makes the change an
improvement and it only needs its CHANGELOG / comment wording checked. If it overwrites the outside change, prescribe
the fix (for example: keep refusing when the snapshot's line endings differ from the file's).
