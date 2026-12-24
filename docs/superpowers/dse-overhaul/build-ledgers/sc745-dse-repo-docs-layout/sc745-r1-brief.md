# SC-745 round 1 brief: bring the plugin's developer docs up to date

## 1. Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc745-dse-repo-docs-layout/sc745-decisions.md`
  (scope rulings and what the owner already found).
- Repo to edit: `/home/scott/code/steelCompendium/worktrees/sc745-dse-repo-docs-layout/draw-steel-elements`
  (called DSE below), branch `sc745-dse-repo-docs-layout`, cut from develop `76b5d63a`.
- NEVER write under `/home/scott/code/steelCompendium/workspace/` except your report in the ledger dir. It is the shared
  main checkout.
- Before starting: `git -C <DSE> fetch origin` and check `origin/develop`. If it moved past `76b5d63a`, rebase onto it and
  say so in the report.
- Use `git -C <absolute path>` for every git command, never `cd X; git ...`.
- You never touch the tracker (Linear or GitHub), and you never push.

## 2. Task

The plugin's `.repo-docs/` still describe the code before Vue 3 was removed and before every element moved to Element
Framework v2. `CONTRIBUTING.md` sends outside contributors to these pages. Ticket ask, verbatim:

> Fix: rewrite the stack line and file tree from the current tree, and drop or update the Vue glossary entries.

The owner widened the scope to every current-state page in `.repo-docs/` (see ledger). When you finish, a new contributor who
reads any of these pages gets a true picture of the code at the branch tip.

**The source of truth is the code, not another doc.** Check every statement you write or keep against the tree. `AGENTS.md`
is mostly current and is a good map, but verify it too.

Pages, with what is known to be wrong. This list is a start, not the limit; read each page in full.

- `index.md`: front matter `tech` and `updated`; the stack; the Repo Structure tree (rebuild it from the real tree, including
  `src/framework`, `src/elements`, `src/authoring`, `src/services`, `src/refs`, `src/prefs`, `src/data`, `test`, `e2e`,
  `visual-harness`, `scripts`, `tools`, `demo-vault`, and both workflows); the "is not" sentence naming `data-md-dse`;
  "Current Status" (v5.1.1, "No Live Preview mode support").
- `project.md`: the Processor and ComponentWrapper concept rows, "Compendium downloader", `data-md-dse`, the feature inventory,
  Known Limitations, "No test suite", the SDK version, the SCC format in the glossary.
- `architecture.md`: the overview and diagram, the legacy registration and legacy processor sections, the coexistence model,
  the migrated-elements table, the data-flow diagram, the design-decision table, and the extension steps (around lines 590 to
  784). At `76b5d63a` `src/drawSteelAdmonition/` holds only `EncounterData.ts` and five negotiation sub-views. Look at what
  `src/utils/RegisterElements.ts` still does before describing it. Check that every file named in the Framework v2 table
  exists and that its description still holds; for example, the rows that call Live Preview unimplemented.
- `conventions.md`: Vue files, the Vue Conventions section, `vue-tsc`, path aliases (compare `tsconfig.json`), class and CSS
  examples that no longer exist.
- `development.md`: the steps for adding an element. Derive them from a real element, for example `src/elements/counter/`, and
  from how `main.ts` registers it.
- `integration.md`, `ci-cd.md`, `troubleshooting.md`, `font-sizes.md`: read for the same kind of staleness and fix what is
  false. Leave what is true alone.
- `decisions/README.md`: fix the dead link `2024-03-01-adopt-vue-3.md` (the file is `2025-08-22-adopt-vue-3.md`) and any wrong
  status or missing row in the table. **Do not edit the ADR files themselves**; they are dated history.
- `AGENTS.md`: the "Legacy processor pattern" and "Framework v2 element pattern" bullets, and the "shared by both strategies"
  wording. Change only what is false.
- `README.md` and `CONTRIBUTING.md`: only if a statement about code layout is false.

How to write it:

- Correct what is false and remove what describes deleted code. Do not rewrite passages that are true, and do not reflow
  them; the diff should show only real changes.
- Trees and lists name directories and a few anchor files. No counts of elements, tests or files, and no "last release" line
  that goes stale with each release (point to `CHANGELOG.md` instead).
- One sentence of history is enough where it helps ("Vue 3 was used from 2025-08 and removed in 2026-07; see decisions/").
  Do not tell the migration story again.
- Features behind the `experimental` switch (see "7.0.0 release gate" in `AGENTS.md`) may appear in these developer docs, but
  must be marked as held back, not listed as shipped.
- Plain, literal sentences. No emojis.
- Other files cite headings in these pages. Before you rename or remove a heading, run
  `git -C <DSE> grep -n "repo-docs"` and keep every cited heading working (examples: architecture.md "Dark-mode material
  rule" and `experimental.ts`; integration.md "Sidebar host (D8)"; index.md links to `development.md#checks-before-a-pull-request`).

Out of scope: anything under `src/`, `test/`, `e2e/`, `visual-harness/`, CSS, config, `CHANGELOG.md`, the user docs in `docs/`,
and the workspace superproject. If you find wrong comments or dead code there, list them under `Follow-ups:`.

Commit in DSE as one commit: `docs(repo-docs): describe the current code layout, not the Vue 3 one (SC-745)`, with a short body.
**No Co-Authored-By line and no AI attribution of any kind.** Do not commit in the superproject.

## 3. Checks

Doc checks (write a small script in your scratch folder; do not commit it):

1. Every relative link in `.repo-docs/**/*.md`, `AGENTS.md`, `CONTRIBUTING.md` and `README.md` resolves to a file, and every
   `#anchor` to a heading.
2. Every path in backticks in the pages you changed (`src/...`, `test/...`, `*.ts`, `*.mjs`, and so on) exists in the tree, or is
   named as deleted or historical on purpose. List the deliberate exceptions in the report.
3. Every `ds-*` alias you list matches the aliases in the element definitions.
4. `git -C <DSE> diff --stat 76b5d63a` shows only `.md` files.

Gates. Read the battery table and the exit-code footgun in
`/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (the first 60 lines are enough). `node_modules` is
missing in a fresh worktree, so run `npm ci` first. Expected at develop `76b5d63a`:

| Gate | Expected |
|---|---|
| `npm run tsc` | clean, rc 0 |
| `npm run lint` | 0 errors / 1 warning, rc 0 |
| `npm run lint:review` | 0 errors / 42 warnings, rc 0 |
| `npx jest` | 15842 passed / 2 skipped / 0 failed |
| `npm run build` | rc 0; sha256 of `main.js` and `styles.css` equal to a build of `76b5d63a` |

For the build comparison, build once before your first edit and once at your commit, in the same worktree, and record both pairs of
hashes. Run build before jest (a stale `main.js` breaks jest). Do NOT run lifecycle, e2e, shots, freeze or parity.

## 4. Rules for running things

- `devbox run -c <DSE absolute path> -- bash <script file>`. Never `cd` inside a compound command. Exit codes must be captured
  inside the script file; `devbox run ... bash -c '...; echo $?'` always records 0. Do not pipe a gate into `tail`.
- Run each gate as one blocking foreground call with output redirected to a log file. No background jobs, no monitors.
- Scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc745-r1-impl/`. Use the Write tool for scratch files, with names
  that start with `sc745-r1-`. The parent folder is shared; do not read or delete anything else in it.
- Never key a wait-loop on a scratch filename or its contents. Read the process's own output.
- No `rm` with a shell variable or a glob in the path. Never `pkill`/`killall` by pattern.
- Never touch `.superpowers/` outside `sc745-dse-repo-docs-layout/`.
- You cannot SendMessage the owner. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question.

## 5. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc745-dse-repo-docs-layout/sc745-r1-report.md`. If the write is
blocked, return it inline. It opens with an executive summary of at most 10 lines. Then: what changed per page; for each false
statement you corrected, the file or symbol that proves the new text; gate results with log paths; the link-check result; anything
you were unsure about and how you settled it; `Drive-by fixes:`; `Follow-ups:`.

Your final text goes to the ticket-owner, not a human: verdict, commit sha, gate numbers, hashes, paths. No prose.

## 6. AMENDMENT (2026-12-24): the base is now develop 480d0381, not 76b5d63a

This overrides every `76b5d63a` above. Rebase onto 480d0381 (#266) and run all gates after the rebase. Expected: jest 15886
passed / 2 skipped; `main.js` sha256 40e687ad19c1a431ef47a359b1cc8e82125756a2bb44ef82b60cb34538a980b9; tsc, lint and lint:review
as in the table. #266 changed `.repo-docs/integration.md`; keep its text.
