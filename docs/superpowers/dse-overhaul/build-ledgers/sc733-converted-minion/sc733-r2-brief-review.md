# SC-733 r2 — independent review brief (orchestration:reviewer)

Your final text goes to the ticket-owner. **Workers never call the tracker.** You review code you did not write.
Execute and probe; do not just read. The change is meant to be small — say so if it isn't.

## Context
- Ledger `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc733-converted-minion/decisions.md` (spec).
- Implementation brief `.../sc733-converted-minion/sc733-r1-brief-impl.md` (Scott's ruling verbatim + owner scope notes).
- Implementer report `.../sc733-converted-minion/sc733-r1-report.md` (summary first).
- Worktree `/home/scott/code/steelCompendium/worktrees/sc733-converted-minion`, dse clone `.../draw-steel-elements`,
  branch `sc733-converted-minion`, head b1e2edb6 on dse develop 326bc19c. Diff: `git -C <dse> diff origin/develop...HEAD`,
  plus the superproject's CHANGELOG commit (`git -C <wt> log -1 -p`). No commits to the branch from you.

## Probe at minimum
- Real pipeline (`ElementPipeline` + `SccRefProvider`, real data-unified notes) for: summoner minion in Enemy groups with
  accepted authored max (number and string form) → tracked, pool = max × amount, captain bonus per rules; with rejected
  authored max (`0`, `-3`, `60.5`, `"= yours"`, `.nan`) → still refused; without max → refused with the new hint; companion /
  champion / retainer / summon with an authored max → still refused; retainer-summoner minions — whatever HeroSide says,
  consistent with tracker + builder.
- SC-393 guarantees still hold: a still-refused entry is byte-identical after Advance round / Reset turns / Reset
  encounter / unrelated writes; nothing written on load; no NaN anywhere.
- Mixed squads: converted summoner minion + Rival Summoner captain (the book's case); refused minion first + converted
  second.
- Builder: same function, same answer; it never writes max_stamina for these, so it still refuses.
- Docs + both CHANGELOG bullets accurate.
- Gates: run jest yourself and ONE fresh full e2e under the lock; read the implementer's logs for lifecycle/shots/freeze/
  parity and rerun only what looks doubtful. Expected: the ledger's "Baselines" + the implementer's added tests.

## Report
`.../sc733-converted-minion/sc733-r2-review.md`, ≤10-line summary first: verdict LAND-READY / FIX-ROUND; findings by
severity with file:line, failure scenario, prescribed fix. If blocked, return inline. Final text: raw facts — verdict,
sha, gate lines, findings count, artifact paths.

## Footguns
devbox `-c <dse clone abs path>`; script-file exit codes; private scratch
`/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc733-r2-review/`;
one blocking foreground call per gate; check `uptime`, then every full e2e/lifecycle under
`/home/linuxbrew/.linuxbrew/bin/flock /tmp/dse-full-gate.lock <cmd>`; SC-725 demo-vault step before lifecycle; no
wait-loops on scratch names; no pattern pkill (PID with cwd in this worktree only); no glob/variable rm; throwaway probe
files deleted by literal path; no tags/pushes/deploys. Need input → STATUS: NEEDS_CONTEXT; stray messages start `SC-733:`.
