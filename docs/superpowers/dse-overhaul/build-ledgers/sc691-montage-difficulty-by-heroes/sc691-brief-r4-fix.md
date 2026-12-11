# SC-691 R4 brief — fix round + rebase onto the docs rewrite (landing-bound)

You are the implementer for the SC-691 ticket-owner. The independent review of your round-2 work returned
FIX-THEN-LAND: one MEDIUM, four LOW, some INFO. `develop` has also moved to a docs rewrite. This round rebases,
applies the fixes ruled in scope, re-homes the docs, and re-runs the full battery. A scoped re-review follows.

## 1. Context loading (do this first)

1. Decisions ledger — read from "R3 review result" to the end at least; it holds the owner's ruling on every finding:
   `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-decisions.md`
2. The review report, same folder: `sc691-r3-review-report.md`. Read MEDIUM-1, LOW-1, LOW-2, LOW-3, INFO items 6 and 7,
   and the mutation table in full. Your own earlier reports and briefs are there too (`sc691-r2-impl-report.md`, `sc691-brief-r2-impl.md`).
   **You never call the tracker (Linear).**
3. Worktree `/home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes`; plugin submodule
   `…/draw-steel-elements`, branch `sc691-montage-difficulty-by-heroes`, head `7d49e5aa` on `1c7e9c73`. Superproject
   branch head `0c8bfdcb` on `3e77ecd2`. Nothing is ever written under `/home/scott/code/steelCompendium/workspace/draw-steel-elements`.
4. **Rebase first.**
   - Plugin: `git -C <plugin path> fetch origin`; confirm `origin/develop` is **`48b4c2c5`**; rebase onto it. If it has
     moved past `48b4c2c5`, rebase onto what it is and say so at the top of the report.
     `48b4c2c5` is SC-419, the DSE 7.0.0 docs rewrite: `docs/*` (including a whole-file rewrite of `docs/gm-trackers.md`),
     `mkdocs.yml`, a docs-examples test, the CHANGELOG. **Your `docs/gm-trackers.md` commit will conflict. Do not
     resolve it by keeping your old passage in the old place:** take develop's file and re-home the content (3d below).
     `npm ci` if `package.json` / `package-lock.json` changed.
   - Superproject: `git -C <worktree path> fetch origin`; bring the superproject branch onto the current `origin/main`
     (it was `102fc581` when this brief was written; report the sha you used). `CHANGELOG.md` conflict: keep both sides,
     theirs first. Then fast-forward the worktree's `v2` and `steelCompendium.github.io` checkouts to the newly pinned
     shas (`merge --ff-only`, as you did in round 2). Never force, never `reset --hard`; do not stage the `draw-steel-elements` pointer.
5. Gate skill: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` — re-read "The battery,
   in order" and the CURRENT block (it changed: SC-725 footgun, docs build). Read the plugin's `AGENTS.md` /
   `.repo-docs/` for whatever SC-419 added about docs (docs build, docs-examples test, docs shape rules).

## 2. Rulings in force (verbatim from the ledger)

Scott, 2026-12-10: "sc-691: yeah this is right.  go with your recommended" — the mocked shape, one-time fill, no
`difficulty` YAML key, five-hero fallback with the hint, menu item keeps its name.

Owner rulings on the review, 2026-12-11 (ledger, "Owner rulings on the findings") — the fix list below is exactly those.

## 3. The fixes

### 3a. MEDIUM-1 — the window opens with focus in the Success limit field

Reviewer's prescription, adopted: add a small hook to the kit's `DseModal` — a protected `initialFocus(): HTMLElement | null`
whose default is exactly today's first-focusable query, so **every other window behaves byte-for-byte as before** — and
override it in `MontageSetLimitsModal` to return the Success limit input. Do not special-case the montage inside the kit.

- Update MONT-S19: the first control is `montage.limits.success`; Tab goes to Failure limit, then Cancel, then Save;
  Shift+Tab from Success reaches Hard, then Moderate, then Easy (check the real order in Obsidian and pin what is true and sensible).
- Add an e2e probe: after a MOUSE open (the reviewer's `Q04` flows: click in the note text, hover the card, click
  "Set limits…"), no Difficulty button matches `:focus-visible`; and a stray Enter on open leaves both fields unchanged.
- jest for the kit hook: default path unchanged; an override is honoured; an override returning `null` or a detached
  element falls back to the default.
- If kit docs (`.repo-docs/`, a `managedModal` section such as "2.6 first control") describe initial focus, add the hook there.

### 3b. LOW-1 — pin the pressed state's non-colour cues

MONT-S10 (or a sibling) asserts, in real Obsidian, that a pressed button's check glyph is visible and an unpressed
one's is not, and that the pressed name's font weight is heavier than an unpressed one's. Mutations M11 (glyph never
shown) and M14 (name not bold) must go red: apply each in a scratch copy and show it (or run the reviewer's
`sc691r3-mutate.py` approach) — report the result, never commit a mutation.

### 3c. LOW-2 — the check follows what Save would write

`ConfigModals.ts` (the `reflect` at about line 248 before the rebase): the pressed state is computed from the same
truncate-and-clamp the Save applies, so typing `2.5` and `2` shows Easy as pressed on a board where Easy is 2 / 2, because
Save would write 2 / 2. Pin in jest: decimal, negative, empty, `1e3`.

### 3d. LOW-3 — the hero count is the board's rows

One jsdom case with a roster item that has no name (and whatever else the board does not draw as a row): the count the
sheet shows equals the number of hero rows on the board. Mutation M8 (count the raw `participants` list) must go red.

### 3e. INFO-6 — two small folds

- The Difficulty group carries `aria-describedby` pointing at the hint line (stable unique id per window instance).
- Docs: one sentence that with a single hero Easy and Moderate are the same numbers, so both show the check.

### 3f. INFO-7 — docs re-homed in the rewritten tree

Develop's docs are now "in the shape Scott approved" (SC-419). Fit that shape; do not add a new section style.

- `docs/gm-trackers.md`: the reviewer points at the menu table row for Set limits… (about line 199), "Rounds and limits"
  (about line 269), and an entry near line 368 saying the tracker doesn't know the difficulty. Put the Difficulty buttons
  where a Director reading about limits will find them. Content to carry, in plain words: the three buttons, numbers from
  the book's table for the heroes on the board, nothing saved until Save, typed numbers still work, the limits do not
  change by themselves when a hero is added or removed later (press the button again), what an empty board shows, the
  one-hero sentence (3e).
- `docs/known-limitations.md` and that gm-trackers entry: reword so they are **true now**. The tracker still does not
  store a difficulty (nothing in the note records Easy / Moderate / Hard, and nothing else — Victories, the outcome
  text — is worked out from it); what changed is that Set limits… can fill the limits for a difficulty. Say exactly that.
- Do not touch develop's sentence "A window closes if the note changes elsewhere" (its exception is ticket SC-726, out of scope).
- The docs must pass whatever SC-419 gated: the docs-examples test, and the docs build with 0 warnings
  (`mkdocs build --strict`) if dse-verify / the plugin docs give a command for it — run it and report the result.
- Plugin `CHANGELOG.md` and the worktree superproject's `CHANGELOG.md`: keep your SC-691 bullets, placed with the other
  Unreleased entries after the rebase. Re-read both against the final behaviour: if either says where focus lands or
  implies the buttons are the first thing focused, correct it. Wording rules as in round 2 (what it does for the user;
  short literal sentences; no angle brackets; "button", "window", "the note"; **Moderate**).

### Out of scope — do not fix, do not expand

- **SC-726** — a window stays open when the same note is edited in a second pane (review LOW-4). Pre-existing.
- **SC-723** (e2e runs colliding on one host), **SC-724** (camera dirties `appearance.json`), **SC-725** (G-S97 after docs-shots), **SC-719** (G-S112).
- Review INFO-4 (a flow-style roster rewritten in block style): the existing serializer. Leave it.

## 4. Gates — full battery on the FINAL head, baselines at `48b4c2c5` (dse-verify CURRENT)

| Gate | Baseline at `48b4c2c5` | Expect |
|---|---|---|
| tsc (incl. `tsc -p e2e`), lint | clean | clean |
| jest | 15144 passed / 1 skipped (shots cache present) | 15144 + your tests (round 2 had +20 over its base), 1 skipped; report the delta |
| lifecycle | 63/64 — G-S112 red is SC-719; G-S59 flakes under load and passes alone | 63/64, G-S112 the only red |
| e2e | 950/970 ok, 1 failed (INIT-W10, a 30 ms timing test, load flake, passes alone), 19 known-bug, 540/540 pairs | **one uninterrupted full run ending `0 failed`**, 19 known-bug, `coverage: Y/Y pairs`, Y = 549 plus any new pairs; report the exact line |
| shots | 636 | 636; list every changed file |
| freeze | 280/280 | 280/280 |
| parity (last) | 0 / 0 / 24 | 0 / 0 / 24 |

Rules for the long gates (dispatcher coordination, mandatory):

- **Every FULL e2e run and every lifecycle run holds the shared host lock:**
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <the usual command>` — put the flock inside your gate
  script file around the npm command. flock blocks until the lock is free: log a timestamped "waiting for lock" and
  "lock acquired" line. Never delete the lock file. Single-test re-runs do not need the lock.
- **SC-725:** before lifecycle, move `demo-vault/DS Compendium` and `demo-vault/Harness` (in YOUR worktree's plugin dir)
  aside to a recorded literal path in your scratch folder with `mv` and absolute paths; move them back after. Otherwise G-S97 goes red.
- Each gate is one blocking foreground call with output redirected to a log; no background jobs, no monitors. If a
  locked call would outlast the 10-minute tool limit, run it under `timeout` shorter than the limit and re-issue it, or
  split per dse-verify — never background it and wait for a notice.
- A test that fails under load outside your code: re-run it alone, report both results; do not edit it. If the full
  e2e line is spoiled, run the full e2e again under the lock (up to three attempts), recording `uptime` each time.
- Gates run on the final head. If you commit after a gate, re-run what that commit can affect and say which.

## 5. Evidence

Real Obsidian, saved under `…/sc691-montage-difficulty-by-heroes/evidence/` with `sc691-r4-` names:

1. `sc691-r4-obsidian-limits-open-3heroes-dark.png` — the window as it opens after a mouse open on a 3-hero board whose
   stored limits are Moderate's (4 / 2): Moderate carries the check, **no ring on any Difficulty button**, the caret/focus in Success limit.
2. `sc691-r4-obsidian-limits-open-3heroes-light.png` — same, light theme.
3. `sc691-r4-obsidian-limits-hard-pressed-dark.png` — after a mouse click on Hard (fields 5 / 2, Hard checked).

Restore `demo-vault/.obsidian/appearance.json` after any camera run (SC-724). Read each PNG yourself before reporting.

## 6. Commits, report, return contract

Commit after each coherent step (plugin inside the submodule; changelog on the superproject branch). **No push. No AI
attribution or co-author trailers.** `fix(SC-691): …` / `test(SC-691): …` / `docs(SC-691): …`.

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc691-montage-difficulty-by-heroes/sc691-r4-fix-report.md`,
opening with an **executive summary of at most 10 lines**: STATUS, plugin head + base, superproject head + base, every
gate's measured number (the exact e2e line), freeze result. Below: one line per finding (MEDIUM-1, LOW-1, LOW-2, LOW-3,
INFO-6a, INFO-6b, INFO-7) saying what you did and the commit; the range of commits that is NEW since `7d49e5aa` after the
rebase (so the re-reviewer can scope its diff: give `git range-diff` output path); mutation results for M8, M11, M14;
docs build result; `Drive-by fixes:`; `Follow-ups:`. If the report-file write is blocked, return it inline.

**Your final text goes to the ticket-owner, not a human.** STATUS (DONE / NEEDS_CONTEXT / BLOCKED), both head shas and
bases, measured gate numbers, freeze result, absolute paths of every evidence PNG, log and report. Raw facts, no prose.

## 7. Footguns

- You cannot `SendMessage` me — a depth-2 agent cannot address its parent by any name, and `to: 'main'` routes to the
  TOP-LEVEL session (the dispatcher), not to me. If you need input mid-task, end your turn with STATUS: NEEDS_CONTEXT
  and the question in your report — I see your completion notification and will resume you with the answer. If you ever
  do send a message anyway, its FIRST WORD must be `SC-691:`.
- Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc691-montage-difficulty-by-heroes/draw-steel-elements -- bash <script file>`;
  never `cd` inside a compound command; devbox eats `$?` (record exit codes inside the script file); never pipe a gate through `tail`/`grep`.
- Every git command is `git -C <absolute path> …`.
- Scratch: private folder
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc691-r4-fix/`,
  uniquely named scripts and logs, created with the Write tool. Touch only `sc691`-named paths in shared dirs.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run unique path.
- Redirect long-running output to a file rather than streaming it — the 600s stream watchdog kills silent agents.
- No `rm` with a variable or a glob; never `rm -rf` under `.superpowers/` or a shared `/tmp` glob; delete only a path you created and recorded.
- Never `pkill`/`killall` by pattern; kill only a PID whose `readlink /proc/<pid>/cwd` is inside your worktree.
- Stale superproject pin: a red doc-reading test may be the worktree's old copy of a workspace doc; compare copies first
  (bringing the superproject onto `origin/main` in step 1.4 is what prevents it).
- Before reporting done: `git -C /home/scott/code/steelCompendium/workspace status --short` shows nothing new from you;
  the two demo-vault folders are back in place; `appearance.json` is restored; the plugin worktree is clean.
