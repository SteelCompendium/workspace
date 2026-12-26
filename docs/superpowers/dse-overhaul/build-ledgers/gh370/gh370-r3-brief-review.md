# gh370 r3 — independent review

Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-brief-common.md` and the ledger it names (D1 to D11). Then the code, before you read the earlier reports: `git -C /home/scott/code/steelCompendium/worktrees/gh370/draw-steel-elements diff origin/develop...gh370`. Earlier reports (`gh370-r1-probe.md`, `gh370-r2-implement.md`, same folder) only after you have formed your own view. You did not write any of this.

Work in your own scratch clone or `git worktree` of the plugin repo at the head, under your private scratch folder. Never edit the `gh370` worktree. r1's probe harness may be reused (`/tmp/claude-1000/s/281410877227/scratchpad/gh370-r1-probe7k/`, copy it), but write at least your own versions of the attacks that matter most.

## What must hold
- D1 to D4: typed boxes survive every redraw of the same card in the same pane; a draft never reaches another block, another pane's copy, or a card opened again later; used boxes reset, unused ones stay.
- Nothing is ever written to the note that the user did not press for, and one press writes once.

## Do
1. Execute and probe in real Obsidian (repo harness). Repeat the issue's own example for both cards in both modes, and at least: identical twins in every arrangement you can think of, cards moved / swapped / added / removed by an outside edit, two panes, split panes with the same note in Reading view and Live Preview, embeds, hover preview, sidebar, popout window (r1 did not test it: include one), rapid saves by several cards, a held press over the redraw, undo in the editor, rename of the note while a number is typed, plugin disabled and enabled with a number typed.
2. Read `draftBoxes.ts` for: leaks (`holders`, the vault listener, detached DOM), order of the `modify` handlers against Obsidian's own, errors thrown inside a view constructor (a card that no longer draws would be far worse than the bug), the Print / export path and the settings preview (hosts that are not `ReadingModeBlockHost`), `Object.assign` onto an input, value formats a number box refuses.
3. Tests: does `G-S370` fail on the base for the right reason, is it free of timing luck, does each jest test guard what its title says? Mutate two or three lines yourself.
4. Do not repeat the full battery: check r2's logs exist, belong to this head and say what the report says. Run tsc, lint, jest and `G-S370`, `G-S342`, `G-S340` yourself.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-r3-review.md`: summary (10 lines at most) with verdict LAND or FIX; findings by severity with file:line, failure scenario, whether develop has the same, and a prescribed fix (tried, if you can); what you tried that held; what you did not verify.
