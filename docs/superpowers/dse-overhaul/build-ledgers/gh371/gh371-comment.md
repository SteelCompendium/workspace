`parseNegotiationData` is deleted, and the tests build their models with `new NegotiationData(parseYaml(source))` instead. Nothing a plugin user sees changes. The work is finished and tested, but not on `develop` yet.

**Two choices you may want to veto**

- I removed two tests and two other checks that only tested the deleted function. The element's own tests already check the same bad blocks, and break when the parsing is broken on purpose.
- There is no CHANGELOG entry, because users see no difference.

A sixth test file also used the function, `negotiation-options-menu.test.ts`. It is changed too.

An independent review found no problems. On `a1e7fc3b` (branch `gh371`, based on `develop` `9e399530`):

- jest: 16439 passed, 2 skipped (two fewer than before: the two removed tests)
- real-Obsidian lifecycle: 66/66
- e2e: 0 failed, 564/564 pairs covered
- print screenshots: 320/320 unchanged
