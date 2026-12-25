# SC-791 round 2: test additions

The review found the code ready. This round adds tests and one bench fix; `sc-search-core.js` does not change. The round 1 brief (`sc791-r1-implementer-brief.md` in this folder) still applies: paths, working rules, no commits, clean trees at the end, and return format. Scratch goes in a new folder, `/tmp/claude-1000/s/281410877227/scratchpad/sc791-r2-impl`.

1. Apply `sc791-v2.patch` in `W/v2`.
2. Review finding F2: no test covers ruling R3, that the query is plain text. `search()` was changed to strip tags from the query, and then to decode codes in it, and all tests still passed. Add to `tests/sc-search-core.test.js`: a search for `<weak>` finds `potency/`; in a search for `M &lt; WEAK` (typed with the code), the result's terms have `lt: false`. Show that each fails when `search()` strips tags, or decodes codes, in the query.
3. `tests/search/bench.cjs` searches each title as it stands in the index, so "Gods &amp; Religion" is searched with its code. Decode it with `Core.plainText`, or the smallest equivalent if the core is not loaded there. Run the bench with `--gate` before and after and report the numbers; explain any change.
4. Save the new diff over `sc791-v2.patch`. Check with `git apply --check` that it applies to 86f1b88990 and b890d08a2a, and that it applies together with each of these held patches, in either order: `sc345-search-echelon-lore/sc345-v2.patch`, `sc346-search-noise/sc346-v2.patch` and `sc782-free-triggered-action-label/sc782-v2.patch`, under `W/docs/superpowers/dse-overhaul/build-ledgers/`. If the bench edit conflicts with one of them, leave it out and say so.
5. `node --check` on the core and `node --test tests/*.test.js`. Then restore the files in `W/v2`.
6. Delete two scratch copies of the site, each with its literal path: `/tmp/claude-1000/s/281410877227/scratchpad/sc791-r1-impl/site` (yours) and `/tmp/claude-1000/s/281410877227/scratchpad/sc791-r1-review/site` (the reviewer's, finished with). If a delete is blocked, skip it and say so.

`sc791-changelog-bullet.md` was rewritten by the owner; leave it alone. Report to `sc791-r2-implementer-report.md` in this folder, summary first.
