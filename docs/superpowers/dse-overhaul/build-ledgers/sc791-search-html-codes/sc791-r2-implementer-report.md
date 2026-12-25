# SC-791 round 2: implementer report

**Summary**
- DONE. Two query tests added (F2) and `bench.cjs` now searches the decoded title. `sc-search-core.js` is as in round 1.
- Gates: `node --check` 0; `node --test tests/*.test.js` 130/130.
- Each new test fails when `search()` reads the query as HTML (strip or decode), in all three places it reads it.
- Bench `--gate` before and after the edit: identical (#1 98.4%, 103/103 abilities, PASS).
- `sc791-v2.patch` rewritten; applies to 86f1b88990 and b890d08a2a, alone and with each held patch in either order.
- Both site copies deleted. No commits. W and W/v2 clean.

## Tests added (`tests/sc-search-core.test.js`)
- "a query is plain text: '<weak>' is not stripped as a tag": finds `potency/`.
- "a query is plain text: a typed '&lt;' is not decoded": `M &lt; WEAK` gives the potency `terms.lt === false`.

Mutated copies of the core, both tests run on each:

| `search()` change | strip test | decode test |
|---|---|---|
| strip tags: whole query / term list only / MiniSearch query only | fails in all three | passes |
| decode codes: whole query / term list only / MiniSearch query only | passes | fails in all three |

## Bench
- `tests/search/bench.cjs`: requires the core for `plainText` (the stock worker does not load it), and `const q = Core.plainText(p.title)`.
- Before and after, default sample (500 pages): #1 98.4% (492, 8 at 2-3), feature/ability 103/103, PASS.
- Before and after, all 2,601 unique-title pages (`--sample 100000`): #1 97.4% (2,534 / 63 / 3 / 1, 0 missing), abilities 628/631, PASS.
- Output is the same line for line apart from setup time. Reason: the only unique title with a code, "Gods & Religion", is not in the default sample, and it ranks #1 both with the code (through the OR fallback) and without.

## Patch
`git diff --stat`: core 51 lines changed, test 84, bench 3 (123 insertions, 15 deletions).

`git apply --check` (scratch clone, index only), exit 0 in all 20 cases: on each of 86f1b88990 and b890d08a2a, sc791 alone, then each of `sc345-v2.patch`, `sc346-v2.patch`, `sc782-v2.patch` alone, before sc791 and after it. The bench edit stays in; it conflicts with neither sc345 nor sc346, which also edit `bench.cjs`.

Beyond the brief: all four patches applied together on 86f1b88990 give `node --check bench.cjs` 0, bench PASS (98.4%, on the same built index) and tests 133/133.

## Cleanup
Deleted `sc791-r1-impl/site` and `sc791-r1-review/site` under the scratchpad. The index used here is the one in `sc785-r1-review/tip/site`, which is untouched. Round 2 scratch is in `/tmp/claude-1000/s/281410877227/scratchpad/sc791-r2-impl/`.

## Drive-by fixes
None.

## Follow-ups
No new ones. Round 1's item 2 (bench searching coded titles) is done by this round.
