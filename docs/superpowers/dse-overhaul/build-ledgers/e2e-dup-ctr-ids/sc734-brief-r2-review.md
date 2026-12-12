# SC-734 r2 — independent reviewer brief (scoped)

## 1. Context loading
- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/e2e-dup-ctr-ids/sc734-decisions.md`.
- Implementer report (read its executive summary): `…/e2e-dup-ctr-ids/sc734-r1-impl-report.md` (same dir).
- Worktree: `/home/scott/code/steelCompendium/worktrees/e2e-dup-ctr-ids` — plugin repo at
  `…/draw-steel-elements`, branch `e2e-dup-ctr-ids`, base `origin/develop` = `294372be`.
- Read-only review: do not commit, do not push. Use `git -C <abs path>` for every git command.
- **You never call the tracker.**

## 2. The task
Scott, 2026-12-12 (verbatim): "please just fix this now" — about `CTR-U01`, `CTR-W01`, `CTR-W02` each used twice on
develop. Owner ruling (ledger): comment-only rewording so bracketed `[ID]` tokens appear only in test titles.

Execute and probe, do not just read:
1. `git -C <plugin> diff 294372be..HEAD --stat` and the full diff: confirm ONLY comment lines changed (no test title,
   no code, no other file), the comment still says what it said, and the superproject commit only bumps the
   `draw-steel-elements` pointer (`git -C <worktree> show --stat HEAD`).
2. Independently confirm the diagnosis on the BASE: on `294372be`, list every e2e test title id across
   `e2e/specs/**` (by whatever robust method you choose — consider `it(`, `it.skip`, `test(`, `knownBug(` wrappers,
   template literals, double quotes, ids listed in `describe` titles) and show there were no duplicated TITLE ids;
   and on HEAD show no bracketed `[ID]` token appears twice anywhere in `e2e/specs`. Also check `e2e/README.md`'s
   id table (if any) for duplicate rows of these ids.
3. Check whether anything in `e2e/run.mjs`, `e2e/driver/**`, the coverage gate, or jest reads ids from spec file
   TEXT (comments included) — if so, say whether this diff changes its behaviour.
4. Run `npm run e2e -- --only=CTR-U01,CTR-W01,CTR-W02` in the worktree (exit 2 means an unknown id) → expect 3 ok.
   Do NOT run the full e2e (the implementer ran it under the lock).

## 3. Footguns
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc734-rev-<agentId>/`;
  unique names; Write tool for scripts; exit codes via a script FILE run through `devbox run -c <plugin abs path> -- bash <script>`.
- Redirect long output to files; run gates as blocking foreground calls; if the Bash tool backgrounds one, poll your
  own pid with `timeout 100 tail --pid=<pid> -f /dev/null` and read the run's own log.
- Never `pkill` by pattern; no `rm` of shared globs or with a variable target; no `cd` in compound commands.
- You cannot `SendMessage` me; for input end with STATUS: NEEDS_CONTEXT. Any message you send anyway starts `SC-734:`.

## 4. Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/e2e-dup-ctr-ids/sc734-r2-review-report.md`, opening with a
≤10-line executive summary. If the write is blocked, return it inline.

## 5. Return contract
Final text goes to the ticket-owner: verdict (LAND-READY / FINDINGS), findings by severity with file:line and a
prescribed fix, the measured outputs, and every evidence path. Raw facts, no prose.
