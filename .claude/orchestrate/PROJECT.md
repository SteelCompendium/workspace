# Steel Compendium — orchestration project adapter

The file `orchestration:orchestrate` (dispatcher) and `orchestration:ticket-owner` (Fable
owner) both read at session start. **Project facts and pointers only** — the universal
doctrine (roles, tiering, ledger discipline, review pipeline, stall-watching, comment style,
posting script) lives in those two skills and is not repeated here.

Main checkout: `/home/scott/code/steelCompendium/workspace`. Read the workspace `CLAUDE.md`
(rule 1: worktree isolation; the doc-routing table) before anything else.

---

## 1. Tracker

- **Linear**, team **Steel Compendium** — issue keys `SC-*`.
- **`.claude/skills/linear-flow/SKILL.md`** owns exactly two things here:
  **screenshot/attachment conventions** (Scott reviews visual work from images on the ticket
  — inline in comments, next to the text that explains them) and the **thin-ticket rule**.
- **Status and label semantics are the plugin's** — `orchestration:ticket-owner` §8 is
  authoritative (Todo / In Progress + `Needs Review` / Awaiting / Backlog / terminal). Where
  `linear-flow`'s copy of that table drifts, the plugin wins.
- Posting still goes through the plugin's `linear-post.py` with the mandatory
  `--model/--role/--session` flags — never a raw MCP comment call. `linear-flow`'s older
  upload instructions are superseded by the script; its screenshot *conventions* are not.

## 2. Worktrees

**Creation is the TICKET-OWNER's job.** The dispatcher assigns only the worktree *name*
(ticket slug, e.g. `sc198-scroll`) and serializes landings; it never creates or finishes a
worktree for an owner.

```bash
cd /home/scott/code/steelCompendium/workspace
just wt-new <name>          # → /home/scott/code/steelCompendium/worktrees/<name>
```

`wt-new` creates a superproject worktree at `../worktrees/<name>`, initialises every
submodule against the main checkout's object store, puts **every submodule on a branch named
`<name>`** (never detached), and makes a scratch `data/`.

**Concurrent `wt-new` by several owners is safe and needs no serialization** — it only adds
a worktree and aborts if the path already exists. Only *landings* serialize.

- **The main checkout is shared global state — implementation NEVER happens there**
  (workspace `CLAUDE.md` rule 1). `just deploy*` / `just sync` reset submodules to
  `origin/<tracked>` and silently discard uncommitted work sitting there. Every worker brief
  must give the worktree path and say to verify `pwd` before any write.
- **Worktree submodule clones have independent refs — `git fetch` inside the clone**, not in
  the main checkout. A rebase brief must carry the sha the owner wants, not "latest".
- **Teardown:** `just wt-rm <name>` (refuses on any dirt, then `rm -rf`s the tree). The
  ledger dir is gitignored — copy out anything worth keeping first (§6).
- `just wt-finish <name>` is a **landing** mechanic and belongs to the dispatcher via
  `land-stack` (§5). Owners report land-ready and stop.
- Mechanics and footguns of submodules-in-worktrees: **`docs/worktrees-and-submodules.md`**.

## 3. Tracked branches at landing

Every branch rebases onto its repo's tracked branch before landing:

| Repo | Tracked branch |
|---|---|
| `draw-steel-elements` | **`develop`** — SC-163 two-branch model: `develop` = mainline, `main` = released content only |
| `data-sdk-npm`, `data-gen` | **`v3`** (`main` is the deprecated v2 line) |
| `steel-etl`, `v2`, `compendium`, `statblock-adapter-gl-pages`, `steelCompendium.github.io`, the workspace superproject | **`main`** |

Policy owner: **`docs/git-workflow.md`** (remotes — one `origin` per repo, no fork remote;
the two-commit rule: commit inside the submodule, then commit the superproject pointer bump).

## 4. Gates

- **`draw-steel-elements` → the `dse-verify` skill** (`.claude/skills/dse-verify/SKILL.md`).
  It owns the whole battery in order (tsc, lint, jest, lifecycle `npm run obsidian-lifecycle`,
  e2e `npm run e2e`, shots, freeze check, parity last, optional obsidian-shots), the devbox
  command shapes, the freeze/parity rules, and the **current expected numbers**. **Lifecycle
  and e2e are required to land every `draw-steel-elements` change** (e2e: Scott, SC-408,
  2026-10-18, "make it required to land future changes"); a full e2e run must end `0 failed`
  with `coverage: Y/Y pairs`. Briefs must point at it *and* state the numbers current at
  dispatch — read them out of the skill at dispatch time; they move (baseline line counts,
  declared-deferral set).
- **Plugin CI runs `test`, `e2e`, `shots-freeze` and `lifecycle` (GitHub #323, #333)** on every PR and every push
  to `develop` and `main`, with no retries: tsc, lint, `lint:review`, jest, build, parity and the `--check-parts`
  drift guard in `test`; the full e2e in `e2e`; shots and the freeze check in `shots-freeze`; the lifecycle gate as
  `lifecycle-part` 1 to 7 plus the aggregate `lifecycle`. Lifecycle stays a required LOCAL gate for landing any
  `draw-steel-elements` change (the rule above is unchanged). No lifecycle scenario is known to be flaky (`G-S61`, #365, and `G-S11`, #347, are fixed). The check names to make required on `develop` and `main` are **`test` and `shots-freeze`**, and
  **`lifecycle`** (the aggregate, never the `lifecycle-part (N)` cells), which may now be added
  (#347 is fixed; not set yet); `e2e` at Scott's call. Setting them is a repository setting and Scott's step; neither #323 nor #333 did it. Job details,
  caches, minutes and the flake history: `dse-verify`, "CI: Plugin CI runs four gates". A green CI run is a second,
  independent run of the gates, not a replacement for running them before landing.
- **Everything else** gates through the sub-repo's own `CLAUDE.md` / `just` recipes. The dev
  environment is devbox everywhere — see footgun §8.1 before running anything.

## 5. Landing

- **`land-stack` skill** (`.claude/skills/land-stack/SKILL.md`) — owns the landing
  procedure: `just wt-finish` / `just wt-rm`, unstaged submodule pointer bumps, untracked
  scratch tripping the dirty check, stale worktree pins, fast-forward verification.
- Run it **from the main checkout only**, **one effort at a time**, by the **dispatcher**.
- The main checkout must be clean when landing starts; `.superpowers/` scratch is gitignored
  but stray generated files are not.
- **The main checkout's dse dirt is expected — owners need not report it.** A modified
  `demo-vault/Welcome.md` plus untracked `compendium-manifest.json` / `demo-vault/*.md` is Scott's
  live vault; the dispatcher stash-wraps it at every landing (`land-stack` §2c), which also
  refreshes its mtimes. Say so in briefs so workers don't flag it as foreign changes.

## 6. Ledgers, scratch, handoff

| What | Where |
|---|---|
| Effort ledger + reports (incl. `decisions.md`) | `.superpowers/sdd/<effort>/` in the **main checkout** |
| Handoff file | `docs/handoffs/HANDOFF.md` (tracked; the `creating-handoffs` skill owns its format) |
| Ledgers preserved at landing | `docs/superpowers/dse-overhaul/build-ledgers/` (tracked) |

- `.superpowers/` is **gitignored and machine-local**, and `.superpowers/sdd/` is **shared
  global state across every concurrent effort** — worktrees isolate code, not this dir.
  **Prefix every ledger, brief, report and diff with the effort ID.** A bare `progress.md`
  or `task-3-report.md` gets silently overwritten by whichever agent finishes last; this has
  already destroyed real build history (`docs/working-preferences.md` →
  "`.superpowers/sdd/` is shared global state").
- Anything worth keeping gets copied to the tracked `build-ledgers/` dir at landing — before
  `just wt-rm`.
- **Workspace-level doc edits made *during* orchestration are dispatcher-permitted
  bookkeeping in the main checkout** — routing-table updates per the `CLAUDE.md` table, skill
  and docs fixes, and `CHANGELOG.md` promotion at deploy. That is the whole permitted set
  alongside the handoff file and ledger snapshots; code changes still only ever happen in
  worktrees, by workers.

## 7. Freeze-delta flow (division of labor)

**Since GitHub #323 (2026-12-19) the freeze baseline is a tracked file in the plugin repo**,
`draw-steel-elements/visual-harness/freeze/baseline.sha256`, checked by `npm run freeze` (it was a
machine-local file the dispatcher edited). What did not change: agents NEVER change an existing
baseline line on their own; only Scott's explicit sanction does.

The flow: a branch that moves frozen print bytes ships before/after crops and the
`npm run freeze -- --print-lines` output (the ready-to-paste lines, verified deterministic across 2
runs). No `rebaseline.txt` for a dispatcher to apply. The **ticket-owner** puts the sanction ask on the
ticket and eyeballs the crops first. **Only after Scott's explicit sanction**, the lines are
COMMITTED to `baseline.sha256` in that branch; the commit message cites the sanction, and his quote on
the ticket stays the record. Then a dated entry goes into `dse-verify`'s SKILL.md. Until that commit
is in, the `shots-freeze` check is red on the branch, by design. Widenings (additions only) need no
sanction and are committed with the fixture that creates them. There is no dated backup file: git
has the history. `dse-verify` owns the baseline operations (widening, sanctioned rebaseline,
retirement, capture-artifact correction) and their worked examples — read it before touching a hash
line.

## 8. Project footguns

Each cost real time once. Every one belongs in the briefs it applies to.

1. **Devbox exit codes.** Go/Node/Python/just are **not on the system PATH** — activate
   devbox first, and `devbox run --` runs from the devbox project root ignoring your shell's
   `cd`, so always wrap: `devbox run -- bash -c 'cd <repo> && <cmd>'`. Devbox's `sh` wrapper
   **eats `$?` / `$PIPESTATUS`**, and piping a gate (`| tail`) eats failures outright.
   Run gates via wrapper script *files* that capture the code, or bare commands with output
   redirected to files. Devbox also resolves its **project** from the CALLER's cwd (an upward
   search for `devbox.json`), not from the `bash -c 'cd …'` target: launched from inside
   `draw-steel-elements/` you get the plugin's devbox (which, since SC-411, carries
   `nodejs@24`), from elsewhere the workspace's — use `devbox run -c <dir> -- …` to pick one
   explicitly.
2. **`npm ci` after any rebase that changed `package.json`'s obsidian version** — stale
   `node_modules` produce phantom `tsc` errors.
3. **A brief that names a WORKSPACE-level file sends the agent to the shared main
   checkout.** Twice on SC-169 (2026-08-18) an agent wrote `DESIGN.md` / `CHANGELOG.md` into
   `workspace/` instead of `worktrees/<env>/`. Briefs must say explicitly: *"the
   workspace-level files live in YOUR worktree's superproject at
   `/home/scott/code/steelCompendium/worktrees/<env>/DESIGN.md` — never under
   `/home/scott/code/steelCompendium/workspace/`."*
4. **A worktree's SUPERPROJECT pin goes stale and fails doc-reading tests** (bit twice,
   2026-08-23: SC-183 and SC-188 rebase rounds). `git rebase origin/develop` updates the
   *submodule* branch but leaves the worktree's superproject checkout wherever it was cut, so
   workspace-level docs there are frozen in the past. `token-coverage.test.ts` reads
   `docs/superpowers/dse-overhaul/D3-token-map.md` by candidate-path search and finds the
   stale copy first — after SC-185 landed 12 new `--dse-fs-*` rows, every older worktree
   reported a phantom red. **Diagnose by comparing the two copies** (`grep -c` the new token
   in the worktree's copy vs the main checkout's) before believing the failure, and clear it
   with the test's own `DSE_TOKEN_MAP_PATH` override pointed at the main checkout. Not a code
   defect and never a reason to edit the branch.
5. **`git checkout -- .` in `v2` DESTROYS hand-authored source** (SC-90, 2026-08-23 — it cost
   that agent its JS + CSS edits once). `v2/docs/` is mostly generated, but
   `docs/javascripts/` and `docs/stylesheets/` are **hand-authored and tracked** and live
   *inside* that tree, so the reflexive "clean the generated dirt" recipe reverts real work.
   Safe form, and the one briefs must specify:
   `git clean -fdq docs site && git checkout -- docs/Browse docs/Read docs/scc`
   plus the two files `gen --all` writes *outside* those subtrees — `v2/docs/pins.md` and
   `steelCompendium.github.io/docs/api/v1/{index,scc}.json` — which that form leaves dirty
   (found on SC-179, 2026-09-06): `git -C v2 checkout -- docs/pins.md` and
   `git -C steelCompendium.github.io checkout -- docs/api/v1/`.
   (restore only the genuinely generated subtrees; never blanket-checkout `docs/`).
6. **The freeze baseline is `draw-steel-elements/visual-harness/freeze/baseline.sha256`, in the plugin
   repo (since GitHub #323, 2026-12-19); nothing about it is machine-local any more.** `npm run
   shots` renders on its own fontconfig and vendored fonts, so the bytes are the same on every Linux
   machine and on GitHub's runner; a new Linux machine has nothing to regenerate (macOS cannot match
   them). The retired `.superpowers/sdd/freeze-baseline.sha256` and `check-freeze.sh` (280 lines)
   must not be used: they miss the 40 lines added by #323.
7. **Never `rm -rf` the shared `.superpowers/` dir (2026-09-06: an SC-306 session did, and
   deleted every effort's ledger plus the freeze tooling).** Delete only your own effort's
   prefixed subdirectory. Briefs that tell a worker to tidy scratch must say this. (The freeze
   tooling no longer lives there: since #323 it is `npm run freeze` in the plugin repo, so a wipe
   costs ledgers only.)

8. **Never run `steel-etl site` with `pipeline.yaml` (2026-09-07, SC-308: it emptied a
   worker's steel-etl working tree, losing a full round of uncommitted work).** The only
   site config is `v2/site.yaml` (`./steel-etl site --config ../v2/site.yaml`). Without
   `docs_dir`, the builder resolved its output to the cwd and `cleanDocsDir` wiped it.
   steel-etl `ff0614b` now refuses an empty/cwd/`.git` `docs_dir`, but briefs must still
   name the config explicitly — and workers must commit after every coherent step so
   nothing sits uncommitted through a gate or build.

9. **Never `pkill`/`killall` by a bare command pattern (2026-09-24, SC-338).** A worker ran
   `pkill -9 -f "npm run shots"` and `pkill -9 -f chrome-headless-shell` to clear its own
   hung run and killed SC-243's concurrent, legitimate shots run in another worktree. Every
   concurrent effort runs the same gate commands, so a pattern like that matches all of them.
   Kill only by PID, and only a PID whose command line contains **your own worktree path**
   (`pgrep -af "worktrees/<name>/"`, then check each line before killing it). Put this rule
   in every brief that runs `shots`, `parity` or `obsidian-*`.
   **Gap (2026-10-21, SC-466):** the shots run's `node visual-harness/shoot.mjs` process has
   no worktree path in its command line, so `pgrep -af` cannot pick it out. To check a PID's
   owner, read `readlink /proc/<pid>/cwd` (it must be inside your worktree) or walk to its
   parent `devbox run -c <your worktree path>`.

10. **A failed `cd` puts a worker's git commands in the MAIN checkout (2026-09-28, SC-318).**
   A worker's `cd` into its scratch clone failed. The chained `git remote set-url` and
   `git reset --hard origin/develop` then ran in the shared main checkout, where they
   re-pointed the superproject's origin at the DSE repo and reset it to a DSE commit. The
   worker restored it (verified: origin, HEAD, submodules and Scott's vault dirt intact), but
   a push would have been catastrophic. Briefs must require **`git -C <absolute path>`**
   for every git command, never `cd X; git …`. Scratch clones are made with
   `git clone`/`git worktree add` into an absolute path and are never re-pointed.

11. **Never `rm -rf` a shared `/tmp` glob (2026-10-19, SC-453).** An implementer ran
   `rm -rf /tmp/dse-obsidian-lifecycle-*` to tidy its own lifecycle scratch. Every concurrent
   effort's lifecycle vault matches that glob, so it could delete another run's vault
   mid-gate, which then fails with a missing vault rather than a code fault. Same rule as
   footgun 9: delete only a path you created and recorded, never a pattern. Briefs that
   run `obsidian-lifecycle` or `e2e` must say this.

12. **The session scratchpad is shared by every agent: never use a generic script name
   there (2026-10-20, SC-422/SC-432).** Owners and workers inherit the dispatcher's
   scratchpad directory. Two reviewers both wrote `<scratchpad>/gate.sh`; the SC-432
   reviewer's copy replaced the SC-422 reviewer's, so SC-422's e2e run went into the
   sc432 worktree and wrote over the SC-432 reviewer's e2e log. Briefs must require a
   private subfolder named for the ticket, role and agent (e.g.
   `<scratchpad>/sc422-r2-<agentId>/`) and uniquely named scripts and logs inside it.

13. **A background worker can hang for hours on one Bash call that has no process behind
   it (2026-10-21, SC-326/456/457/471).** Four workers each sat 1–4 hours on a Bash
   tool_use with no tool_result and no live process, most likely blocked on a permission
   prompt nobody was there to answer. The calls were a compound `cd X && devbox run -- bash -c
   "cd Y && …"`, a heredoc write into scratch, `rm -f $S/*.rc` (a glob delete) and a `cp` into
   scratch. Their owners waited for a completion that never came. To spot it: the worker's
   transcript ends in a `tool_use`, there is no matching process (`ps` grep by worktree name),
   and the timestamp is long past any gate's runtime. To fix it: `TaskStop` the worker, then
   `SendMessage` it to resume from its transcript and re-run the step another way. Briefs
   should say: `devbox run -c <abs path>`, never `cd` inside a compound command, the Write tool
   for scratch files, and no glob `rm`.
   **Exit codes under this pattern (SC-466):** `devbox run -c <path> -- bash -c '…; echo rc=$? > f'`
   always records 0, even on a real failure (footgun 1). Record exit codes from a script file run
   through devbox (`devbox run -c <path> -- bash <script>`), and read each gate's summary line.
   **Background gates stall workers too (2026-10-21, SC-482, three times; SC-422/SC-466 once each):**
   a worker that starts a gate with `run_in_background` and then waits for its completion notice
   can wait forever, because the notice never wakes it. Briefs should say to run each gate as one
   blocking foreground call (split lifecycle/e2e/shots into separate calls to stay under the
   10-minute tool timeout), with no background jobs or monitors. If a gate must run in the
   background, the worker should poll the gate's own log or exit-code file, not wait for a notice.
   **`rm` with a shell-variable target is always held (2026-10-22/23, dispatcher + SC-489):** Claude
   Code's built-in safety check refuses or prompts on any `rm` whose path is a variable expansion
   (`rm -f $S/$g.rc`, `rm -f $B/$N/x`), even inside a gate loop. In a background worker that prompt is
   never answered, so the call hangs. Briefs: no `rm` with variables. Write logs and exit codes to fresh,
   uniquely named files, overwrite with `>`, or use a literal absolute path or `"${S:?}"/file`.

**Provenance for two plugin-side footguns.** The plugin states these rules without ticket
keys (they generalise); the evidence is this project's, and lives here:

- **Parked-on-a-background-job** (`orchestration:orchestrate` §5, `ticket-owner` §4.1) — three
  occurrences in one day, **2026-08-23: SC-183, SC-189, and the SC-187 rebase round.**
- **Scratchpad stale wait-loop** (`ticket-owner` §4 brief footguns) — **SC-160 fix round,
  2026-08-17**: an agent keyed a wait-loop on a scratch log's contents, matched a stale log
  from a different branch, and read a false `FREEZE VIOLATED`.

## 9. Scott's standing rules

**`docs/working-preferences.md` is required reading** — it owns Scott's collaboration
conventions. The three that bite orchestration hardest:

- **Scott is colorblind** (2026-08-09). Never let hue be the only channel for a state, and
  **name the colors in prose** in every ask and evidence caption. Blue-vs-purple must never
  carry meaning alone.
- **Deploys are Scott's call.** Never run `just deploy*` unprompted; landing source to `main`
  is a separate decision from deploying. Prep his actions (npm publish, `gh release create`)
  down to a queued 5-minute copy-paste and hand them over.
- **⛔ NEVER create a tag or release on `draw-steel-elements`** (standing order,
  2026-07-31) — no tags, not even RC tags. This is scar tissue: `6.0.0-rc1` auto-updated
  ~120 real users and got the plugin delisted from the community store. Tagging is Scott's
  action alone; a beta ships via BRAT, not a tag.

## 10. New-machine bootstrap

Everything that matters is in the repo; a fresh machine needs:

1. `git clone --recurse-submodules git@github.com:SteelCompendium/workspace.git` (or
   `just bootstrap` after a plain clone), plus **devbox** installed.
2. Claude Code, logged in to the account with Fable + Opus/Sonnet access.
3. The **orchestration plugin** installed (it carries `orchestrate`, `ticket-owner`, and
   `linear-post.py`) and `LINEAR_API_KEY` available — env var, or the first line of
   `~/.config/linear/api_key`.
4. The **Linear MCP server** connected — it is user-level config, not in the repo; without it
   the gating loop is blind. Verify with a `list_issues` call.
5. Nothing to regenerate for the freeze check: its baseline is in the plugin repo (§8.6). To run
   the three real-browser gates here: Playwright's Chromium for `npm run shots`
   (`npx playwright install --with-deps chromium`) and Xvfb for `npm run e2e` and
   `npm run obsidian-lifecycle` (devbox provides it); the Obsidian versions download on first
   use. `CONTRIBUTING.md` in the plugin repo lists what each needs.
6. Create a **Linear personal API key** and save it as the first line of
   `~/.config/linear/api_key` (mode 600), or export `LINEAR_API_KEY` — the posting script
   requires this; MCP auth does NOT cover the script (step 3 above restates the requirement,
   this step is what actually creates the key on a fresh machine).
7. Start dispatcher sessions on **Sonnet** (`/model sonnet`) at the **default effort** —
   the skill asserts the model but cannot set it. Don't lower the effort: landings are
   where a hurried dispatcher does damage, and on plugin **0.2.0+** the session's level no
   longer reaches the owners anyway (their agent definitions carry their own).
