# SC-452 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc452-champion-stamina-footnote  (branch sc452-champion-stamina-footnote)
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc452-champion-stamina-footnote/

You did not write this change. Review `git -C W/steel-etl diff origin/main...HEAD` and the CHANGELOG.md commit in the W superproject.
Read LEDGER/decisions.md (ticket text, rulings), sc452-brief-r1.md (what was asked) and the implementer's report if it is in LEDGER
(claims, unverified). You never call the tracker. Do not edit, commit or push anything on the branch; do probes in scratch or revert them.

## Execute and probe, do not only read
1. Run build, vet, gofmt and `go test ./...` yourself, at origin/main and at HEAD; give both test counts.
2. Generate output at origin/main and at HEAD yourself (a scratch git worktree or clone for the base, never re-pointing W) and
   diff. Every changed file must trace to one of the 4 champions. No SCC code may change.
3. With your own script over all unified JSON: every statblock's `stamina`, `flavor`, `size`, `movement`, `free_strike` compared base to HEAD. Only the
   4 champions may move, only in `stamina` and `flavor`. Schema-validate the 4 against W/data-sdk-npm/src/schema/statblock.schema.json.
4. Try to break the rule: footnote before the grid, two footnotes, a label with a link or bold, a repeated label, a footnote inside a
   blockquote, a fixture (applyFixtureGrid), a beastheart companion, an unclassified statblock embedded through embed_cards.
5. Site card label trimming: compare the stats row of EVERY statblock card base to HEAD. Only the 4 may differ.
6. Mutate: undo the flavor half, then the stamina half, then the SPECIAL-only condition, then the card trimming. Does a test fail each time?
7. Look at the rendered champion card yourself at 1280px and 390px, plus the sticky header and a preview card: overflow, collisions?
8. DSE plugin, read only: the published value reaches W/draw-steel-elements through the ds-statblock block. Does anything there test for the
   word SPECIAL at runtime, or break on "Your maximum Stamina" (statblock view, encounter tracker, StatblockStamina.ts)?
9. Changelog wording true and plain; commit messages carry no AI attribution lines.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`, exit codes captured inside the script file; never pipe a gate through tail.
- Never run `steel-etl site` with pipeline.yaml; only `--config ../v2/site.yaml`. Never run a deploy recipe.
- `git -C <abs path>` always. Restore generated files ONLY with `git -C W/v2 clean -fdq docs site`,
  `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md` and `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
  Leave W clean.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc452-review-r1/. Never key a wait on a scratch file's contents.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Each gate is one blocking foreground call, output to a file. No background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc452-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it inline.
Findings by severity (CRITICAL/HIGH/MEDIUM/LOW/INFO) with file:line, a failure scenario and a prescribed fix; verdict LAND or FIX FIRST.
Final text goes to the ticket-owner: raw facts, and absolute paths of evidence.
