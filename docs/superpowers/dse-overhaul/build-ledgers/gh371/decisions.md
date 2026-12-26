# GH #371 decisions ledger

Ticket: SteelCompendium/draw-steel-elements #371, "Remove parseNegotiationData, a leftover parser only the tests call". Labels: DS Negotiation, Refactor.
Worktree: /home/scott/code/steelCompendium/worktrees/gh371 (branch `gh371`). Base: dse origin/develop `9e399530`.
No Scott rulings on the issue (0 comments, checked 2026-12-25). Scott is away; everything below is an OWNER call he may veto.
Never deploy, tag, release, publish or push. The dispatcher lands.

## Owner calls (2026-12-25)

- **D1:** delete `parseNegotiationData` and the then-unused `parseYaml` import. The function is `new NegotiationData(parseYaml(source))` plus an "Invalid YAML format" wrapper, so no recorded results are needed (unlike #358: the code it ran is the live constructor, which stays).
- **D2:** tests that build a model use `new NegotiationData(parseYaml(source))`, as the issue says, and not the element's `parse`. `parse` also records which keys were absent, which would make the `legacyBytes` check in `negotiation.test.ts` depend on the code it checks.
- **D3:** the comparing test (`negotiation-serialize.test.ts`, "identical to the legacy parse path") compares with `new NegotiationData(parseYaml(frodoYaml))`.
- **D4:** in `negotiation-wrong-types.test.ts`, checks whose only subject is the deleted function go, provided the same case is checked on the live path. The YAML syntax error is the pipeline's own card (`test/dom/elements/negotiation-wrong-types.test.ts`).
- **D5:** the issue lists five test files; there is a sixth, `negotiation-options-menu.test.ts`. Same change.
- **D6:** no CHANGELOG entry: nothing a plugin user sees changes.

## Authorship
- r1: implementer A.
- r2: reviewer B (review + battery).

## Log
- r1 done (A): head `a1e7fc3b` on `9e399530`, 8 files, +41/-68. tsc, lint, lint:review as expected; jest 16439 / 2 (two tests of the deleted function out). `main.js` sha256 `15375c81...`, 25 bytes smaller: only the unused `require("obsidian")` binding went. `styles.css` unchanged. So shots, freeze and parity are run, not carried.
- r1 follow-up (add no-controls and untouched-note asserts to the YAML syntax error test): DROP. The error card is the pipeline's and is the same for every element; the deleted test never checked those either.
- r2 (reviewer B): review + full battery on `a1e7fc3b`, brief `gh371-r2-review-brief.md`.
- r2 (B): PASS on `a1e7fc3b`, 0 findings above INFO; 16 of 16 mutants red on head. Full battery, one run each, no red: tsc clean; lint 0/1; lint:review 0/42; jest 16439/2; lifecycle 66/66; e2e 1049/1056, 0 failed, 7 known-bug, 564/564; shots 656 strict OK; freeze 320/320; parity 0/0/24. B's harness blocked the report file; evidence logs in `/tmp/claude-1000/s/281410877227/scratchpad/gh371-r2-review/`.
- r2 INFO (`src/elements/negotiation/model.ts:4` and `src/elements/counter/model.ts:4` say the `parseYaml` call is in `pipeline.ts`; it is in `blockBody.ts:45`, called from there): DROP. Older than this change, and still points a reader to the right step.
- LAND-READY reported to the dispatcher; comment posted on #371 (`gh371-comment.md`); paste: `gh371-dse-verify-paste.md`.
- LANDED: dse develop `a1e7fc3b`, workspace main merge `7ccf937a`, dse-verify paste applied (`43ab8fe9`). Closing comment posted, #371 closed.
