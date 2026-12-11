# SC-691 R2 brief — finish the difficulty buttons in the Montage "Set limits…" sheet (landing-bound)

You are the implementer for the SC-691 ticket-owner. Round 1 built a mock; Scott has now approved it.
This round makes it landing-ready: rebase, two cosmetic fixes, real-Obsidian tests, docs, changelogs,
the full gate battery. An independent reviewer will then execute and probe your work.

## 1. Context loading (do this first, even if you remember round 1)

1. Decisions ledger (the whole spec; read all of it):
   `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-decisions.md`
   Round 1 brief and report, same folder: `sc691-brief-r1-mock.md`, `sc691-r1-mock-report.md`.
   **You never call the tracker (Linear)** — not to read, not to post.
2. Worktree: `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes` (superproject, branch
   `sc691-montage-difficulty-by-heroes`). Plugin submodule: `…/sc691-montage-difficulty-by-heroes/draw-steel-elements`,
   branch `sc691-montage-difficulty-by-heroes`, head `34308f70` (one commit on `a0e55f6b`).
   **Nothing is ever written under `/home/scott/code/steelCompendium/workspace/draw-steel-elements`.** The main
   checkout's dse dirt (modified `demo-vault/Welcome.md`, untracked `compendium-manifest.json` / `demo-vault/*.md`)
   is Scott's live vault and is expected; ignore it.
3. **Rebase first.**
   - Plugin: `git -C <plugin path> fetch origin`, confirm `origin/develop` is `545a4804`, rebase the branch onto it.
     If `origin/develop` is not `545a4804`, rebase onto what it is and say so at the top of the report.
   - `npm ci` again if `package.json` / `package-lock.json` changed between `a0e55f6b` and the new base.
   - Superproject: `git -C <worktree path> fetch origin`, confirm `origin/main` is `a8e7976d`, and bring the worktree's
     superproject branch onto it (the branch has no commits of its own yet; the submodule pointer showing as
     modified is expected). Read `/home/scott/code/steelCompendium/workspace/docs/worktrees-and-submodules.md`
     if the move is refused; never force, never `reset --hard` — report instead. The stale-pin footgun in §6 is why this matters.
4. Gate skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` — "The battery, in order"
   and the sections it points to for lifecycle, e2e, shots, freeze, parity and obsidian-shots. Do not read the dated history.
   Plugin `AGENTS.md` and `.repo-docs/` for the e2e conventions (manifest, coverage pairs, `knownBug`).

## 2. The rulings (verbatim from the ledger)

Scott, 2026-12-10, answering the round-1 mock and its three questions:

> sc-691: yeah this is right.  go with your recommended

Settled by it (see the ledger for the reading):

- The mocked shape stands: a Difficulty row of Easy / Moderate / Hard in the "Set limits…" sheet.
- The limits are a one-time fill. **No `difficulty` key in the YAML; adding or removing a hero never moves the limits.**
- Empty board: five-hero numbers plus the hint line. **No "Heroes" number field.**
- Owner call O3: the menu item keeps the name "Set limits…".
- Fix the two pre-existing cosmetic faults in the sheet (2b below).

## 3. The task

### 3a. Keep round 1's behaviour, with one change: the hero count is never cached

Round 1 reads the hero count once when the sheet opens. The file's own rule (SC-627, see `MontageAddHeroModal`
and `MontageRemoveHeroModal`) is that a window asks the LIVE model, because an outside edit can change the board
while the window is open. Make the count a getter the sheet calls when it opens **and again on every chip press**.
If the count has changed by the time of a press, the chip labels, their accessible names and the hint line are
redrawn for the new count first, and the press fills the fields with the numbers now shown. A press never writes
numbers different from the ones the chip shows after the press. Pin it in jest.

### 3b. Two cosmetic faults — check them in REAL Obsidian before changing anything

Round 1's pictures came from the browser harness with a hand-rebuilt modal frame. Before touching CSS, take a
real-Obsidian shot of the sheet (obsidian-shots, camera id `modal-montage-limits`) on your rebased branch and look at it.

1. **Title too close to the first row.** If real Obsidian shows a normal gap, it was a harness artefact: change
   nothing and say so in the report. If the gap is really missing: fix it where it is consistent. Check the other
   montage sheets (Log an action, Add a hero, Remove a hero). If they share the fault, fix all montage sheets with
   one rule scoped to the montage sheet class. **Do not change kit-level `DseModal` CSS that other elements' modals
   use**; if the fault can only be fixed there, stop with STATUS: NEEDS_CONTEXT and list what would move.
2. **Success limit / Failure limit fields do not line up on the left** (the labels wrap to different widths). Give
   the sheet's rows a shared label column so the Difficulty chips, the Success limit field and the Failure limit
   field start at the same x. Labels should not wrap at the normal sheet width. At phone width the rows may stack.
   The row class may be shared with the Log an action sheet: that sheet must not get worse — look at its shot before and after.

Tokens only, no colour literals. **Report every shot file whose bytes moved, by name.** A frozen file must not move;
if the freeze check reports one, do not "fix" it and do not touch the baseline: report the file names.

### 3c. Real-Obsidian e2e tests

Follow `e2e/specs/montage/limits-modal.e2e.ts` and `e2e/manifest/montage-limits-modal.ts` (round 1 already registered
`montage.limits.difficulty.{easy,moderate,hard}`; the coverage gate now wants their pairs covered). At minimum:

- Each chip shows the numbers for the board's hero count, and its accessible name spells them out.
- Press + Save writes exactly `success_limit` and `failure_limit` to the note; press + Cancel and press + Escape write nothing.
- The pressed state follows the fields: on open when the stored limits equal a preset, after a press, after typing.
- Empty board: five-hero numbers and the hint line.
- After Save, removing or adding a hero does not change the stored limits (the one-time-fill ruling).
- Integrity, because this writes into the user's note: text above and below the block survives byte-for-byte; a second
  montage block in the same note is not touched; a hand-added YAML key in the block survives (placement follows the
  montage's existing rule); a hand-typed limit saved over a chip's numbers wins.
- Outside edit while the sheet is open (see `outside-edit-window.e2e.ts`): a hero added to the note from outside, then
  a chip press, uses the new count (3a).
- Keyboard: the chips are reachable and pressable from the keyboard, and focus behaves as the sheet's other controls do
  (see `focus.e2e.ts`). If round 1's chips break a focus rule, fix it.

If a test finds a real defect you cannot fix inside this ticket's scope, do not mark it `knownBug` on your own:
report it under `Follow-ups:` with a failing-scenario description. The ticket-owner files tickets, not you.

### 3d. Docs and changelogs

- `docs/gm-trackers.md` (plugin): the "Set limits…" passage gains the difficulty buttons — what they are, that the
  numbers come from the book's table for the heroes on the board, that nothing is saved until Save, that typed numbers
  still work, that the limits do not change by themselves when a hero is added or removed later (press the button again),
  and what an empty board shows. Written for non-technical Directors.
- Plugin `CHANGELOG.md`: one `[FEATURE]` bullet in the place and style of the SC-690 bullet ("Montage Test: you can now
  remove a hero"). Say "(SC-691, from an RC user's request)".
- Workspace changelog: one bullet under `## Unreleased` in
  `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/CHANGELOG.md` — the workspace-level files live in
  YOUR worktree's superproject, **never under `/home/scott/code/steelCompendium/workspace/`**. Style of the SC-690 bullet
  there ("DSE plugin: Montage Test, a hero can now be removed (SC-690)."). Commit it on the superproject branch.
- Changelog wording rules Scott enforced on SC-690: say only what the change does for the user; short literal
  sentences; no angle brackets; no internal names (no "chip", "modal", "YAML key" — say "button", "window", "the note").
  The book's word is **Moderate**.
- If `docs/Media/` has a picture of the Set limits sheet, report its filename; do not regenerate docs media this round.
- If a `.repo-docs/` page describes the montage sheets or the control census, update it to match.

### 3e. Commits

Commit after each coherent step, plugin commits inside the submodule, the workspace changelog on the superproject
branch. **No push.** `feat(SC-691): …` / `test(SC-691): …` / `docs(SC-691): …`. **No AI attribution or co-author
trailers of any kind.** Do not stage the submodule pointer in the superproject; landing does that.

## 4. Gates — the full battery, in dse-verify's order

Baselines at dse `545a4804` (from dse-verify CURRENT, read 2026-12-10):

| Gate | Baseline | Expect on your branch |
|---|---|---|
| `npm run tsc` (incl. `tsc -p e2e`) | clean | clean |
| `npm run lint` | clean | clean |
| `npx jest` | 15101 passed / 2 skipped | 15101 + your new tests (round 1 added 16), same skips; report the delta |
| lifecycle `npm run obsidian-lifecycle` | 64/64 | 64/64 |
| e2e `npm run e2e` | `OBSIDIAN-E2E done: 949/969 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs` | more tests, **0 failed**, 20 known-bug, `coverage: Y/Y pairs` with Y above 540; report the exact line |
| `npm run shots` | 636 | 636 unless you add a harness entry; list every changed file |
| freeze check | 280/280 | 280/280 |
| parity (last) | 0 / 0 / 24 | 0 / 0 / 24 |

Each gate is **one blocking foreground call** with output redirected to a log; split lifecycle and e2e into the parts
dse-verify describes to stay under the 10-minute tool limit. No background jobs, no monitors. Record exit codes from a
script file run through devbox, and read each gate's own summary line. Gates run on the final head: if you commit
source after a gate, re-run what that commit can affect and say which.

## 5. Evidence

Save under `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/evidence/`, names prefixed `sc691-r2-`:

1. `sc691-r2-obsidian-limits-before.png` — the sheet in real Obsidian before your cosmetic fixes (3b).
2. `sc691-r2-obsidian-limits-after.png` — the sheet in real Obsidian at the final head.
3. `sc691-r2-limits-3heroes-moderate-dark.png` and `sc691-r2-limits-3heroes-moderate-light.png` — 3 heroes, Moderate
   pressed, at the final head. Real Obsidian if the camera can do it with a one-off script in your scratch folder;
   otherwise the round-1 harness capture script. Say which in the report.
4. `sc691-r2-limits-narrow-dark.png` — phone width, final head.
5. If the Log an action sheet's pixels moved: a before/after pair of it.

Read every PNG yourself before reporting; fix what you see and re-shoot.

## 6. Report and return contract

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-r2-impl-report.md`.
It **opens with an executive summary of at most 10 lines**: STATUS, plugin head sha and base, superproject head sha
and base, every gate's measured number, freeze result. Below: commits, files changed, new e2e ids and pairs, shot files
that moved, what 3b found in real Obsidian, choices made where the brief was silent, `Drive-by fixes:`, `Follow-ups:`.
If the report-file write is blocked by your harness, return the report inline.

**Your final text goes to the ticket-owner, not a human.** Raw facts only: STATUS (DONE / NEEDS_CONTEXT / BLOCKED),
both head shas, measured gate numbers, freeze result, and the **absolute path of every evidence PNG, log and report**. No prose.

## 7. Footguns (each has cost real time here)

- You cannot `SendMessage` me — a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the
  TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with STATUS: NEEDS_CONTEXT
  and the question in your report — I see your completion notification and will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be `SC-691:`.
- Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/draw-steel-elements -- bash <script file>`;
  never `cd` inside a compound command; devbox eats `$?`; never pipe a gate through `tail`/`grep`.
- Every git command is `git -C <absolute path> …`.
- Scratch: private folder
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r2-impl/`,
  uniquely named scripts and logs, created with the Write tool. The scratchpad and `.superpowers/sdd/` are shared by
  every running agent: touch only `sc691`-named paths.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600s stream watchdog kills silent agents.
- No `rm` with a variable or a glob. Never `rm -rf` anything under `.superpowers/`, and never a shared `/tmp` glob
  (`/tmp/dse-obsidian-lifecycle-*` matches other efforts' live vaults): delete only a path you created and recorded.
- Never `pkill`/`killall` by pattern. Kill only a PID whose `readlink /proc/<pid>/cwd` is inside your worktree.
- Stale superproject pin: a red `token-coverage.test.ts` (or any doc-reading test) on a worktree is usually the worktree's
  old copy of a workspace doc. Compare the worktree's copy with the main checkout's before believing it; use the test's
  `DSE_TOKEN_MAP_PATH` override; never edit the branch to clear it.
- Before reporting done, confirm `git -C /home/scott/code/steelCompendium/workspace status --short` shows nothing new from you.
