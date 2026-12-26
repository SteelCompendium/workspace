# GH371 r1 report (implementer A)

## Executive summary

- STATUS: DONE_WITH_CONCERNS. Commit `a1e7fc3b` on `gh371`, not pushed. Base `9e399530` did not move on rebase.
- `parseNegotiationData` is deleted; `git grep` finds nothing (rc=1, `.repo-docs/` included).
- tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings.
- jest 16439 passed / 2 skipped (brief's base 16441 / 2): the two removed tests, nothing else.
- Concern: `main.js` is NOT byte-identical (-25 bytes). One `require("obsidian")` binding went with the unused import; the rest is minified-name churn.
- `styles.css` is identical. No expectation changed. No port was needed.

## Commit

`a1e7fc3bbdf39d53caf04dc739be5bbb1e8b2f5c` refactor(negotiation): remove parseNegotiationData, which only tests called (#371)

8 files, +41 / -68. No attribution line.

## Step 5 coverage

All in `test/unit/model/negotiation-wrong-types.test.ts` unless stated. "Old" is the line at base, "live" is the line at `a1e7fc3b`.

| Removed (old line) | Input / expectation | Live-path cover (live line) |
|---|---|---|
| test at 49 | `TYPED` -> name `'2024'` | line 39 test, line 41: `parseLikePipeline(TYPED)`, `expect(m.name).toBe('2024')` |
| assertion at 224 | text / list / number / `true` block -> "the block must be a map of keys." | line 219: `parseLikePipeline(body)`, same four inputs, same message |
| assertion at 230 | `''`, whitespace, comment only -> "the block is empty." | line 224: `parse(parseYaml(body), body)`, same three inputs, same message |
| test at 234, first assertion | `motivations:\n  - Legacy` -> item 1 must be an object | `test.each` case at line 181, identical input and message, through `parseLikePipeline` |
| test at 234, second assertion | `name: [unclosed` -> `/^Invalid YAML format: /` | `test/dom/elements/negotiation-wrong-types.test.ts:263`, "a YAML syntax error is still its own message, in its own stage" |

About the last row: I read that pipeline test. It mounts a `ds-negotiation` block with `name: [unclosed` through the real `ElementPipeline`. It asserts the card title matches `failed to render (parse)` (this throws if there is no card) and that the card has a message not starting `Invalid data`. It does not assert the message text, the absence of controls, or an untouched note. The `Invalid YAML format: ` prefix belonged only to the deleted function and exists on no live negotiation path.

## Jest accounting

- After: 352 suites passed, 1 skipped (353); 16439 passed, 2 skipped, 16441 total; 3 snapshots; exit 0.
- Base (from the brief, not re-run by me): 16441 passed / 2 skipped, 16443 total.
- -1: "the legacy entry point parseNegotiationData reads it the same way".
- -1: "the legacy entry point parseNegotiationData refuses them the same way, and a YAML syntax error is still its own message".
- 0: the assertions at 224 and 230 were inside tests that remain.
- 0: one rename in `negotiation-serialize.test.ts`, now "parse returns a real NegotiationData, identical to the class built from the parsed source".

## Build

| File | Base (matches brief) | After |
|---|---|---|
| `main.js` | `39c8ccaa2392821f5c137e55f5cd10fd5764c61bcc702a0a4bb5cefe51a96978` | `15375c81de734d772ec0fc90d64df3d5819ef3ba5f60b8b14c8508a1428292cd` |
| `styles.css` | `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` | identical |

What differs in `main.js` (1452915 -> 1452890 bytes):

- `require("obsidian")` occurs 85 times at base, 84 after. `parseYaml` occurs 18 times in both.
- With identifiers of 1 to 3 characters masked, the whole token stream differs by one 9-token run: `var KZ=require("obsidian"),YZ=new Set([...` became `var KZ=new Set([...`, at the head of the `NegotiationData` module.
- `Invalid YAML format: ` occurs 0 times in the base bundle, so the function was already tree-shaken out.

## Other notes

- A local `modelOf` helper in `test/dom/elements/negotiation.test.ts` and `test/unit/model/negotiation.test.ts`; inline construction elsewhere.
- The built `main.js` and `styles.css` were removed from the plugin root afterwards. `node_modules` stays. The tree is clean.
- Lifecycle, e2e, shots, freeze and parity were not run (reviewer's).

## Drive-by fixes:

None.

## Follow-ups:

- Optional: the pipeline YAML-syntax test (`test/dom/elements/negotiation-wrong-types.test.ts:263`) could also assert no controls and an untouched note, as its neighbours do.

## Evidence

All under `/tmp/claude-1000/s/281410877227/scratchpad/gh371-r1-impl/`: `gh371-base-build.log`, `gh371-after-build.log`, `gh371-static.log`, `gh371-tsc.log`, `gh371-lint.log`, `gh371-lint-review.log`, `gh371-jest.log`, `gh371-bundle-diff.txt`, `gh371-bundle-norm.txt`, `gh371-base-main.js`, `gh371-after-main.js`, `gh371-base-styles.css`.
