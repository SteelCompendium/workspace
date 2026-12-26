# GH #379 decisions ledger

Ticket: SteelCompendium/draw-steel-elements #379, "Stamina bar: recoveries_max: .inf draws recovery markers without end and crashes the tab". Labels: bug, DS Stamina Bar, DS Hero Suite, priority: low.
Worktree: /home/scott/code/steelCompendium/worktrees/gh379 (branch `gh379`). Base: dse origin/develop `426b9cee`.
No Scott rulings on the issue (0 comments, checked 2026-12-26). Scott is away; everything below is an OWNER call he may veto.
Never deploy, tag, release, publish or push. The dispatcher lands.

## Issue text (verbatim)
> Typing `recoveries_max: .inf` in a stamina bar crashes the Obsidian tab as soon as the note is shown, because the plugin draws recovery markers without end. `.inf` is YAML for infinity. The hero sheet (`ds-hero`, behind the experimental setting) does the same.
>
> **Expected:** an error card that says "recoveries_max must be a whole, non-negative number", as `-.inf` and `.nan` already give in the stamina bar.
>
> Agent notes:
> - Seen in real Obsidian with both elements: "tab crashed" within 20 s, under a 5 GB memory cap. `1e999` does the same.
> - The loop is `for (let i = 0; i < opts.max; i++)` in `src/framework/kit/RecoveriesStrip.ts:145`. The schema's `type: integer` lets infinity through.
> - Where the value comes in: `src/model/StaminaBar.ts:59` and `src/elements/hero/model.ts:168`. Fix: refuse a value that is not finite in both, with the message above.
> - Setting each number in the example and fixture YAML of all 22 elements to `.inf` turned up no other endless drawing except the montage limits, fixed in #377.
> - Found by the review of #377.

## Owner calls (2026-12-26)
- **D1:** the refusal goes in the two block schemas (`StaminaBarSchema.yaml`, `hero/schema.yaml`), not in the two model files the issue names. The schema is what already refuses `-.inf` and `.nan`, so the card is the same one with the same words, and every path that validates (note, sidebar, edit form) refuses alike. Bound: `maximum: 9007199254740991` (largest safe whole number).
- **D2:** the hero schema also gets `minimum: 0` and the same message. A typed negative (`-3`) in a hero sheet is now an error card; before, it drew a strip with no markers. Without it, `-.inf` still passes there. The stamina bar already refuses negatives.
- **D3:** the hero sheet has a third way in: an inline or homebrew class whose `recoveries` is `.inf`. `deriveRecoveriesMax` reads a value that is not finite as no value ("unavailable"), as it does text. Not an error card: the class page is not the block being drawn.
- **D4:** no useful cap on a huge finite number (100000 still draws that many markers). Same call as #377 D4.
- **D5:** `recoveries: .inf` (what is left) does not loop; unchanged.
- **D6:** no global change to the validator (ajv `strictNumbers`): other elements read `.inf` as 0 on purpose.
- **D7:** no CSS, no visual fixture, no freeze change.

## Authorship
- r1: implementer A.
- r2: reviewer B (review + battery).

## Log
- r1 dispatched on `426b9cee`, brief `gh379-r1-brief.md`.
- r1 done (A): head `82681bb9` on `426b9cee`, 2 commits (`44186b93` schemas, `82681bb9` class value). jest 16553 / 2 (+24); 11 of the 24 red on the base. `STAM-W01` green. tsc, lints as expected. main.js `42d25e6f…`, styles.css unchanged.
- D3 corrected: an INLINE `class:` object is never resolved, so it cannot reach the loop. A homebrew class NOTE can, and did hit the 2000-marker cap on the base. A kept the fix although the brief said to leave the file alone for the inline case; accepted, `82681bb9` stays.
- r1 task 4: no path draws either element without the schema check; r2 verifies.
- r1 follow-ups: CHANGELOG does not mention the class-note case -> DROP (homebrew class note with a typed infinity, experimental element). Class note `starting_stamina` / `stamina_per_level` of `.inf` -> r2 probes, ruling after.
- Owner read the whole src, docs, CHANGELOG and e2e diff at `82681bb9`: no change asked. r2 (reviewer B) dispatched on `82681bb9`, brief `gh379-r2-review-brief.md`.
- 2026-12-26 dispatcher: #262 landed, develop `beae1017` (one CSS rule, `main.js` unchanged). r2 told to rebase onto it before the battery. Expected now: jest 16559 / 1 with the shots cache (16558 / 2 fresh), e2e 1055/1061, 6 known-bug, 564/564, lifecycle 66/66, shots 656, freeze 320/320, parity 0/0/24. The brief's base numbers and `styles.css` sha are out of date: use this line.
- r2 (B): LAND, 0 high, 0 medium, 1 low, 4 info. Rebased onto `beae1017`: head `e79bb5b1` (`70351ecd`, `e79bb5b1`); only conflict `CHANGELOG.md`, both bullets kept. Full battery there, one run each, no red: tsc clean; lint 0/1; lint:review 0/42; jest 16559/1 (shots cache); lifecycle 66/66; e2e 1055/1061, 0 failed, 6 known-bug, 564/564; shots 656 strict OK; freeze 320/320; parity 0/0/24. Owner checked every summary line in the logs, both sha256 and that the branch is a fast-forward of `beae1017`. All 5 mutants red, none hung; 30 ordinary blocks identical to the base; real Obsidian draws the error card for both elements. B's harness blocked the report file; logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh379-r2-review/logs-e79bb5b1/` and `.../logs/`.
- LOW-1 (a homebrew class note with `recoveries: 1e300` still never stops drawing): DROP. Same class as D4 (huge finite), needs a homebrew class note and the experimental hero sheet, same on the base. Named on the issue under the D4 veto point.
- INFO-1 (Respite in the hero sheet writes `.inf` / `.nan` as current Stamina when max Stamina is not finite): DROP. Only after someone types infinity or not-a-number as a class note's Stamina or as `max_stamina`; experimental, same on the base, no loop. Named on the issue.
- INFO-2: D4. INFO-3 (message for `1e300`): DROP, nobody types it. INFO-4 (exact bound not pinned): DROP, any finite bound does the job.
- LAND-READY: `e79bb5b1` on develop `beae1017`. Paste: `gh379-dse-verify-paste.md`. Closing comment for after the landing: `gh379-closing-comment.md` (check the sha first; then close #379 and remove `in progress`).
- LANDED: develop `e79bb5b1` (workspace merge `70bcb0c3`). Paste applied. Closing comment posted, #379 closed, `in progress` removed. Plugin CI run 51947010716 was still in progress.
