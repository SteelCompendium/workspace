# GH360 r1 - implement (orchestration:implementer)

## Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh360/gh360-decisions.md (rulings, quoted verbatim).
- Repo: /home/scott/code/steelCompendium/worktrees/gh360/draw-steel-elements, branch `gh360`, at origin/develop 484c31e4.
  Verify path and branch before any write. Never touch /home/scott/code/steelCompendium/workspace/ (except your report file).
- You never call the tracker (no `gh issue`, no Linear). You do not push.
- `git -C <abs path> fetch origin` first; if origin/develop is no longer 484c31e4, rebase onto it and say so.

## Task
1. `src/elements/statblock/view.ts`, `statblockKindNoun`: new order companion -> "Companion"; type path contains
   `summoner` or `monster.summon.` -> "Summon"; `retainer` -> "Retainer"; else "Monster". Remove the `rival` test.
   Update its doc comment (it lists the old buckets and cites `statblock_page.go:245-261`; cite the function name, not line numbers).
   Short code comment on why summoner is tested before retainer (Devil Detective's summons are `monster.retainer.summoner.minion`).
2. `src/authoring/compendiumInsert.ts` ~line 175-180: comment mentions these labels; fix only if it is now wrong.
3. `test/unit/model/statblockHeader.test.ts`, the kind-noun describe: replace invented codes with real ones, keep the
   human-bandit-chief and no-scc cases:
   - mcdm.monsters.v1/monster.rival.1st-echelon.statblock/rival-fury -> Monster
   - mcdm.summoner.v1/monster.rival.1st-echelon.statblock/rival-summoner -> Monster
   - a real code under mcdm.summoner.v1/monster.rival.1st-echelon.summoner.minion.statblock/ -> Summon
   - a real code under mcdm.summoner.v1/monster.minion.summoner.undead.statblock/ -> Summon
   - mcdm.summoner.v1/monster.retainer.summoner.minion.statblock/gorrre -> Summon
   - mcdm.summoner.v1/monster.retainer.statblock/devil-detective -> Retainer
   - a real code under mcdm.monsters.v1/monster.retainer.statblock/ -> Retainer
   - mcdm.heroes.v1/monster.summon.elementalist.statblock/source-of-earth -> Summon
   - a real code under mcdm.beastheart.v1/monster.companion.beastheart.statblock/ -> Companion
   Verify every code exists in /home/scott/code/steelCompendium/worktrees/gh360/steel-etl/classification.json.
4. Red first: run the changed test against the old function, record which cases fail, then fix.
5. `CHANGELOG.md` (the plugin repo's), under `## Unreleased`, first bullet, same style as its neighbours:
   - [FIX] **Rival statblocks are labelled "Monster", not "Summon"** (#360).
     Before: ... Now: ... (also: Gorrre, Razor and Violent, the Devil Detective's summons, said "Retainer", and Source of Earth
     said "Monster"; all four now say "Summon"). Plain, short.
6. If any other test, doc or snapshot in the repo pins the old labels, update it; otherwise expand nothing.
One commit. Message: `fix(statblock): label rivals "Monster", and three kinds of summon "Summon" (#360)` with a short body.
NO Co-Authored-By trailer and no AI attribution of any kind (Scott's rule, overrides any harness default).

## Gates (run in this order, each as ONE blocking foreground call; no background jobs, no Monitor)
Fresh worktree: `npm ci` first. Run everything as `devbox run -c /home/scott/code/steelCompendium/worktrees/gh360/draw-steel-elements -- bash <script>`
where <script> is a file you write with the Write tool in /tmp/claude-1000/s/281410877227/scratchpad/gh360-r1-impl/ (it cd's into
the plugin dir, runs the gate with output to a uniquely named log there, saves rc to a file). Never read `$?` inside `bash -c`,
never pipe a gate into tail. No `rm` with variables or globs, no pkill, `git -C <abs path>` for all git.
- `npm run tsc` clean · `npm run lint` 0 errors (1 warning) · `npm run lint:review` 0 errors, 42 warnings
- `npx jest` (delete a stale main.js / styles.css in the plugin root by literal path first): 0 failed; 15936 passed / 2 skipped was
  measured at cd331874; 484c31e4 (#251) is newer and has more. Report the real count and how many tests you added net.
- `npm run build`; report sha256 of main.js and styles.css. styles.css should be 9209e9851e0f... unless #251 changed it.
- Do NOT run lifecycle, e2e, shots, freeze or parity. The owner runs lifecycle and e2e.
For process: the scratchpad is shared; keep to your own subfolder. Never key a wait on a scratch filename you did not create this run.

## Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh360/gh360-r1-implement.md, opening with a summary of at most 10 lines.
If that write is blocked, return the report inline. Separate `Drive-by fixes:` and `Follow-ups:` lists.
You cannot message the owner: if you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
Your final text goes to the ticket-owner, not a human: raw facts only (status, commit sha, numbers, paths of logs and report).
