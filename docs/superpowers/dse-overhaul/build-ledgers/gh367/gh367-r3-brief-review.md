# gh367 r3 — independent adversarial review

Read `gh367-brief-common.md`, the ledger, `gh367-r1-probe.md` and `gh367-r2-implement.md`. You wrote none of this code. The design is decided (D1 to D10), but if it is unsafe say so: D2 (no edit in a wrong block, no outside edit overwritten where develop does not) outranks D1. Execute and probe; do not only read.

Work in your own checkout: `git -C <plugin dir> worktree add <scratch>/gh367-r3-co <head>` (own `npm ci`; remove it with `git worktree remove` at the end), so r2's tree stays untouched. The head sha is in your dispatch message.

## Look hardest at
1. **Wrong block.** r1 found one such write late (rule 9), so assume there is another. Generate sequences rather than hand-picking: 2 to 4 identical blocks, clicks, held or refused writes, outside edits (delete, insert a twin, reorder, retype, undo), more clicks. Oracle: every block's final value equals its own clicks plus outside edits, or an edit was refused with the Notice; never another block's. Use a jsdom model of the host against the real code for volume, then real Obsidian for the shapes that matter. Compare with develop: a failure develop does not have is HIGH.
2. **Outside edit overwritten** where develop refuses.
3. **Written twice or never**: the old card's write lands, is refused, or rejects while the new card has or has not its own edit; plugin off, note closed, file deleted or renamed, mode switched in that window.
4. **Adoption moved a view that something else holds**: an open modal or popover, an undo toast, the edit form (SC-519), the negotiation menu (#249), focus and state carry (SC-602, SC-605), chrome hold (#334), press carry (#342, #368), scroll pin (SC-478), `replugRemount` (SC-545).
5. **`claim` and `isTwin`**: a legitimate own rebuild that is now refused loses focus, an open modal or a draft. Two panes, embed plus host note, hover preview.
6. **Embeds and hover previews**: SC-584 / 594 / 607 / 621 rules unchanged. `drawnFence`'s new callout rule.
7. Errors: a throw inside `isEditedBlock`, `prepare(edit)` that fails validation, unhandled rejections, leaks in `leaving`.
8. Cost: a note with 50 cards, and a long note with one tracker; time per redraw against develop.
9. Tests: break each rule of r1 section 4 in the source, one at a time; which are caught? G-S367 red on develop, green here, and does it fail when the write is not held? Is the G-S64 change no weaker than D9 allows?
10. Quick clicking at normal speed (no held write), develop against head, at least 100 trials on 2 and 3 identical counters.

Also read the diff for size: name anything that can go without losing a rule.

Do not repeat the full lifecycle, e2e, shots or parity; check r2's logs instead. jest in full once.

## Report
`gh367-r3-review.md` in the ledger dir. Verdict LAND or FIX. Findings by severity with file:line, a failure scenario you ran, develop's behaviour for the same case, and a prescribed fix. Then what you ran with numbers, and what you did not verify.

## Added after r2 (head `e55d1239`, base develop `53d5ae53`)
- Expected jest there: 16484 passed / 1 skipped with the shots cache, one fewer and 2 skipped without.
- D11: the changed assertion in `reading-mode-host-form-pin.test.ts` gives a second click a pin (where the card's first write landed) where develop had none. Try to find a case where that pin writes to a worse place than develop's placement without a pin.
- r2's differences 2 and 3 (report section 5) were only seen in jsdom: probe both in real Obsidian (a long note, the card scrolled out while its write fails or its element is vacated).
- r1's reach and unforced trials were not rerun on this code: run a sample of each (r1's scripts are in its scratch folder; copy them, do not run them in place).
- If develop has moved, stay on `e55d1239`.
