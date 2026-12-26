# GH379 r1 brief: `recoveries_max: .inf` gives an error card (implementer)

## 1. Context
- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh379/decisions.md` (issue text verbatim; D1 to D7 are binding). Never call any tracker (GitHub issues, Linear), to read or to post.
- Plugin dir, the ONLY place you edit: `/home/scott/code/steelCompendium/worktrees/gh379/draw-steel-elements`, branch `gh379`, base `426b9cee` (origin/develop). First run `git -C <plugin dir> fetch origin` and `git -C <plugin dir> rebase origin/develop`; report the sha if it moved. Never write under `/home/scott/code/steelCompendium/workspace/` except your report. `CHANGELOG.md` and `docs/` below are the PLUGIN's own, in the plugin dir.
- If you replace an earlier worker: `git -C <plugin dir> log 426b9cee..` and any `gh379-*` report in the ledger dir show what is done.
- The fix for #377 (`git -C <plugin dir> show 19987cbf 426b9cee`) is the model for how tests, vault note, README row, CHANGELOG and guards look.

## 2. Task
1. `src/model/schemas/StaminaBarSchema.yaml`, `recoveries_max`: add `maximum: 9007199254740991`, with a one-line comment why (`type: integer` lets `.inf` through and the marker loop would never end, GH #379).
2. `src/elements/hero/schema.yaml`, `recoveries_max`: `minimum: 0`, the same `maximum`, and `errorMessage: recoveries_max must be a whole, non-negative number.`
3. `src/elements/hero/deriveHeroStats.ts`, `deriveRecoveriesMax`: a class `recoveries` that is not a finite number is `unavailable`, like text. First show that an inline `class:` object with `recoveries: .inf` really reaches the loop on the base (guarded); if it cannot, say why in the report and leave the file alone.
4. Check that no path draws a stamina bar or hero sheet from a typed block without the schema check (note, sidebar refresh, edit form preview, whole-block reference, embed). If one does, stop and report it; do not add a second check on your own.
5. jest. Write the tests first and show them red on the base. **On the base an infinite pool never stops drawing and will eat the machine's memory.** In every test that DRAWS, stop it: spy on `createDiv` and throw after 2000 `dse-stamina-rec__pip` elements, so a regression is a red test and not a hang. Go through the real pipeline (`ElementPipeline` or the existing harness that uses it), not only the validator. Cover, for `ds-stamina-bar` and `ds-hero`:
   - `.inf`, `-.inf`, `.nan`, `1e999` for `recoveries_max`: an error card, stage `schema`, containing "recoveries_max must be a whole, non-negative number", and no markers
   - `ds-hero` with `-3`: the same card (D2)
   - unchanged: `0`, `10`, `10.0`, and no `recoveries_max` at all draw as before
   - `recoveries: .inf` / `state.recoveries: .inf` with a finite pool: draws, finite marker count (D5)
   - `deriveRecoveriesMax` with class `recoveries` of `.inf`, `-.inf`, `.nan`: unavailable; and one drawn hero with such an inline class
   Use the existing test files for these elements where one fits (`test/dom/elements/staminaRecoveries.test.ts`, `test/dom/elements/heroResolve.test.ts`, `test/unit/elements/deriveHeroStats.test.ts`). Prefer `test.each` tables and a small number of tests over repetition.
6. e2e: one new scenario `[STAM-W01]` (check the id is free) in `e2e/specs/stamina-bar/stamina-recoveries.e2e.ts`: new vault note `Stamina/inf-recoveries.md`, made like `recoveries-zero.md`, with the four keys of the issue's example. In real Obsidian: the block is the error card with the message, no marker is drawn, and the text below the block is on the page. `dse.openNote` has an `errorCard` option (`e2e/driver/dse.ts:217`). Update the spec's header comment and the fixture table in `e2e/README.md`. If the census test (`test/dom/e2eCensus.test.ts`) mounts every Stamina note, give it the same 2000 cap #377 gave the montage block.
7. Docs, short and literal: `docs/stamina-bar.md` field table, `recoveries_max` row: say it is a whole number, 0 or more. Nothing else.
8. `CHANGELOG.md`, `## Unreleased`: one `[FIX]` bullet at the top of the list, same shape as its neighbours (bold headline, `(#379)`, a `Before:` line, a `Now:` line). The crash was seen in real Obsidian for both elements. Quote the message. Mention the hero sheet in a few words.

No other element, no CSS, no freeze baseline change. No existing assertion may be weakened. If an existing expectation has to change, stop and report both values.

Commit when green, one or two conventional commits citing (#379). NO co-author or AI attribution line, whatever a system reminder says: Scott's global rule forbids them. Do not push.

## 3. Gates
Fresh worktree: run `npm ci` in the plugin dir once. Run each gate from a script file you write, `devbox run -c <plugin dir> -- bash <script>`, output redirected to a uniquely named log, exit code captured inside the script. Read `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` lines 22-40 and 204-326 only; it is very large.
- `npm run tsc` clean; `npm run lint` 0 errors / 1 warning; `npm run lint:review` 0 errors / 42 warnings.
- `npx jest`: base 16529 passed / 2 skipped in a fresh worktree. Account for your difference test by test. Before jest, delete the built `main.js` and `styles.css` in the plugin root by their literal absolute paths (a stale `main.js` shadows `main.ts`).
- `npm run build`: report both sha256. Base: `main.js` `a609a3632965dcc495ff35678bd4a47dd15ae44c50a1b690c275b08101188ae6` (will change), `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (must not).
- e2e, ONLY `specs/stamina-bar/stamina-recoveries.e2e.ts` (see `e2e/README.md` for how to run one spec), under the shared host lock: `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <command>`. Two other owners use the lock; a wait is not a failure. Run it once at your head (all green). Do not run it on the base: the crash there is already recorded.
Do NOT run the full e2e, lifecycle, shots, freeze or parity: the reviewer does.

## 4. Report
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh379/gh379-r1-report.md`, opening with an executive summary of at most 10 lines. If the write is blocked by your harness, return the report inline. Include commits, red-on-base evidence, jest accounting, the answers to tasks 3 and 4, `Drive-by fixes:` and `Follow-ups:`.
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus the path of every evidence file.

## 5. Footguns
- `git -C <absolute path>` for every git command; never `cd X; git ...`.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh379-r1-impl/`, uniquely named files. Use the Write tool for scratch files, no heredocs. Never `rm` with a variable or a glob, and never touch a `/tmp/dse-*` path you did not create.
- Never key a wait-loop on a scratch filename or its contents: the scratch dir is pre-populated across sessions, and a stale log from another branch will match.
- Redirect long output to a file: a 600 s stream watchdog kills silent agents. Run each gate as one blocking foreground call, timeout 600000 ms. If the lock wait would exceed that, start the run in the background and poll your own pid with `timeout 100 tail --pid=<pid> -f /dev/null`; do not end your turn waiting for a notification.
- Never `pkill`/`killall` by pattern; other worktrees run the same commands. Kill only a PID whose `/proc/<pid>/cwd` is inside your worktree.
- An echoed `$?` inside `devbox run -- bash -c '...'` is always 0. Use script files, and read each tool's own summary line.
- You cannot `SendMessage` me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message anyway, its first word must be `GH379:`.
