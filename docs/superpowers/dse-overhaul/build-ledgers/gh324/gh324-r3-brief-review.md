# gh324 r3 — independent adversarial review

Read `gh324-brief-common.md`, the ledger `gh324-decisions.md` (D1 to D10 are the spec) , `gh324-r1-implement.md` and `gh324-r2-implement.md`. You wrote none of this code. Review the branch head against `origin/develop`. Execute and probe in real Obsidian; do not only read. Fix nothing, commit nothing on the branch. Work in your own checkout: `git clone /home/scott/code/steelCompendium/worktrees/gh324/draw-steel-elements <your scratch folder>/dse`, `git -C <that> checkout --detach <head>`, `npm ci` there; never push.

## The two ways this change can do harm
1. **It weakens the gate.** A check that used to make a scenario fail no longer does: a list converted to the new type that loses pushes, a throw that became a non-throw, a message that changed, an exit code. Diff every converted line mechanically (a script that maps new forms back to old forms and compares with develop is best) and account for all of them. A forced failure of each kind must still give exit 1 and the same message.
2. **It changes green runs.** Extra delay, focus or paint effects of a screenshot in a passing scenario (swallowed failures take pictures and hold commands), a scratch dir kept after a green run, a hang.

## Then: does it do what the issue asks?
- Force failures of your own choice, different from r1's: at least one `expect`, one `waitFor`, one hand-written throw, one pushed text, one page error in `t.ev`, one plain TypeError, two failing cells, one failure whose cleanup writes files without CDP, one while a hover preview is open, one in a scenario with a popout. LOOK at each PNG and say whether it shows the failing state.
- Matching by message text: find a real scenario where the final message does not contain the first one (cut, reworded, wrapped), or where a short message is contained in another by accident (wrong picture chosen).
- A hold and a screenshot that hangs or fails; the CDP socket closing during the hold; SIGINT during the hold; Obsidian killed during the hold: exit code, message, no leftover process.
- Break the module at least 8 ways and say which jest test catches each.
- Are there failure sites left that still get only the end shot although a picture was possible? List them.
- Docs and comments: true, short, in the right place?

## Gates
tsc, lint, `lint:review`, jest, `--check-parts` yourself; the two sha256 after a build. Check r1's logs and exit codes for the full lifecycle and e2e; do not repeat those in full. Single scenarios as needed.

## Report
`gh324-r3-review.md` in the ledger dir. Verdict LAND or FIX; findings by severity with file:line, failure scenario, prescribed fix; gate numbers; what you did not verify.

## Added by the owner after r2
- Head to review: `3aa7d9e2` on develop `2ed07425`. Logs of the final gates: `evidence/gh324-r2-*.log`.
- r2 moved WHEN 11 scenarios judge a trial's record (inside the trial, before its cleanup). Check each one: does the judge see the same finished record as before, are all fields filled at that point, does a throw in the judge or the cleanup report the same cell and go on to the next, and can a trial now report success without having judged (early return, retry in G-S91)?
- Accepted limit, do not report it again: a value recorded in an early step of a multi-step trial (G-S83 form, G-S87, G-S91) is pictured at the end of the trial.
- The matching rules in `lifecycle-fail-shots.mjs` (shared picture without a command in between, retake on the same words, `listed`, `also`) grew over two rounds. Look for a simpler rule set that gives the same results; say plainly if it is more than the job needs, and what you would cut.
- r2's lifecycle ran while the host load was 18 at the start; judge whether that hides anything.
- When a failed scenario leaves a modal open (G-S1 has no cleanup), does the next scenario fail because of it? Force it once: `--only=G-S1,G-S2` with G-S1 broken. Same on develop? Give the exact result.
