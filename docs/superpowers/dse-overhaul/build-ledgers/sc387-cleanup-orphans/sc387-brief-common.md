# SC-387 survey — common rules (read fully before any command)

## Context loading
- Ledger: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc387-cleanup-orphans/decisions.md (read it; it quotes the ticket verbatim).
- Your own worktree: /home/scott/code/steelCompendium/worktrees/sc387-cleanup-orphans . Its dse clone is
  /home/scott/code/steelCompendium/worktrees/sc387-cleanup-orphans/draw-steel-elements (branch `sc387-cleanup-orphans` @ 44bab481 = dse origin/develop at dispatch).
- Mechanics of submodules-in-worktrees: /home/scott/code/steelCompendium/workspace/docs/worktrees-and-submodules.md
- Where landed efforts are recorded (use these to map a branch to a ticket and to learn whether it was landed, abandoned, or a rejected variant):
  - /home/scott/code/steelCompendium/workspace/docs/handoffs/HANDOFF.md (large; grep it, do not read whole)
  - /home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/ (preserved per-effort ledgers; grep)
  - /home/scott/code/steelCompendium/workspace/.superpowers/sdd/<effort>/ (live ledgers, machine-local)
  - dse `CHANGELOG.md` and `git log origin/develop` subjects (most carry `(SC-NNN)`).
- **Workers never call the tracker (Linear)** — not to read, not to post. Return ticket keys; the owner looks up their status.

## Tracked branches
dse: `develop` is mainline; `main` = released content only (6.0.x line; there is a `hotfix/6.0.2` line). A commit counts as landed if it reached origin/develop OR origin/main.

## HARD RULE: you are READ-ONLY everywhere except three places
Allowed writes ONLY:
1. Your report file in the ledger dir (path given in your task brief).
2. A private scratch folder `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc387-<your round id>/` — uniquely named files inside it.
3. Refs under `refs/sc387/*` in YOUR dse clone (above), e.g.
   `git -C /home/scott/code/steelCompendium/worktrees/sc387-cleanup-orphans/draw-steel-elements fetch <other repo path> '+refs/heads/*:refs/sc387/<source-name>/*'`
   — fetching other repos' branches INTO your clone is how you compare them centrally. You may also `git -C <your dse clone> fetch origin`.

Everything else is somebody's live state (other agents are working in some of these worktrees right now):
- NO checkout, switch, reset, stash (incl. stash pop/drop), commit, merge, rebase, branch -d/-D, push, tag, gc, prune, `worktree prune/remove`, `submodule update`, `npm` anything, in any repo other than your own clone.
- NO `git fetch` inside another worktree's clone or inside the main checkout's repos (fetch FROM them into your clone instead).
- Use `git --no-optional-locks status --porcelain` (and `-C <abs path>`) so you never take another repo's index.lock.
- Every git command uses `git -C <absolute path>`; never `cd X && git …` (a failed cd once put a worker's git commands in the shared main checkout).
- Never `rm` with a glob or a shell-variable target; never `rm -rf` anything under `.superpowers/`; never pkill/killall.
- Never `tag` or create a release on draw-steel-elements (Scott's standing order).
- The main checkout's dse has expected dirt: modified `demo-vault/Welcome.md` plus untracked `compendium-manifest.json` / `demo-vault/*.md` — that is Scott's live vault. Record it as "expected (Scott's vault)", do not flag it.

## How to decide "landed"
For each branch tip / commit range not reachable from origin/develop or origin/main, try in order and record which test settled it:
1. Reachability: `git merge-base --is-ancestor <tip> origin/develop` (or origin/main).
2. Patch-equivalence: `git cherry origin/develop <tip>` — `-` lines are already upstream under another sha.
3. Content-equivalence (squash/rebased landings): `git merge-tree --write-tree origin/develop <tip>`; if the resulting tree equals `origin/develop^{tree}`, the branch adds nothing new. If it conflicts or differs, inspect `git diff origin/develop...<tip> --stat` and the subjects, and check whether develop already has the same change under a different shape (grep develop for distinctive strings from the diff).
4. Ledger evidence: the effort's ledger/handoff says "landed", "abandoned", "rejected variant", "superseded by <x>".

## Buckets (assign exactly one per branch/worktree)
- LANDED — content is on develop/main by test 1–3. Name the test.
- SUPERSEDED — not on develop, but a ledger/handoff shows it was intentionally dropped (rejected design variant, evidence/mock branch, replaced by a later effort). Quote the line that says so, with file path.
- ACTIVE — belongs to a ticket currently in flight (see ledger "Owner decisions").
- ORPHAN-WORK — genuine unlanded change with no record of being intentionally dropped. For each: ticket key (best guess + evidence), what it changes (files, +/- lines, one line of meaning), last commit date, whether it still applies cleanly to origin/develop (merge-tree conflict yes/no).
- EMPTY — branch tip equals its base / no commits of its own.
- UNKNOWN — you could not decide; say what is missing.
Also record, separately, any UNCOMMITTED dirt (modified/untracked files) and any stashes, with file lists — uncommitted work is the most likely place for half-done work to be lost.

## Execution footguns
- Devbox is NOT needed: git is on the system PATH. Do not run gates, builds, or npm.
- Redirect long output to files in your scratch folder rather than streaming it (the 600s stream watchdog kills silent agents). Run everything in the foreground; no background jobs, no Monitor.
- Never key a wait or a conclusion on a pre-existing scratch filename — the scratch dir is shared across sessions and branches. Write fresh, uniquely named files.
- Use the Write tool for scratch files, not heredocs.
- If the report-file write is blocked by your harness, return the report inline.
- You cannot SendMessage your owner (a depth-2 agent cannot reach its parent; `to: "main"` goes to the dispatcher). If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question. If you ever message anyway, the FIRST WORD must be `SC-387:`.

## Return contract
Your final text goes to the ticket-owner, not a human: raw facts, no prose. Verdict line, counts per bucket, the ORPHAN-WORK list (one line each), the report path, and the path of any other artifact you produced. The report file must OPEN with a ≤10-line executive summary (bucket counts + the ORPHAN-WORK and uncommitted-dirt items by name), then the full per-item table.
