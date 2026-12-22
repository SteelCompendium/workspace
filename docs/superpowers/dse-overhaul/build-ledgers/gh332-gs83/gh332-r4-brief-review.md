# gh332 r4 — independent adversarial review of the #332 fix

Read `gh332-brief-common.md` (rules), `gh332-decisions.md` (ledger, the 2026-12-22 ruling governs), then the diff `git -C /home/scott/code/steelCompendium/worktrees/gh332-gs83/draw-steel-elements diff origin/develop...gh332-gs83`. Read `gh332-r3-product-fix.md` only AFTER forming your own view of the diff. You did not write any of it. Execute and probe; do not only read. Work on a local throwaway branch or a separate clone under your scratch `/tmp/claude-1000/s/064837149387/scratchpad/gh332-r4-review/`; leave `gh332-gs83` untouched; push nothing.

Try to break, in this order:
1. **Is the harness still honest?** The scenario must fail if a real pointer cannot reach the pencil. Mutate and run `--only=G-S83`: (a) remove the hold set in `adoptView`; (b) keep the attribute but drop the CSS arm; (c) make the hold end immediately. Each must be red in the hover cells, with a message that names the state. Can the "still hit without movement" check pass in the easy order (redraw before the pointer rests, or after the press)? Can the held write leak into another scenario or a later cell on any throw path (check that `app.vault.process` is restored after a forced throw)?
2. **Can the hold stick, or be wrong?** Panel left shown with the pointer elsewhere: pointer leaves the window during the redraw; pointer moves off during the detached gap and stops; keyboard + (pointer resting on the card, user typing); touch / coarse pointer; two adoptions in quick succession (press + several times); view released or note closed during a hold (listener/timer leak); popout window; nested cards; print/PDF export while held. Does a held, click-through-disabled panel cover something it did not cover before?
3. **Editor/click safety**: a click on the pencil during the hold opens the form for the right block, incl. two identical blocks in the note (twin hand-off), and the preview stays open.
4. Focus restore, `MOVING_ATTR` and SC-481 vacated-element behaviour unchanged.
5. Tests: would each new jest test fail without the code it pins? CHANGELOG bullet true and in the file's style; comments true and short.
6. The GitHub tally in the r3 report: recount it from the logs of the run (`gh run view`/`gh api .../jobs`, read-only), per arm.

Gates to re-run at the branch head: `npx jest`, `npm run lint`, `npm run lint:review`, `--only=G-S83,G-S87,G-S91,G-S112` once.

Report: `gh332-r4-review.md` in the ledger dir; ≤10-line summary; findings by severity with file:line, failure scenario, prescribed fix; verdict LAND / FIX FIRST. Final text raw facts only.
