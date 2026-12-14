# SC-737 r1 — implementer brief

## 1. Context

- Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-review-warnings-701/decisions.md`
  (the ledger: owner trace + decisions D1–D6) and `scott-report-2026-12-14.md` in the same dir (the review output).
- Worktree: `/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701`. Plugin repo:
  `/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701/draw-steel-elements`, branch
  `dse-review-warnings-701`, at `1c7300bd` (= origin/develop). Run `git -C <plugin path> fetch origin` and confirm
  `origin/develop` is still `1c7300bd`; if it moved, rebase onto it and report the new base.
- Verify `pwd`/paths before any write. **Use `git -C <absolute path>` for every git command; never `cd X; git …`.**
- The workspace-level files live in YOUR worktree's superproject at
  `/home/scott/code/steelCompendium/worktrees/dse-review-warnings-701/CHANGELOG.md` — never under
  `/home/scott/code/steelCompendium/workspace/`.
- The main checkout's dse dirt (`demo-vault/Welcome.md`, `demo-vault/.obsidian/appearance.json`, untracked
  `compendium-manifest.json`, `demo-vault/*.md`) is Scott's live vault — expected, not yours, don't touch it.
- **You never call the tracker (Linear)** — not to read, not to post.
- Commit after every coherent step.

## 2. Task (decisions quoted verbatim from the ledger)

> **D1. Fix "Direct Filesystem Access" by keeping gray-matter out of the bundle.** esbuild `alias` maps
> `gray-matter` to a small DSE stub that throws a clear error if ever called. Prove first that no DSE runtime path
> reaches the SDK's markdown readers. Add a build-time guard: the production build fails if `main.js` contains
> `require("fs")`, `require("node:fs")` or `eval(`. Expected main.js: 0 `require("fs")`, 0 `eval(`, 1 `new Function`
> (ajv). Jest keeps resolving the real package (no test change needed).

Notes: the gray-matter user is `node_modules/steel-compendium-sdk/dist/io/markdown/MarkdownFeatureblockReader.js`.
Prove D1's precondition by grep over `src/` + `main.ts` (every SDK symbol DSE imports at runtime, and that none is a
Markdown reader/parser that reaches gray-matter). If DSE DOES call it somewhere, stop and return
STATUS: NEEDS_CONTEXT with the call sites. The stub must lint clean under both `npm run lint` and
`npm run lint:review` (no disable comments — SC-736 O1/O2 still bind). Also report main.js size before/after and the
counts of `require("fs")`, `eval(`, `new Function`, `esprima` in the new main.js. Make sure the esbuild externals are
otherwise unchanged and the dev (watch) build still works.

> **D2. fast-uri:** lockfile-only update to the newest 3.1.x; `npm audit` shows no fast-uri advisory afterwards.
> Other advisories are listed, not chased.

> **D3. CSS duplicate declarations** (11 sites in `styles-source.css`: 433, 437, 10220, 10554, 10560, 10631, 10672,
> 10678, 10726, 11088, 11252, 11257 at `1c7300bd`): delete the overridden earlier declaration of each pair. Freeze
> 280/280 and parity 0/0/24 must hold. A pair that is not a plain override is reported and left.

Note: the line numbers are the review's (the declaration it flags is the later duplicate). `styles.css` is generated
from `styles-source.css` by the build — edit the source, rebuild, commit both if the repo tracks both. List every
deletion (line, selector, property, removed value, kept value) in the report.

> **D6. 7.0.2 prep rides on this branch:** version 7.0.2 in `manifest.json`, `package.json`, `package-lock.json`,
> `versions.json` (`"7.0.2": "1.13.0"`); dse `CHANGELOG.md` bare `## 7.0.2`; workspace `CHANGELOG.md` bullet under
> `## Unreleased`. Release notes and the commands script are owner-written into this ledger dir. No agent runs a
> release step.

Follow the 7.0.1 entries as the pattern (dse `CHANGELOG.md` `## 7.0.1`; workspace `CHANGELOG.md` dated 7.0.1
section). User-facing wording, plain: no feature change; the plugin no longer bundles an unused library that
could read files outside the vault; a dependency with a security advisory is updated. **Never create a tag or a
release, never push anything** (dse `main` especially).

Out of scope (D4 — do NOT touch): every e2e warning, `main.ts` trash, `previewScrollPin.ts`, the harness shim,
CSS browser-feature / `:has` / `!important` warnings, `visual-harness/sc191`/`sc379`, ajv's `new Function`.

Report as `Drive-by fixes:` anything tiny you fixed in a touched file, and `Follow-ups:` anything you left.

## 3. Gates — `dse-verify` skill (`/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`)

Read its battery section and footguns. Expected at the end (baseline at `1c7300bd` in parentheses):

- tsc (incl. `tsc -p e2e`) and lint clean · `npm run lint:review` 0 errors / 41 warnings (same)
- jest 15477 passed / 1 skipped after a shots run (+ any test you add)
- `npm run build` passes with the new guard; new main.js hash reported; styles.css hash reported
- shots 656 · freeze 280/280 · parity 0 / 0 / 24
- Run `npm ci` first in the fresh worktree (and after the fast-uri lockfile change).
- Lifecycle and full e2e are NOT yours this round — the independent reviewer runs them on your final sha.

## 4. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-review-warnings-701/sc737-r1-impl-report.md`.
Open it with a ≤10-line executive summary.

## 5. Return contract

Your final text goes to the ticket-owner, not a human: raw facts only — STATUS (DONE / DONE_WITH_CONCERNS /
NEEDS_CONTEXT / BLOCKED), plugin HEAD sha + commit list, superproject worktree sha, measured gate numbers, main.js and
styles.css sha256, and the filesystem path of every evidence artifact (report, logs). No prose.

## 6. Footguns (each cost real time once)

- If the report-file write is blocked by your harness, return the report inline.
- Never key a wait-loop on a scratch filename or its contents — the scratch dir is pre-populated across sessions and
  branches, and a stale log from another branch will match. Read the process's own output, or write to a per-run
  unique path.
- Redirect long-running output to a file rather than streaming it — the 600 s stream watchdog kills silent agents.
- Run each gate as ONE blocking foreground call; no `run_in_background`, no Monitor. Split long ones to stay under
  the 10-minute tool timeout.
- Devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/dse-review-warnings-701/draw-steel-elements -- bash <script-file>`.
  Never `cd` inside a compound command. Devbox's sh wrapper eats `$?`/`$PIPESTATUS`, and piping a gate (`| tail`)
  eats failures: run gates from script files that write exit codes to files, and read each gate's summary line.
- Scratch: use a private subfolder
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc737-r1-impl/`
  with uniquely named scripts/logs; write files with the Write tool. No `rm` with a variable or glob target; never
  `rm -rf` anything under `.superpowers/` or `/tmp` that you did not create and record.
- Never `pkill`/`killall` by pattern. Kill only a PID whose command line or `/proc/<pid>/cwd` is inside your worktree.
- You cannot `SendMessage` me — a depth-2 agent cannot address its parent, and `to: 'main'` reaches the dispatcher,
  not me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question. If you ever send a message
  anyway, its FIRST WORD must be `SC-737:`.
