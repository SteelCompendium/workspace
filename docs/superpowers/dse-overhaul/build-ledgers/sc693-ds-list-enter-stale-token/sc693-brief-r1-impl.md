# SC-693 r1 implementation brief

You are the r1 implementer for SC-693. Your final text goes to the ticket-owner, not a human.

## 1. Context loading

- Read first, in full: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc693-ds-list-enter-stale-token/sc693-decisions.md`
  (R1 = the ticket text, O1-O6 = the owner calls you implement). R2 (Scott's (a)/(b) choice) is PENDING;
  implement O1 as written and keep the policy in one isolated function.
- Then read MEDIUM-1 and MEDIUM-2 (and the "Brief sections, checked" part for the probe shapes) in
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc682-ds-list-picked-row/sc682-r2-review-report.md`.
  The SC-682 r1/r3 reports in the same dir show how that round wrote its e2e tests.
- **Workers never call the tracker** (Linear) — not to read, not to post.
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token`. Plugin:
  `.../draw-steel-elements` on branch `sc693-ds-list-enter-stale-token`, cut from `develop` @ `e783b068`.
  Superproject at `694281bb`. Before starting: `git -C <plugin path> fetch origin` and confirm
  `origin/develop` is still `e783b068`; if it moved, rebase onto it and say so.
- Verify `pwd`/paths before any write. Use `git -C <absolute path>` for every git command, never `cd X; git …`.
- The main checkout `/home/scott/code/steelCompendium/workspace` is shared global state: never edit there. Its dse
  dirt (`demo-vault/Welcome.md`, untracked `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault;
  ignore it. Any workspace-level file you touch (e.g. `CHANGELOG.md`) lives in YOUR worktree's superproject at
  `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token/CHANGELOG.md` — never under `workspace/`.
- Read `/home/scott/code/steelCompendium/worktrees/sc693-ds-list-enter-stale-token/draw-steel-elements/AGENTS.md`
  (if present) and the `dse-verify` skill at `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`.

## 2. The task

Ticket text (R1, verbatim from the ledger):

> Expected: a pick writes over the token as it is in the note at the moment of the pick, or writes nothing.

Implement O1-O5 from the ledger in `src/authoring/suggest.ts` (`DsElementSuggest.selectSuggestion`), and in
`src/authoring/schemaSuggest.ts` only if O4's red test proves the same window there. Order:

1. **Red first.** Write the e2e tests (O5) and the jsdom tests, run them on the unmodified `e783b068` src, record
   the red output (a log file), then implement. The reviewer will re-check vacuity against `e783b068`.
   - Fast-typing forms, Live Preview and Source: (i) `/dssta`, wait for the list, then `m`+Enter in one
     `performActions` with no pause → expected under O1: Stamina bar block written over `/dsstam`, no stray `m`
     line, no list on screen (sample over ~1.5 s, including the field-name list), no Notice, no page error;
     (ii) `/ds`, wait for the list, then `stam`+Enter in one burst → Stamina bar (the fresh first row), no stray
     `stam`; (iii) a burst whose fresh query matches nothing (e.g. `/ds` then `zzzq`+Enter) → nothing written,
     the token left as typed, no list stuck on screen. Assert exact note text.
   - External-edit forms (MEDIUM-2): token shifted one line up/down by a page-side `editor.replaceRange` / by
     `app.vault.process` / by a second pane on the same note, then Enter at once → block written at the token's
     current position with every user character preserved (exact note text), no `RangeError`, no list left up.
   - O4: in-block key list (e.g. inside a fresh `ds-stam` block type `max_sta`, wait, then `m`+Enter burst).
     Red → fix with the same guard; green → report the measurement, no code change.
   - The settled case (pause ≥ 1.5 s before Enter) and every existing `/ds` test stay green.
2. Implement. Keep the policy decision in ONE small pure function (input: stored context, fresh trigger result,
   picked item, fresh suggestions; output: write {item, range} | nothing) with jsdom unit tests per branch.
   `this.close()` in a `finally`. Do not change what the unchanged-token path writes (scaffold bytes identical).
3. Docs: a `## Unreleased` bullet in the plugin `CHANGELOG.md` and in the workspace `CHANGELOG.md` in YOUR
   worktree's superproject, plain user language ("Pressing Enter right after typing a `/ds` name now inserts the
   block you typed…"). Commit after every coherent step. Commit the superproject pointer bump too
   (two-commit rule), message style as recent commits (`fix(SC-693): …`). No co-author / AI trailers.
4. Report `Drive-by fixes:` and `Follow-ups:` separately. Do not expand scope (O6).

## 3. Gates (the `dse-verify` skill; numbers CURRENT at dispatch, dse `develop` @ `e783b068`)

tsc (incl. `tsc -p e2e`) and lint clean · jest **14991 passed / 1 skipped** with the shots cache (2 skipped and one
fewer passed without it), plus your new tests · lifecycle **64/64** (run as the skill's `--only` parts) ·
e2e full run **`OBSIDIAN-E2E done: 929/950 ok, 0 failed, 21 known-bug, coverage: 540/540 pairs`** plus your new
tests (report the new totals; must be `0 failed` and `coverage: Y/Y`) · shots **636**, freeze **280/280**,
parity **0 / 0 / 24** may CARRY if built `styles.css` is byte-identical to a clean `e783b068` build and no CSS /
rendering file is touched (report both sha256s); otherwise run them. No freeze rebaseline is expected.

## 4. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc693-ds-list-enter-stale-token/sc693-r1-impl-report.md`.
It must open with a ≤10-line executive summary. If the write is blocked by your harness, return the report inline.

## 5. Return contract

Final text: raw facts, no prose — verdict, plugin sha, superproject sha, measured gate numbers, red-on-base log
path(s), the O4 measurement, `Drive-by fixes:`, `Follow-ups:`, and the filesystem path of every evidence
artifact (logs, reports).

## Footguns (all apply)

- Devbox: `devbox run -c <abs plugin path> -- bash <script-file>`; never `cd` inside a compound command; devbox's
  `sh` wrapper eats `$?`/`$PIPESTATUS` and `| tail` eats failures — record exit codes from a script file and read
  each gate's own summary line.
- Run each gate as ONE blocking foreground call, output redirected to a uniquely named log file (lifecycle/e2e
  split into parts to stay under the 600 s tool timeout). No `run_in_background`, no `Monitor`, no waiting for a
  notification — it never comes. If a gate must run in the background, poll its own log/exit-code file.
- Scratch: a private subfolder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r1-impl/`
  with uniquely named scripts and logs; create files with the Write tool. Never key a wait-loop on a scratch
  filename or its contents — the dir is shared across sessions and branches.
- No `rm` with a variable target, no glob `rm`, never `rm -rf` any shared dir (`.superpowers/`, `/tmp/dse-*`).
  Delete only a literal path you created.
- Never `pkill`/`killall` by pattern. Kill only a PID whose cwd (`readlink /proc/<pid>/cwd`) or command line is
  inside your worktree.
- `npm ci` if `package.json`'s obsidian version changed under a rebase. If `token-coverage.test.ts` goes red on
  a doc-path mismatch, compare the worktree's `D3-token-map.md` with the main checkout's and use
  `DSE_TOKEN_MAP_PATH` — not a code defect.
- You cannot `SendMessage` me. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question in
  your report; I will resume you. If you ever do send a message, its first word must be `SC-693:`.
- ⛔ Never create a tag or release on `draw-steel-elements`. Never push; the dispatcher lands.
