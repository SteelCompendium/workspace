# SC-393 r4 — independent adversarial review brief (orchestration:reviewer)

Your final text goes to the ticket-owner, not a human. **Workers never call the tracker (Linear).**
You review code you did not write. Execute and probe — do not just read.

## 0. Context loading
1. Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/decisions.md` — the
   "Scott ruling 2026-12-10" section is the spec.
2. Implementation brief (the full spec as given to the implementer, incl. Scott's approved text verbatim):
   `.../sc393-stamina-nan/sc393-r3-brief-impl.md`.
3. Implementer report: `.../sc393-stamina-nan/sc393-r3-impl-report.md` (executive summary first).
4. Background: `.../sc393-r1-survey.md` §1 and §4; `.../sc393-r2-sides.md` executive summary.
5. Gates: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md`.

Worktree: `/home/scott/code/steelCompendium/worktrees/sc393-stamina-nan`, dse clone
`.../draw-steel-elements`, branch `sc393-stamina-nan`, head dd9ca970 on develop 1c7e9c73. Expected baseline numbers: ledger "Baselines (dispatcher, 2026-12-10, later)" — lifecycle G-S112 failing in all 7 cells is a known base failure (SC-719), not a finding.
Review the diff `git -C <dse clone> diff origin/develop...HEAD`. Do NOT commit to the branch; probes go in scratch
copies or throwaway test files you delete (by literal path) afterwards. Use `git -C <abs path>` for every git command.

## 1. What to probe (at minimum)
- **Integrity (writes into user notes):** Set max Stamina write — content above/below the block survives; two
  text-stamina entries don't cross-talk; hand-edited fields on the entry survive; YAML formatting/comments of other
  keys preserved; re-trigger after user edits. `.nan` repair rewrites only corrupted keys, is idempotent, and never
  fires a write on a read-only host or on a pure render with nothing corrupted.
- **Refused row:** truly inert — no stamina/turn/condition control reachable (click, dblclick, keyboard, context menu,
  pool modal, round advance, Reset encounter); never mutates the note; turn order and round flow correct with refused
  rows first/last/only; message wording per the ruling, incl. summoner-minion "can't be tracked yet".
- **Side classification:** check against the r2 corpus (`sc393-r2-statblock-sides.json`, 527 statblocks): every
  hero-side code refused in enemy groups, no Director-side code refused (esp. all `monster.rival.*`), inline/homebrew
  not checked. Builder refuses identically.
- **Parse:** `N | N` strict; `5 | 6`, `5 |`, `0 | 0`, `-3`, `"60"`, `60.5`, `1e3`, `Infinity`, `.nan`, empty, `null`
  — each lands in a defined state, never NaN rendered or persisted. Builder and tracker use one parser.
- **Unset state:** badge quotes the statblock text; bar empty/grey (state carried by more than color — Scott is
  colorblind); all stamina controls disabled incl. StaminaEditModal/heal buttons; canvas/read-only shows no button.
- Run the full dse-verify battery yourself and compare to the implementer's numbers.
- Eyeball the implementer's screenshots in `.../sc393-stamina-nan/sc393-r3-shots/`.

## 2. Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc393-stamina-nan/sc393-r4-review.md`, opening with a
≤10-line executive summary (verdict: LAND-READY / FIX-ROUND). Findings by severity (HIGH/MED/LOW/INFO) with file:line,
the failure scenario, and a prescribed fix. If the report write is blocked, return it inline.
Final text: raw facts — verdict, sha reviewed, measured gate lines, finding count by severity, absolute artifact paths.

## 3. Footguns
- devbox: `devbox run -c <dse clone abs path> -- <cmd>`; no `cd` in compound commands; exit codes from a script FILE
  run via devbox; read each gate's summary line; never pipe a gate through `tail`.
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc393-r4-review/`,
  uniquely named files, Write tool for scratch files.
- Each gate one blocking foreground call, output redirected to a file; lifecycle in the skill's `--only` parts; no
  background jobs/Monitor. Poll a gate's own log/pid if needed — never wait for a notification.
- Never key a wait-loop on a scratch filename or its contents (stale logs from other branches match).
- Never `pkill`/`killall` by pattern; kill only PIDs whose `/proc/<pid>/cwd` is inside this worktree.
- Never `rm -rf` a glob or `rm` a shell-variable path; never touch shared `.superpowers/` beyond `sc393-` files;
  never edit the freeze baseline; no tags, no pushes, no deploys.
- Main checkout dse dirt (demo-vault/Welcome.md, compendium-manifest.json, demo-vault/*.md) is Scott's vault — ignore.
- Need input? End with STATUS: NEEDS_CONTEXT + the question. You cannot SendMessage me; if you message anyway, first
  word `SC-393:`.
- **Shared lock (dispatcher rule, 2026-12-11):** every FULL e2e or lifecycle run (incl. each `--only` part) runs as
  `/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <usual command>`. It blocks until free — expected.
  Single-test reruns don't need it.
