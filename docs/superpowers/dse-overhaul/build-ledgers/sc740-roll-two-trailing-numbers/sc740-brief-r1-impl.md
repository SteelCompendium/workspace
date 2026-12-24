# SC-740 round 1: implementation brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc740-roll-two-trailing-numbers/decisions.md (rulings R1-R6).
- Work ONLY in /home/scott/code/steelCompendium/worktrees/sc740-roll-two-trailing-numbers/draw-steel-elements (branch
  sc740-roll-two-trailing-numbers, already at develop 76b5d63a). `git -C <that path> fetch origin` first; if origin/develop has moved, rebase onto it and say so.
  Verify `pwd` before any write. Never write under /home/scott/code/steelCompendium/workspace/ except your report file.
- Read that repo's AGENTS.md, and the "The battery, in order" section of
  /home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md (read by line range, the file is large).
- You never call the tracker (Linear or GitHub), not to read, not to post. Do not push.

## 2. Task
Ticket, verbatim: "A roll line like "Power Roll + Reason + 2 + 1" adds only the 1, and "Power Roll + Reason - 1" ignores the -1."
Rulings, verbatim from the ledger:
- R1 `flatBonus` is the sum of every signed number in the unbroken run at the END of the line. "+ 2 + 1" is 3, "- 1" is -1, "+ 2 - 1" is 1.
- R2 A number that is not in that end run stays ignored: "Power Roll + 2 + Agility" has no bonus. (Existing tested rule from #305, unchanged.)
- R3 Minus is accepted as hyphen "-", minus sign U+2212 and en dash U+2013. "+ -1" is -1.
- R4 A flat roll with a negative bonus shows "1d6-2", never "1d6+-2".
- R5 No other behaviour change: a single "+ N" gives exactly what it gives today, and no number at the end leaves `flatBonus` absent.

Steps:
1. Failing tests first, in test/unit/framework/roll-parse.test.ts and the ds-roll tests (test/dom/elements/roll.test.ts; put a model-level
   test where the existing ones for `parseRollModel`/flat dice live). Cover: both ticket lines; "+ 2 - 1"; "+ 2 + -1"; "2d10 - 1"; "1d6-2" (dice still {1,6});
   "Might test -1"; U+2212 and U+2013; no spaces ("Reason+2+1"); trailing spaces; R2 unchanged; `ds-roll` with `bonus:` plus a negative
   line; mode flat with `dice: 1d6-2` (total and shown text). One DOM test that an ability card (feature-roll.test.ts) with
   "Power Roll + Reason + 2 - 1" really adds 1 to the total.
2. Fix src/framework/roll/parse.ts (and its doc comments) and src/elements/roll/model.ts:80. Keep it small. No regex lookbehind.
   Check for any other place that prints or assumes a non-negative bonus and fix it if this change makes it wrong.
3. docs/rolling.md (around line 103): say that all the numbers at the end are added or subtracted, in one short plain sentence. Check
   the ds-roll part of the docs for the same claim.
4. CHANGELOG.md: a [FIX] entry in the existing Before/Now style under a `## Unreleased` heading at the top (7.0.7 is released; check
   `git log -p -S"## Unreleased" -- CHANGELOG.md` for the exact form used). End it with "(SC-740)". Mention that someone who
   added the missing number by hand must take it off, as the #305 entry does.
Commit after each coherent step (messages cite SC-740; NO Co-Authored-By or AI attribution lines of any kind).

## 3. Gates (at your final commit)
`npm ci` first (fresh worktree). Run everything as `devbox run -c <abs plugin dir> -- bash <script file>`, script and logs in your own new folder
/tmp/claude-1000/s/281410877227/scratchpad/sc740-r1-impl/ , exit code written by the script itself. Read each gate's own summary line.
Expected on the base (e3815d85, no plugin code since): tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings;
jest 15842 passed / 2 skipped plus your new tests; build clean, styles.css sha256 must stay
9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a.
Then, build FIRST (a stale main.js gives false results), and under the shared host lock:
- lifecycle: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <npm run obsidian-lifecycle …>`, 65/65, 0 failed. Split it into the seven parts
  the skill lists so each call stays under the 10-minute tool timeout. Use the pinned Obsidian version the skill names (1.15.1).
- full e2e: `… flock … npm run e2e`, last full run `1027/1034 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`.
Three other efforts share that lock, so a run can wait a long time for it. A foreground call that waits past 10 minutes is killed: start the
locked run with nohup writing a log and an exit-code file with unique names, then poll that exit-code file with short foreground calls.
Never wait for a notification: none will come. Check `uptime` before e2e; above load 15 it is unreliable. A red outside your code under load: rerun that test alone.
Shots, freeze and parity are NOT run (R6).

## 4. Footguns
- Every git command is `git -C <absolute path>`; no `cd X; git …`. No `rm` with a variable or glob. Never pkill/killall by pattern.
- Never `rm -rf` anything under .superpowers/ or a /tmp glob.
- Never key a wait-loop on a scratch filename you did not create in this run: stale logs from other branches exist.
- Redirect long output to files; a silent agent is killed after 600 s of streaming.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
- If the report-file write is blocked by your harness, return the report inline.

## 5. Report
Write /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc740-roll-two-trailing-numbers/sc740-r1-impl-report.md, opening with an executive summary of 10 lines or fewer.
Include `Drive-by fixes:` and `Follow-ups:` sections (or "none"). Your final text goes to the ticket-owner, not a human: raw facts only
(verdict, shas, measured numbers) and the absolute path of every log.
