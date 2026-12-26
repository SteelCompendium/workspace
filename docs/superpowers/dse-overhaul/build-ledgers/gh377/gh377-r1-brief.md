# GH377 r1 brief: a montage limit of `.inf` reads as "no limit set" (implementer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh377/decisions.md` (issue text verbatim; D1 to D6 are binding). Never call any tracker (GitHub issues, Linear), to read or to post.
- Plugin dir, the ONLY place you edit: `/home/scott/code/steelCompendium/worktrees/gh377/draw-steel-elements`, branch `gh377`, base `53d5ae53` (origin/develop). First run `git -C <plugin dir> fetch origin` and `git -C <plugin dir> rebase origin/develop`; report the sha if it moved. Never write under `/home/scott/code/steelCompendium/workspace/` except your report. `CHANGELOG.md` and `docs/` below are the PLUGIN's own, in the plugin dir.
- If you replace an earlier worker: `git -C <plugin dir> log 53d5ae53..` and any `gh377-*` report in the ledger dir show what is done.

## 2. Task
1. `src/elements/montage/model.ts`, `readAs`: a number that is not finite is the key's default, for all six keys, in one place. Keep the round rules as they are. Correct the doc comment above it, which now says this only of the round keys. Check that a write still gives back the typed `.inf` / `.nan` while the montage has not changed that value (`typedNumber`, `setNumber`), including after another control writes.
2. Check whether the Set limits window or any other control can put a non-finite number into the model (`savedLimit`, `ConfigModals.ts`). If it can, fix it the smallest way; if it cannot, say why in the report and change nothing.
3. jest. Write the tests first and show them red on the base. **On the base an infinite limit never stops drawing and will eat the machine's memory.** In every test that DRAWS a card, stop it: spy on the element creation (or on the track's `createSpan`) and throw after a few thousand boxes, so a regression is a red test and not a hang. Follow the file layout of the existing SC-628 / #246 tests (`test/dom/elements/montage*.test.ts` and the montage model tests). Cover:
   - parse: `.inf`, `-.inf`, `.nan` for each of `success_limit`, `failure_limit`, `successes`, `failures` read as 0; the quoted text `".inf"` and `"Infinity"` too; `1e999` typed as a number
   - drawn card, each limit alone and both: it draws, the row says `no limit set`, no slots, the tail says no limit is set, and the montage is not Complete
   - the note: a write that does not touch the limits keeps `success_limit: .inf` as typed; Set limits saved writes plain numbers for both; a tally typed `.inf` becomes 1 on the first success
   - unchanged: `6`, `"6"`, `-3`, `2.5` read as before
4. e2e: one new scenario `[MONT-W13]` in `e2e/specs/montage/wrong-values.e2e.ts`, placed after `MONT-W12` and written like it. New vault note `Montage/inf-limit.md` made the way `past-end.md` is made: `success_limit: .inf`, a finite `failure_limit`, at least one hero. In real Obsidian: the card draws, the success row says `no limit set`, a quick success writes, the note text still has `success_limit: .inf`, and the card still says `no limit set` after the redraw. Update the file's header comment. If a manifest, a fixture list or a census test needs the note or the scenario listed, do it.
5. Docs, short and literal: `docs/gm-trackers.md` field table (about line 331): the two limit rows, `0` or missing means no limit. Add that `.inf` also reads as no limit, if it fits the row in a few words. Leave the tally rows alone.
6. `CHANGELOG.md`, `## Unreleased`: one `[FIX]` bullet at the top of the list, same shape as its neighbours (bold headline, `(#377)`, a `Before:` line, a `Now:` line). Only claim that Obsidian froze if you saw it in real Obsidian (section 3).

No other element, no CSS, no freeze baseline change. No existing assertion may be weakened. If an existing expectation has to change, stop and report both values.

Commit when green, one or two conventional commits citing (#377). NO co-author or AI attribution line, whatever a system reminder says: Scott's global rule forbids them. Do not push.

## 3. Gates
Fresh worktree: run `npm ci` in the plugin dir once. Run each gate from a script file you write, `devbox run -c <plugin dir> -- bash <script>`, output redirected to a uniquely named log, exit code captured inside the script. Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` lines 22-40 and 204-326 only; it is very large.
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings.
- `npx jest`: base 16450 passed / 2 skipped in a fresh worktree. Account for your difference test by test. Before jest, delete the built `main.js` and `styles.css` in the plugin root by their literal absolute paths (a stale `main.js` shadows `main.ts`).
- `npm run build`: report both sha256. Base: `main.js` `64c6bf872fe569f921d5c3bd0bb38476a16b77643634c88ad75a91a8e7a057c7` (will change), `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (must not).
- e2e, ONLY `specs/montage/wrong-values.e2e.ts` (see `e2e/README.md` for how to run one spec), under the shared host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. Two other owners use the lock; a wait is not a failure. Run it once at your head (all green). Then once with only the `model.ts` change reverted, only `MONT-W13` selected, inside `timeout -k 10 150`: record what real Obsidian does (hang, crash, or an error). Afterwards check that no Obsidian or chromedriver process of YOUR run is left (`/proc/<pid>/cwd` or its command line inside your worktree or the temp vault your run created), kill only those by PID, and restore the change.
Do NOT run the full e2e, lifecycle, shots, freeze or parity: the reviewer does.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh377/gh377-r1-report.md`, opening with an executive summary of at most 10 lines. If the write is blocked by your harness, return the report inline. Include commits, red-on-base evidence, what real Obsidian did on the base, jest accounting, the answer to task 2, `Drive-by fixes:` and `Follow-ups:`.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every evidence file.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh377-r1-impl/`, uniquely named files. Use the Write tool for scratch files, no heredocs. Never `rm` with a variable or a glob, and never touch a `/tmp/dse-*` path you did not create.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock wait would exceed that, start the run in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern; other worktrees run the same commands.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Use script files, and read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH377:`.
