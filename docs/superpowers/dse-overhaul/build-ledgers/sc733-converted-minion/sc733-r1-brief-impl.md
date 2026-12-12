# SC-733 r1 — implementation brief (orchestration:implementer)

Your final text goes to the ticket-owner, not a human. **Workers never call the tracker (Linear).**

## 0. Context
- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc733-converted-minion/decisions.md` — spec.
- Background (SC-393, landed; built the refusal you are changing): its preserved ledger
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc393-stamina-nan/`
  — read only the executive summaries of `sc393-r4-review.md` (MED-1 explains the book rule) and `sc393-r10-report.md`.
- Gates: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`. Read the dse repo's AGENTS.md.

## 1. Worktree
`/home/scott/code/steelCompendium/worktrees/sc733-converted-minion`, dse clone `.../draw-steel-elements`, branch
`sc733-converted-minion`, at dse develop **326bc19c** (fresh; `git fetch` to confirm develop hasn't moved — if it has,
rebase and report the new base). Run `npm ci` in the dse clone first. Every git command as `git -C <absolute path>`.
Never write under `/home/scott/code/steelCompendium/workspace/` except your report into the ledger dir. Workspace-level
files (CHANGELOG.md) live in YOUR worktree's superproject at `/home/scott/code/steelCompendium/worktrees/sc733-converted-minion/CHANGELOG.md`.
Commit after each coherent step. Main checkout dse dirt (demo-vault/Welcome.md etc.) is Scott's vault — ignore.

## 2. Task — Scott's ruling (verbatim from the ledger)
Scott 2026-12-12: "Can you go with the recommended approach for them unless they desperately need my attention".
The recommended approach, verbatim:
> **Yes (recommended):** a summoner minion in Enemy groups whose entry has a hand-typed `max_stamina:` counts as a
> converted enemy and is tracked normally. Without that line, it is still refused. The book's conversion always sets a
> new Stamina, so the line is a fair signal. Small change.

Owner scope notes:
- Applies ONLY to `monster.minion.summoner.*` SCC codes (`src/model/HeroSide.ts`). Includes the retainer-summoner
  minions (`monster.retainer.summoner.minion.*`) only if HeroSide classifies them as summoner-minion kind — report which.
  Companions, champions, retainers, summons: unchanged (always refused in Enemy groups).
- "Hand-typed `max_stamina:`" = an authored value that SC-393's reader ACCEPTS (finite positive integer, number or string
  form). An authored value the reader rejects ("not set": `0`, `-3`, `60.5`, `= yours`…) does NOT lift the refusal.
- Where the refusal is decided (tracker resolveRefs/model and the builder share one function) — change it there so
  tracker and builder agree. The builder never writes `max_stamina` for these, so it keeps refusing; do not add a
  conversion UI to the builder.
- The refusal message for a summoner minion gains one short hint, e.g. "To use it as an enemy, give it its own
  max_stamina." Keep it one sentence; keep the existing wording otherwise.
- A converted minion behaves as any enemy minion: per-minion max = the authored value, pool = max × amount, captain
  bonus per existing rules. SC-393's guarantee stays: a still-refused entry is never changed in the note.
- Tests: unit (accepted authored max → not refused, squad pool correct; rejected authored max → still refused;
  companion with authored max → still refused; builder agrees). Extend an existing e2e/census spec only if dse-verify's
  coverage rules require it for the changed behaviour.
- Docs: update the plugin's initiative tracker doc section on hero-side creatures + known-limitations if it mentions
  this; dse CHANGELOG bullet; workspace CHANGELOG bullet under `## Unreleased` in your worktree superproject (one short
  bullet, SC-733, style of its neighbours). Commit the workspace bullet on the superproject branch staging ONLY
  CHANGELOG.md — leave the `draw-steel-elements` pointer unstaged.
- Keep the diff small: 7.0.0 is staged; no refactors, no drive-bys beyond the obviously local.

## 3. Gates — dse-verify full battery. Expected at 326bc19c:
tsc/lint clean · jest 15432 passed / 2 skipped (+ yours; 1 skipped once the shots cache exists) · lifecycle 63/64 (only
G-S112 = SC-719; G-S59 can flake under load → rerun alone under the lock, report both) · e2e 1008/1024 ok, 0 failed,
16 known-bug, 560/560 (+ any pairs you add) · shots 656 · freeze 280/280 · parity 0/0/24.
- Check `uptime` before each full run. Every FULL e2e or lifecycle run (incl. each `--only` part):
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <usual command>`; it blocks until free — expected.
- SC-725: before lifecycle, if `demo-vault/DS Compendium` / `demo-vault/Harness` exist in the dse clone, mv them to a
  literal path in your scratch and put them back after.
- A single failure in a full e2e run: rerun it alone under the lock and report both lines.

## 4. Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc733-converted-minion/sc733-r1-report.md`, ≤10-line
executive summary first. If the write is blocked, return inline. Final text, raw facts: STATUS, dse head sha, superproject
sha, base measured on, each gate line, files changed, artifact paths, `Drive-by fixes:`, `Follow-ups:`.

## 5. Footguns
- devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc733-converted-minion/draw-steel-elements -- <cmd>`;
  no `cd` inside compound commands; exit codes from a script FILE run via devbox; never pipe a gate through `tail`.
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc733-r1-impl/`,
  uniquely named files, Write tool for scratch files.
- One blocking foreground call per gate, output redirected to a file; lifecycle in the skill's `--only` parts; no
  background jobs, no Monitor. Never key a wait-loop on a scratch filename or contents (stale logs match).
- Never `pkill`/`killall` by pattern; kill only PIDs whose `/proc/<pid>/cwd` is inside your worktree.
- Never `rm -rf` a glob, never `rm` a shell-variable path; never touch shared `.superpowers/` beyond `sc733-` files;
  never edit the freeze baseline. No tags, no pushes, no `just deploy*`/`wt-finish`.
- Need input → end with STATUS: NEEDS_CONTEXT + the question. You cannot SendMessage me; any stray message starts `SC-733:`.
