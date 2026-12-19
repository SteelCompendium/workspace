# gh323 r6 — docs: contributors can run lifecycle, shots and freeze; dse-verify, PROJECT.md and the handoff say so

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. Then the ledger (task verbatim, decisions D1–D6, round log) and the reports r1a (§1–§3, §5), r1b (§1,
§6), r2a (summary), r2b, r2c, r3, r4 (summaries + their "what changed" sections). Every fact you write must come
from those reports or from the code at HEAD; where they disagree, the code wins — check by running the command.

Docs are part of done for this effort (task, verbatim): "CONTRIBUTING.md 'Run these checks' table and the
relevant docs updated so a contributor on Linux can run all three locally (what to install, how the pinned
Obsidian is fetched), and what a macOS/Windows contributor does." · "dse-verify skill + handoff updated in the
workspace. Docs are part of done; nothing in machine-local memory."

## Where

- Plugin docs: `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/draw-steel-elements`, branch
  `gh323-ci-gates` (HEAD = the sha in r4's report; `git -C <path> status` clean first). Commit there (plain
  messages citing `(#323)`, no attribution trailers). Do NOT push; the owner pushes.
- Workspace docs: the worktree's SUPERPROJECT, `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/…`
  (`.claude/skills/dse-verify/SKILL.md`, `.claude/orchestrate/PROJECT.md`, `docs/handoffs/HANDOFF.md`). NEVER the
  copies under `/home/scott/code/steelCompendium/workspace/`. The superproject worktree was cut from workspace
  `main` earlier today: `git -C /home/scott/code/steelCompendium/worktrees/gh323-ci-gates fetch origin` and, if
  `origin/main` moved, rebase the superproject branch onto it BEFORE editing (docs files there are edited by
  other efforts; a stale copy loses their text). Commit the superproject docs separately from the submodule
  pointer; do not stage the `draw-steel-elements` gitlink (landing does that).
- A reviewer is reviewing the code in its own clone; you change NO code, NO workflow, NO test. If a doc cannot
  be made true without a code change, list it under Follow-ups.

## Style (the maintainer's rules for everything a person reads)

Plain, literal, short paragraphs; concrete nouns (the command, the file, the number); no mannered prose; no
"simply"/"just". State what passing looks like. Never let colour carry meaning. No AI/Claude attribution.
Match the existing voice of each file (read the whole file first). Do not grow `AGENTS.md` files with history —
they are routers (workspace `AGENTS.md` "Keeping docs in sync"); dated history goes in the skill's CURRENT
block and the handoff.

## Plugin repo

1. **`CONTRIBUTING.md`**
   - "Run these checks before you open the PR": the table gains three rows — `npm run obsidian-lifecycle`
     (passing: every part prints `OBSIDIAN-LIFECYCLE done: n/n ok, 0 failed`; say that the whole run is 64
     scenarios and about 35 minutes, and that `-- --part=N/7` runs one of the seven parts CI runs),
     `npm run shots` (passing: exit code 0, no `FAIL` line), `npm run freeze` (passing:
     `freeze OK (N/N …)`, run it right after a full `npm run shots`). Update "Run all five" to the new count.
   - A short "What these need" block (Linux): Node per `engines`; Xvfb (in the repo's devbox, or the distro
     package — name it); Playwright's Chromium (`npx playwright install --with-deps chromium`); disk and
     downloads on first run, each with its size and where it is cached: Obsidian 1.14.4 for e2e (existing
     text), Obsidian 1.15.1 for lifecycle (365 MB, same cache dir, fetched automatically — say that it is the
     pinned public version from `visual-harness/obsidian-lifecycle.pin.mjs`, so everyone runs the same one, and
     that `-- --obsidian=installed` uses the Obsidian installed on the machine instead), Obsidian's app.css
     (8.8 MB) and the emoji font (10.6 MB) for shots (`npm run host-css` / `npm run emoji-font` prime them while
     online). Shots use the fonts in `visual-harness/fonts/`, not the machine's, so the PNG bytes are the same on
     any Linux machine.
   - **macOS / Windows**: say exactly what works. From the reports: e2e and lifecycle are written for Linux
     (Xvfb); `npm run shots` on macOS runs but its bytes differ from the Linux baseline, so `npm run freeze`
     is not meaningful there; on Windows shots is not supported (`shoot.mjs` builds a `file://` URL that is not
     Windows-safe — not verified on a Windows machine: say "not supported", not "broken"). What to do: run
     `tsc`, `lint`, `lint:review`, `jest`, say in the PR which checks you could not run; CI runs all of them on
     every PR. Keep the existing e2e paragraph's facts.
   - If a PR changes how something prints, `shots-freeze` fails by design: say what the contributor does (do
     NOT edit `visual-harness/freeze/baseline.sha256`; say in the PR that print output changes and why; a
     maintainer decides and updates the baseline). If a PR adds a fixture, the new print shots are not in the
     baseline: the check passes with a warning; the maintainer adds the lines.
   - Keep the page short: this is a checklist, not a manual. Details go to the READMEs below.
2. **`.github/pull_request_template.md`** (or wherever the SC-744 PR template lives): the checks checklist names
   the new commands, same wording as CONTRIBUTING.
3. **`visual-harness/README.md`**: r2c and r3 each added sections (Fonts; lifecycle pin/parts). Read the whole
   file after integration and make it coherent: one "Lifecycle gate" section (pin, auto-download, cache dir,
   `--obsidian=installed`, `DSE_LIFECYCLE_*` env, `--part=N/7`, `--check-parts`, `--only=`, the part table file
   and the rule that a new scenario must be added to exactly one part or every run exits 2; that local history
   before #323 was measured on Chrome 106 (Scott's installer 1.1.16) while the pin runs Chrome 150), one
   "Fonts" section, one "Freeze" section (what is frozen, `npm run freeze`, `--allow-missing`, `--print-lines`
   if it exists, never edit a line without the maintainer's approval), strict mode (`DSE_SHOTS_STRICT=1`, what
   it fails on, what CI provides). Remove statements the change made false.
4. **`e2e/README.md`** "CI" section: one paragraph or a pointer listing the other CI jobs now in
   `plugin-ci.yml` (`shots-freeze`, `lifecycle-part` ×7, `lifecycle`) so the file's description of the workflow
   is not stale. Do not restate details.
5. **`.repo-docs/`**: find the contributor-checks / development / troubleshooting pages SC-744 added (grep
   `lint:review`, `npm run e2e`); add the three gates where the others are listed, and to troubleshooting: the
   offline messages (pin not cached → the fetch command; emoji font unavailable → `npm run emoji-font`), "freeze
   fails after I changed nothing" → check that the run was a FULL `npm run shots` (narrowed runs need
   `--allow-missing`) and that Playwright's Chromium matches the lockfile (`npm ci` + `npx playwright install`).
6. **`AGENTS.md`** (plugin): Quick Start gains the three commands, one line each; the "Visual harness" paragraph
   gets one sentence on vendored fonts + `npm run freeze`. Nothing dated.

## Workspace (superproject worktree)

7. **`.claude/skills/dse-verify/SKILL.md`** (long lines; edit surgically, `grep -n` first):
   - Battery table: row 4 (lifecycle: default = pinned 1.15.1 via launcher, `--part=N/7`, the seven-part
     seconds from r4, `--obsidian=installed` for the system Obsidian, and the standing instruction "when
     `cardLinkLine`, its SC-619 branch or G-S112 changes, also run part 7 on the other Obsidian" now reads the
     other way round: the default covers the 1.13–1.15 slice; the 1.16 slice needs `--obsidian=installed` on a
     machine with an Insiders 1.16 asar — nothing in CI covers it), row 5 (shots: vendored fonts, strict mode),
     row 6 (freeze: `npm run freeze` in the plugin repo; the old
     `.superpowers/sdd/check-freeze.sh` + `freeze-baseline.sha256` are retired — say so, do not delete them).
   - "Which Obsidian each gate uses": rewrite to the new split (e2e 1.14.4 pinned; lifecycle 1.15.1 pinned,
     both Chrome 150; shots app.css 1.13.7 pinned by content; host-copy pin = newest installed asar locally,
     the pinned 1.15.1 in CI).
   - "Freeze semantics": where the baseline lives now, 320 lines, the three outcomes (mismatch fails, missing
     fails unless `--allow-missing`, unbaselined warns), and the changed division of labour: a sanctioned
     rebaseline is a COMMIT to `visual-harness/freeze/baseline.sha256` in the branch that moves the bytes, made
     only after Scott's explicit sanction on the issue (quote stays the record; the commit message cites it);
     widenings (additions only) need no sanction; the dated-record list in this skill continues, with a new
     entry for today: 2026-12-19, #323, baseline moved into the repo, 280 lines unchanged, 40 added (names file
     `gh323-r2b-baseline-additions.names` in the ledger), bytes now identical on Scott's machine and GitHub's
     runner because shots use vendored fonts (cause: host fontconfig `rgba` + font choice).
   - CI bullets (near the e2e/CI notes): the jobs, their check names, minutes (from r3/r2c/r4 and the owner's
     stability table if the ledger has one by then), no retries, the cache keys, what each uploads on failure.
   - "Current expected numbers": a new CURRENT block for the branch head (the owner will correct the sha at
     landing): every number from r4's battery. Demote the old CURRENT to PREVIOUS. Correct the stale shots
     counts (165 kinds / 990, modal 46 / 276, capture clip 152 + 42, 656 PNGs).
   - Lifecycle notes: G-S52 (d) now compares the fractional growth to a whole scrollTop within 1 px, and why;
     `t.ev` holds its promise in an object group, and why; lifecycle's pre-#323 history was on Chrome 106.
8. **`.claude/orchestrate/PROJECT.md`**: §7 (freeze-delta flow: the baseline is in the plugin repo; an agent
   still never changes an existing line without Scott's sanction; the ticket-owner puts the ask on the issue;
   the lines are committed on the branch after the sanction — no dispatcher-applied machine-local file), §8.6
   and §10 step 5 (the baseline is no longer machine-local; nothing to regenerate on a new machine), §4 (gates
   now also run in CI: name the checks). Keep each edit minimal and current-state.
9. **`docs/handoffs/HANDOFF.md`**: follow the `creating-handoffs` skill's format
   (`/home/scott/code/steelCompendium/workspace/.claude/skills/creating-handoffs/SKILL.md`): an entry for #323 —
   state `land-ready pending review` (the owner updates it), branch, what was added, the pin and why, the
   required-check names to set (`test`, `e2e`, `lifecycle`, `shots-freeze`) and that setting them is Scott's
   step, the open follow-ups (#324, #325, #199), the probe branches to delete.
10. Copy the ledger: `cp -r` the effort's ledger dir
    `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/` to
    `/home/scott/code/steelCompendium/worktrees/gh323-ci-gates/docs/superpowers/dse-overhaul/build-ledgers/gh323-ci-gates/`
    (text files and the two small PNGs only; no logs over 1 MB) and commit it with the docs.

## Verify

- Every command printed in a doc: run it (or its `--help` / cheapest form) and confirm the output matches what
  the doc says passing looks like. For lifecycle use `--check-parts` and ONE `--part=7/7` run; for shots/freeze
  reuse r4's results unless a doc claims something r4 did not measure.
- `npm run tsc`, `npm run lint`, `npm run lint:review`, `npx jest` still at r4's numbers (some jest tests read
  docs: e.g. the token map, doc guards — a doc edit can break one).
- Links in the edited markdown resolve (relative paths exist).

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r6-docs.md` — executive summary
(≤10 lines): commits (plugin + superproject), files changed, commands verified, gate numbers, anything a doc
could not truthfully say. Include the full new text of the CONTRIBUTING.md checks section in the report body
(the owner reads that part word for word). Final text: raw facts + paths. `Follow-ups:` listed separately.
