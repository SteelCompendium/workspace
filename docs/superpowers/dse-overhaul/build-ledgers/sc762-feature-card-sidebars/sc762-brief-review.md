# SC-762 review brief (independent, adversarial)

W = /home/scott/code/steelCompendium/worktrees/sc762-feature-card-sidebars, branch `sc762-feature-card-sidebars`.
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc762-feature-card-sidebars
The shas and diff bases are in the dispatch message.

## Context
Read LEDGER/decisions.md (findings, R1 to R3 are the spec), then the diffs of steel-etl and the superproject, then
LEDGER/sc762-impl-r1-report.md last, so that your reading is your own. Never call the tracker. You change no tracked file: report
findings, do not fix them. Do not commit or push.

## What to check (run things, do not only read)
1. Every block kind that starts with `>` and can reach `classifyTraitBlock`. Can the new rule swallow something that is not a
   sidebar: an ability or statblock in blockquote form, a power roll, a table inside a quote, a heading inside a quote? Look at
   the real sources in all four books, not only at made-up input. Which cards in the site now render a box that did not before?
2. Content loss: does each of the four sidebars show all of its text, compared word for word with the book source (title, every
   paragraph, links)? Links must resolve from both the feature page and the class page.
3. Build base and head yourself (gen --all, site with `--config ../v2/site.yaml`) and diff: data and registry identical, only the
   expected v2/docs files changed. Search the new output for leftover quote marks at a paragraph start.
4. Tests: do they fail without the fix (revert it in a scratch copy)? Do they cover R1?
5. Search & Filter data, card preview text, and the search index for the four features: unchanged or better, never worse.
6. Screenshots in LEDGER/shots/: look at them. Box inside the card, title legible, dark and light.
7. CHANGELOG and AGENTS.md wording: true, plain, short. Commit messages carry no Claude/AI attribution (Scott's explicit rule).

## Rules
- Go is not on PATH: `devbox run -c W -- bash <script file>`, exit codes captured inside the script file.
- Never run `steel-etl site` with pipeline.yaml: it wipes the working tree. Only `--config ../v2/site.yaml`.
- `git -C <abs path>` for every git command; no compound `cd X && git …`. Build the base from a separate scratch worktree or
  clone at an absolute path, never by checking out in W.
- Leave W clean. Restore v2 ONLY with `git -C W/v2 clean -fdq docs site` and
  `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and
  `git -C W/steelCompendium.github.io checkout -- docs/api/v1/`.
- Scratch: a private folder /tmp/claude-1000/s/281410877227/scratchpad/sc762-review/ with uniquely named files. Never key a wait
  on the contents of a scratch file.
- No `rm` with a variable path or glob; no pkill/killall by pattern; never delete `.superpowers/`.
- Each gate is one blocking foreground call with output redirected to a file. No background jobs, no monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc762-review-r1-report.md, opening with a summary of at most 10 lines (if the write is blocked, return it
inline). Final text to the ticket-owner: verdict LAND or FIX, findings by severity with file:line, failure scenario and prescribed
fix, and the numbers you measured. Raw facts, no prose.
