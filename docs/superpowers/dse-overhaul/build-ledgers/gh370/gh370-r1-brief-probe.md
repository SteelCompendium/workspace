# gh370 r1 — design, probe in real Obsidian, small prototype

Read first: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-brief-common.md` and the ledger it names. D1 to D7 in the ledger are the owner's decisions.

Work in `/home/scott/code/steelCompendium/worktrees/gh370/draw-steel-elements` on a new local branch `gh370-r1-proto` cut from `gh370` (`beae1017`). A Sonnet implementer turns your prototype into the final commits next, so keep it small and clean.

## The bug
From the ledger: "A number typed into a party or project card is thrown away when another block's save redraws the card. The next click then saves the reset value to the note, with no message. [...] **Expected:** what you typed is still in the box after the redraw."

## What is there already (starting points, not a design)
- `src/elements/party/view.ts` `buildAwardVictories`; `src/elements/project/view.ts` `buildRollForm`, `buildRollerRow`. Plain inputs, no draft.
- `src/framework/host/livePreviewStateCarry.ts` (SC-605): `carryState()` / `receiveCarriedState()`, Live Preview only, only for the view's OWN save (own-write ticket). `src/elements/initiative/view.ts` is its one user. Its header warns against relaxing it to any redraw because a draft the user abandoned could come back. Our D2 needs any redraw, so answer that warning: what does "abandoned" mean when the box is still on screen with the text in it at the moment of the redraw?
- `src/framework/host/pressCarry.ts` refuses to deliver a mid-redraw press when the typed boxes were reset (`draftsOf`). Once the draft is back, that press should be delivered with the typed values, once.
- `SessionStore` (`src/framework/session.ts`) is keyed by line and lives until the plugin unloads: an unguarded use would break D4.
- #367's branch (read only: `/home/scott/code/steelCompendium/worktrees/gh367/draw-steel-elements`, `git -C ... diff beae1017...HEAD -- src`) follows a card to its block's new element. Do not depend on it, it is not landed. Say where the two would meet.

## Do this
1. **Measure on the base** in real Obsidian (the repo's lifecycle harness, `experimental` on; `G-S342` in `visual-harness/obsidian-lifecycle.mjs` shows how such a scenario is built). For party and project, which redraws lose the typed boxes, and in what order do "old card released" and "new card mounted" come:
   - Live Preview and Reading view; card in one callout with a counter, card alone in the note;
   - cause: neighbour's save, the same note's other pane saving, the card's own save, an outside edit of the note above the card (its line moves), an outside edit of the card's own block;
   - a neighbour whose save changes the number of lines above the card (a second project card above it in the callout logging a roll);
   - the pinned sidebar card and a hover preview, if they take the same path (one check each is enough);
   - what happens to focus when the user is typing in the box as the redraw comes. Measure and report only. If keeping focus costs a few lines with the existing `kit/controlFocus.ts` machinery, propose it, do not build it unless it falls out for free (#256 is the general ticket for that).
2. **Choose the smallest design that meets D1 to D4** and prototype it. Judge on: lines, how sure it is about "same block, same pane", and how little it touches the files #367 rewrites. Consider at least a draft helper living outside the host files (each view hands its boxes over at unload and picks them up at mount) against widening the SC-605 seam. Generic helper, opt-in per view, so #232 could use it later.
   Block identity: a draft may never reach a different block. Two identical project cards in one callout, or a card deleted while another of the same type sits on its old line, must end with empty boxes or the right boxes, never the wrong ones.
3. **Try to break it**: identical twins; the card above removed or added; note closed and reopened; switch to another note and back; the same note in two panes with different drafts; block deleted then retyped; switching Reading view to Live Preview and back (say what happens and what you recommend); a draft cleared by the user just before the redraw; a press on Add project roll / Award victories held down across the redraw (`pressCarry`); "Add project roll" then its own save's redraw must not bring the used numbers back.
4. Jest tests are welcome but not required in this round; no full battery. Run tsc, lint and the jest files you touch.

Commit the prototype. Leave probe scripts in your scratch folder and name them.

## Report
`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh370/gh370-r1-probe.md`: executive summary (10 lines at most); table of base results (n lost / n tried per case); the design, with the rule for block identity stated exactly; the same table on the prototype; attacks tried and results; what stays lost and why; a list of the tests r2 should write, including which must go in the lifecycle (red on base) and which in jest; files and line counts; the meeting points with #367.
