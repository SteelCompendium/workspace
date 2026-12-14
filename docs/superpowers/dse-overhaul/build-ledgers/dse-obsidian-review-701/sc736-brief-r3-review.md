# SC-736 r3 — independent review brief

You are the independent reviewer for SC-736. You did not write this code. Execute and probe; don't just read.

## 1. Context loading

- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-obsidian-review-701/decisions.md` — the
  owner decisions O1–O6 and the rulings F1–F8 are the spec. Also read `scott-report-2026-12-13.md` (the Obsidian
  review's output) and the implementer reports `sc736-r1-impl-report.md`, `sc736-r2-impl-report.md` (same dir; read
  their executive summaries, then whatever you need).
- Worktree: `/home/scott/code/steelCompendium/worktrees/dse-obsidian-review-701`; plugin dir
  `.../draw-steel-elements`, branch `dse-obsidian-review-701`, HEAD `e0fbe811` (full `e0fbe8111f187b0c18ee82de4844eef2438a4cdb`); superproject worktree HEAD `b3420614`, base `2822d4ab` (tag 7.0.0). The
  diff under review is `git -C <plugin dir> diff 2822d4ab..HEAD`, plus the superproject worktree's `CHANGELOG.md`
  commit(s) on top of its base.
- `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (battery table, CURRENT numbers).
- You never call the tracker. You do not commit fixes — report them. (Read-only on source; gate runs are fine.)
- The main checkout's dse dirt (Scott's live vault) is expected; ignore it.

## 2. What to check

1. **Does 7.0.1 pass the review?** Run `npm run lint:review` and confirm it uses eslint-plugin-obsidianmd 0.6.0 and
   covers every path the review reported (`src`, `main.ts`, `e2e`, `visual-harness`, `jest.config.ts`,
   `package.json` deps). Independently: grep the whole repo (all tracked `.ts`/`.mts`/`.js`/`.mjs` outside
   `node_modules`, `main.js`, generated output) for `eslint-disable` and `innerHTML`/`outerHTML`/`insertAdjacentHTML`
   and list every hit. Any disable of an `obsidianmd/*` rule or `no-explicit-any`, or any HTML-string write, is a
   blocker.
2. **Behavior equivalence of every runtime change in `src/` and `main.ts`.** Particularly:
   - The CompendiumSyncService timers: which global do they use now? A timer on `activeWindow` dies with a popout
     window that closes; sync timers must keep running. Confirm cancel/clear pairs match.
   - Each `createEl` swap: same tag, classes, attributes, text, parent, insertion position, and namespace (an SVG
     element must not become an HTML element). Check `errorCard`, `undoNotice`, `mdTableWrap`, `DseSidebarView`,
     `SidebarPanel`, `rewriteSccAnchors`, `conditionColorHex`, `previewScrollPin`.
   - `previewScrollPin` style element per F2.
   - `CompendiumSearchModal` union/type guard: the sentinel row and file rows both still behave (select, render).
   - `ReferenceResolver` typing: no runtime change.
   - Removed type assertions: no change in emitted JS beyond formatting.
   - The `main.ts` trash path still calls `vault.trash(root, false)` (SC-653 D2).
3. **Build/deps:** `esbuild.config.mjs` externals equivalent; `builtin-modules` and `js-yaml` gone from
   `package.json` and the lockfile; nothing still imports them; `e2e/driver/loadYaml.ts` matches js-yaml's old
   semantics for the inputs e2e uses (empty, null, plain mapping).
4. **Guard tests** (`test/unit/build/reviewLintGuards.test.ts`) are not vacuous: mutate a copy (e.g. add a
   disable comment for `obsidianmd/prefer-window-timers` in a scratch file under src in a throwaway copy, or point
   the test at a fixture) and show it fails. Revert your probe; leave the worktree clean.
5. **Version + changelog:** `manifest.json`, `package.json`, `package-lock.json` (both top-level version fields),
   `versions.json` all say 7.0.1 with minAppVersion 1.13.0; dse `CHANGELOG.md` has a bare `## 7.0.1` heading above
   `## 7.0.0`; the workspace CHANGELOG entry sits under `## Unreleased` in the worktree superproject (not the main
   checkout).
6. **Re-run gates yourself**: tsc (incl. `-p e2e`), `npm run lint`, `npm run lint:review`, `npx jest`,
   `npm run build` (sha256 of `main.js`, `styles.css`; styles.css must be
   `cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1`), `npm run shots` + freeze (656; 280/280,
   0 FAILED), `npm run parity` (0/0/24). **Then the FULL lifecycle (all 7 `--only` parts per dse-verify; expect
   63/64, the only failure G-S112 = SC-719) and the FULL e2e (expect `OBSIDIAN-E2E done: 1008/1024 ok, 0 failed,
   16 known-bug, coverage: 560/560 pairs`) on HEAD** — these are the landing runs for this sha (the implementer's
   full runs were on an earlier sha). A single e2e failure: re-run that spec alone and report both results.
   Note the ruling F3a in the ledger (sentence-case override dropped under 0.6.0) — check it is config-only.

## 3. Footguns

- `devbox run -c <abs plugin dir> -- bash <script file>`; never `cd` in a compound command; devbox eats `$?` —
  record exit codes inside the script file and read each gate's own summary line.
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc736-r3-review/`,
  uniquely named files, written with the Write tool.
- `git -C <absolute path>` for every git command.
- Foreground, blocking gate calls with output redirected to a log; no `run_in_background`, no Monitor. Poll a
  gate's own log/rc file if it must outlive a call. Never key a wait on a scratch filename or its contents.
- Never `pkill` by pattern; kill only a PID whose `readlink /proc/<pid>/cwd` is inside this worktree. No glob `rm`,
  no `rm` with a variable path; never `rm -rf` under `.superpowers/` or a `/tmp` glob.
- If the report write is blocked, return the report inline.
- You cannot `SendMessage` me. If you need input, end with `STATUS: NEEDS_CONTEXT` and the question. Any message you
  do send must start with `SC-736:`.

## 4. Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-obsidian-review-701/sc736-r3-review-report.md`,
opening with a ≤10-line executive summary (verdict: LAND-READY / FIX-FIRST, counts by severity, gate numbers).
Findings by severity (BLOCKER/HIGH/MEDIUM/LOW/INFO) with file:line, failure scenario, and the prescribed fix.

## 5. Return contract

Your final text goes to the ticket-owner: verdict, finding counts with one line each, measured gate numbers, and
the absolute path of every artifact. No prose.
