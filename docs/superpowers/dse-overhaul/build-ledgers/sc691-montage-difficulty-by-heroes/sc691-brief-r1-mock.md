# SC-691 R1 brief — mock: difficulty chips in the Montage "Set limits…" sheet

You are an implementer working for the SC-691 ticket-owner. This is a **mock/evidence round**:
build the design below for real (clean code, unit tests), render it, and hand back screenshots.
Scott has not approved any design yet; the pictures are what he will talk about. Do **not** run
lifecycle, e2e or parity this round, and do not write docs or a changelog entry.

## 1. Context loading (do this first)

1. Read the decisions ledger:
   `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-decisions.md`
   It is the whole spec history. **You never call the tracker (Linear)** — not to read, not to post.
2. Your worktree: `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes`
   The plugin repo is the submodule at
   `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/draw-steel-elements`,
   on branch `sc691-montage-difficulty-by-heroes`, cut from `develop` @ `a0e55f6b`.
   Run `git -C <that plugin path> fetch origin` and confirm `origin/develop` is still `a0e55f6b`
   (if it moved, rebase onto it and say so in the report). Verify the path before every write:
   **nothing is ever written under `/home/scott/code/steelCompendium/workspace/draw-steel-elements`**
   (the shared main checkout). The main checkout's dse dirt (a modified `demo-vault/Welcome.md`,
   untracked `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault and is expected; ignore it.
3. Read the plugin's `AGENTS.md` and the gate skill
   `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` — the section
   "The battery, in order" for command shapes (steps 1–3 and the shots step are the ones you run).
   The skill is 2,400 lines; do not read the dated history below the battery sections.
4. A fresh worktree has no `node_modules`: run `npm ci` in the plugin dir first (per dse-verify).

## 2. The task

Files you will mainly touch, all under the plugin's `src/elements/montage/`:
`model.ts` (a pure function), `ConfigModals.ts` (`MontageSetLimitsModal`), `view.ts` (where the modal
is opened; it must now be told the hero count), plus the element's CSS in the styles source, and tests.

### 2a. The rule (quote from the ledger; the book's text is there in full)

Five heroes: Easy 5 / 5, Moderate 6 / 4, Hard 7 / 3 (success limit / failure limit). Per hero under
five, both limits drop by 1, "to a minimum of 2"; per hero over five, both rise by 1.

Add a pure, exported function in `model.ts` that takes a hero count and returns the three pairs.
Each limit is clamped to 2 on its own (3 heroes, Hard = 5 / 2). A count of 0 (or less, or not a
finite integer) returns the five-hero numbers. Expected values to pin in jest:

| Heroes | Easy | Moderate | Hard |
|---|---|---|---|
| 0 | 5 / 5 | 6 / 4 | 7 / 3 |
| 1 | 2 / 2 | 2 / 2 | 3 / 2 |
| 2 | 2 / 2 | 3 / 2 | 4 / 2 |
| 3 | 3 / 3 | 4 / 2 | 5 / 2 |
| 4 | 4 / 4 | 5 / 3 | 6 / 2 |
| 5 | 5 / 5 | 6 / 4 | 7 / 3 |
| 6 | 6 / 6 | 7 / 5 | 8 / 4 |
| 8 | 8 / 8 | 9 / 7 | 10 / 6 |

### 2b. The sheet

`MontageSetLimitsModal` gains, **above** the two number fields:

- A row labelled **Difficulty** holding three chips: **Easy**, **Moderate**, **Hard** (the book's
  word is Moderate, not Medium). Each chip shows its name and the two numbers it would set for the
  heroes on the board now, e.g. `Easy` over `4 / 4`. Reuse the existing chip vocabulary
  (`dse-optchip` + `setPressedState` + a check glyph, exactly as `MontageRemoveHeroModal`'s hero chips
  and the Log an action sheet's Result chips do). The pressed state must not rest on colour alone:
  the check glyph shows on a pressed chip.
- Each chip's accessible name is spelled out: `Easy: success limit 4, failure limit 4`.
- One hint line under the chips: `For the 4 heroes on the board.` (singular: `For the 1 hero on the board.`).
  With no heroes: `No heroes on the board yet, so these are the book's numbers for five heroes.`
  Reuse the sheet's existing hint class if one fits.
- Pressing a chip writes its two numbers into the Success limit and Failure limit fields. Nothing is
  saved until **Save**; Cancel still changes nothing.
- A chip reads as pressed whenever the two fields equal its numbers: when the sheet opens, after a
  press, and after the Director types. Typing a number that matches no chip leaves none pressed.
  (With 1 hero Easy and Moderate are both 2 / 2, so both read as pressed. That is accepted for the mock.)
- Hero count = the number of hero rows on the board, the same list `MontageRemoveHeroModal` gets from
  `heroes()`. Read it from the live model when the sheet opens.
- Stamp each chip with a `data-dse-control` id via `stampControl`, following the file's naming
  (`montage.limits.difficulty` with the difficulty carried the way sibling chips carry their value;
  look at how the Result chips and hero chips do it and match).
- The ⋯ menu item keeps its name `Set limits…`. Save, Cancel, the two fields and their control ids do not change.
- No new YAML key. Do not change what Add a hero / Remove a hero do.

Styling: tokens only, no colour literals; follow the neighbouring `.dse-mt__sheet-*` rules. The sheet
must still fit a phone-width window (look at how the Remove a hero sheet handles narrow widths).

### 2c. Tests (this round)

- jest for the pure function (the table above) and for the modal's behaviour in jsdom, in the same
  style as the existing montage modal tests: chips show the board's numbers, a press fills both fields,
  pressed state follows the fields, Save writes what the fields hold, no-heroes hint.
- If a jest census/manifest test requires the new control ids to be registered (e.g. under
  `e2e/manifest/`), register them so jest is green; do not write e2e specs this round.
- Commit after each coherent step (inside the submodule, on the branch). **No push.** Commit messages:
  `feat(SC-691): …` style, and **no AI attribution or co-author trailers of any kind**.

## 3. Gates for this round (and expected numbers at `a0e55f6b`)

Run through devbox exactly as dse-verify shows. Each gate is **one blocking foreground call**, output
redirected to a log file; no background jobs, no monitors.

- `npm run tsc` (incl. `tsc -p e2e`): clean.
- `npm run lint`: clean.
- `npx jest`: baseline **14716 passed / 1 skipped** with the shots cache (a fresh worktree reads one
  fewer passed and 2 skipped until `npm run shots` has run). Report your number and the delta (your new tests).
- `npm run shots`: baseline **592** shots. Then the freeze check per dse-verify: baseline **280/280**.
  **Report exactly which shot files changed versus a clean build, and whether the freeze check reports
  any moved frozen file.** Never touch the shared baseline `.superpowers/sdd/freeze-baseline.sha256`.
  If a frozen file moved, do not "fix" it: report the file names.
- Not this round: lifecycle, e2e, parity, obsidian-shots (unless you use it for evidence, below).

## 4. Evidence (the point of the round)

Produce PNGs of the **Set limits… sheet**, saved under
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/evidence/`
with `sc691-r1-` prefixed names:

1. `sc691-r1-limits-open-dark.png` — the sheet as it opens on the `mid` fixture (dark theme).
2. `sc691-r1-limits-open-light.png` — same, light theme.
3. `sc691-r1-limits-hard-pressed-dark.png` — after pressing **Hard** (the fields show the new numbers,
   Hard carries the check).
4. `sc691-r1-limits-noheroes-dark.png` — the sheet on a montage with no heroes (the five-hero hint line).
5. `sc691-r1-limits-before-dark.png` — the sheet as it is today on `develop` (the existing harness
   shot from a clean build is fine), for a before/after pair.

Crop each to the sheet with a little margin; they go into a ticket comment. The harness already has a
modal shot for this sheet (`visual-harness/shoot.mjs`, id `MontageSetLimitsModal`, fixture `mid`); for the
pressed and no-heroes states write a small one-off capture script in your private scratch folder
rather than adding permanent harness entries. **Look at every PNG yourself before reporting** (Read
the image): text not clipped, chips aligned, the check visible on the pressed chip, hint line readable.
Fix what you see, re-shoot.

## 5. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-r1-mock-report.md`.
It **opens with an executive summary of at most 10 lines**: STATUS, branch head sha, gate numbers,
freeze result, list of evidence paths. Below it: files changed, the control ids you added, which shot
files changed, anything you chose where the brief was silent, `Drive-by fixes:` and `Follow-ups:`.
If the report-file write is blocked by your harness, return the report inline.

**Return contract:** your final text goes to the ticket-owner, not a human. Raw facts only: STATUS
(DONE / NEEDS_CONTEXT / BLOCKED), the branch head sha, measured gate numbers, freeze result, and the
**absolute filesystem path of every evidence PNG, log and report you produced**. No prose.

## 6. Footguns (each has cost real time here)

- You cannot `SendMessage` me — a depth-2 agent cannot address its parent by any name, and
  `to: 'main'` routes to the TOP-LEVEL session (the dispatcher), not to me. If you need input
  mid-task, end your turn with STATUS: NEEDS_CONTEXT and the question in your report — I see your
  completion notification and will resume you with the answer. If you ever do send a message anyway,
  its FIRST WORD must be `SC-691:`.
- Devbox: Node/npm are not on PATH. Use `devbox run -c /home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/draw-steel-elements -- bash <script file>`;
  never `cd` inside a compound command. Devbox's wrapper eats `$?`: record exit codes from inside a
  script file, and read each gate's own summary line. Never pipe a gate through `tail`/`grep`.
- Every git command is `git -C <absolute path> …`, never `cd X; git …`.
- Scratch: use a private folder
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r1-impl/`
  with uniquely named scripts and logs; create scratch files with the Write tool, not heredocs.
  The scratchpad and `.superpowers/sdd/` are shared by every running agent: touch only `sc691`-named paths.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated
  across sessions and branches, and a stale log from another branch will match. Read the process's
  own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600s stream watchdog kills silent agents.
- No `rm` with a variable or a glob in the path; never `rm -rf` anything under `.superpowers/` or a shared `/tmp` glob.
- Never `pkill`/`killall` by command pattern. Kill only a PID whose `readlink /proc/<pid>/cwd` is inside your worktree.
- `token-coverage.test.ts` red on a fresh worktree is usually the stale-superproject-pin footgun: compare the
  worktree's `docs/superpowers/dse-overhaul/D3-token-map.md` with the main checkout's before believing it,
  and use the test's `DSE_TOKEN_MAP_PATH` override; never edit the branch to clear it.
- Workspace-level files (if you ever need one) live in YOUR worktree's superproject at
  `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/…`, never under `/home/scott/code/steelCompendium/workspace/`
  (the ledger dir above is the one exception: it is gitignored scratch in the main checkout).
