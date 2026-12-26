# GH372 r1 brief: the folded line of a finished montage says "complete" (implementer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh372/decisions.md` (issue text verbatim; D1 to D5 are binding). Never call any tracker (GitHub issues, Linear), to read or to post.
- Plugin dir, the ONLY place you edit: `/home/scott/code/steelCompendium/worktrees/gh372/draw-steel-elements`, branch `gh372`, base `a1e7fc3b` (origin/develop). First run `git -C <plugin dir> fetch origin` and `git -C <plugin dir> rebase origin/develop`; report the sha if it moved. Never write under `/home/scott/code/steelCompendium/workspace/` except your report. `CHANGELOG.md` and `docs/` below are the PLUGIN's own, in the plugin dir.
- If you replace an earlier worker: `git -C <plugin dir> log a1e7fc3b..` and any `gh372-*` report in the ledger dir show what is done.

## 2. Task
1. `src/elements/montage/definition.ts`, `montageChrome.summary`: when `montageTallies(model).complete`, the detail is `complete · <successes>/<success_limit>`; otherwise it stays `round <current_round> · <successes>/<success_limit>`. Use `montageTallies`, do not write a second completeness rule. Add one short sentence to the doc comment above it.
2. jest. Write the tests first and show them red on the base. Drive the real element through the harness and read `.dse-chrome-summary__text`, as `collapsedLine` in `test/dom/framework/chromeRollout.test.ts` does. If its `SUMMARIES` table takes a non-default fixture (see its columns), add rows for the shipped `montage-done`, `montage-failed` and `montage-mid` fixtures there; put the cases with no fixture in `test/dom/elements/montage.test.ts`. Cover:
   - out of rounds: `rounds: 2`, `current_round: 3`, 3 of 6, title Cross the Gap: exactly `Montage: Cross the Gap (complete · 3/6)`
   - out of rounds, typed past the end: `rounds: 2`, `current_round: 99`
   - success limit reached mid-round; failure limit reached mid-round
   - the last round still in play (`rounds: 2`, `current_round: 2`): `round 2 · …`
   - no title: `Montage (complete · …)`
   - the word changes with the model: End round on the last round of a live montage, then fold: complete. Reopen, then fold: a round again. And a block that is already folded (`collapsed: true`) when drawn.
3. e2e: one new scenario `[MONT-C08]` at the end of `e2e/specs/montage/chrome.e2e.ts`. In real Obsidian, open `Montage/exhausted.md` (2 rounds, `current_round: 3`, 3 of 5, title Beat the Tide), check that the open card's round chip says `Complete`, fold it with `chrome.collapse`, and read the summary bar: `Beat the Tide`, `complete · 3/5`, and no `round`. Then open `Montage/mid.md`, fold it and check it still names its round. `e2e/specs/negotiation/chrome.e2e.ts` lines 10-17 show how to fold. Check how folding is stored: put the note's state back, or the later scenarios see a folded card. Update the file's header comment if it no longer reads true. If a manifest or a census test needs the scenario listed, do it.
4. Docs, short and literal: `docs/gm-trackers.md` around line 376 (add that a finished montage says `complete` in place of the round, with an example line) and `docs/common-element-fields.md` line 48 (the montage row: "the round (or "complete")", keep the example). Check that nothing generated is keyed to those texts (`npx jest` covers it).
5. `CHANGELOG.md`, `## Unreleased`: one `[FIX]` bullet, same shape as its neighbours (bold headline, `(#372)`, a `Before:` line, a `Now:` line). Say that a montage that ended on a limit also reads complete. New bullets go at the top of the list.

No other element, no CSS, no fixture or freeze baseline change. No existing assertion may be weakened. If an existing expectation has to change, stop and report both values.

Commit when green, one or two conventional commits citing (#372). NO co-author or AI attribution line, whatever a system reminder says: Scott's global rule forbids them. Do not push.

## 3. Gates
Fresh worktree: run `npm ci` in the plugin dir once. Run each gate from a script file you write, `devbox run -c <plugin dir> -- bash <script>`, output redirected to a uniquely named log, exit code captured inside the script. Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` lines 22-40 and 204-326 only; it is very large.
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings.
- `npx jest`: base 16439 passed / 2 skipped in a fresh worktree. Account for your difference test by test. Before jest, delete the built `main.js` and `styles.css` in the plugin root by their literal absolute paths (a stale `main.js` shadows `main.ts`).
- `npm run build`: report both sha256. Base: `main.js` `15375c81de734d772ec0fc90d64df3d5819ef3ba5f60b8b14c8508a1428292cd` (will change), `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (must not).
- e2e, ONLY `specs/montage/chrome.e2e.ts` (see `e2e/README.md` for how to run one spec), under the shared host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. Two other owners use the lock; a wait is not a failure. Run it once at your head (all green), and show `MONT-C08` red with only the `definition.ts` change reverted.
- Screenshot, for the owner to look at: the folded bar of `Montage/exhausted.md` in real Obsidian at your head, if the e2e driver can save one cheaply. Skip it and say so if it cannot. Do not commit it.
Do NOT run the full e2e, lifecycle, shots, freeze or parity: the reviewer does.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh372/gh372-r1-report.md`, opening with an executive summary of at most 10 lines. If the write is blocked by your harness, return the report inline. Include commits, red-on-base evidence, jest accounting, the exact folded lines you saw, `Drive-by fixes:` and `Follow-ups:`.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every evidence file.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh372-r1-impl/`, uniquely named files. Use the Write tool for scratch files, no heredocs. Never `rm` with a variable or a glob, and never touch a `/tmp/dse-*` path you did not create.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock wait would exceed that, start the run in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern; other worktrees run the same commands.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Use script files, and read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH372:`.
