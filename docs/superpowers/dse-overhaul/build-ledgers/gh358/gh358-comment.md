The leftover code is gone, and the comments that still described it are corrected. Nothing a plugin user sees changes. The work is finished and tested, but not on `develop` yet.

**One choice you may want to veto.** The initiative tests compared the current parser with the old one, `parseEncounterData`. I saved the old parser's results for all 35 test cases as fixture files, and the tests now compare with those. The old parser is deleted.

The alternative was to keep the old parser as a file only the tests use. The saved results have one cost: a new test case needs its expected result written by hand.

**Removed**

- `registerElements()`, the `LivePreviewBlockHost` stub, `parseEncounterData`, the `ReferenceResolver` class, the static `parseYaml` methods and `JsonSchemaValidator.ts`.
- `extractFirstDsBlock` is still used, so it moved to `src/utils/firstDsBlock.ts`.

Some checks existed only in the deleted tests, such as `~~~` fences and bare `scc:` references. They now run against the code the plugin uses.

**Left for later:** #371 covers `parseNegotiationData`, another parser that only the tests call. This issue does not list it.

An independent review found no behaviour change. On `fa4dc3e2` (branch `gh358`, based on `develop` `29829577`):

- jest: 16274 passed, 2 skipped
- real-Obsidian lifecycle: 66/66
- e2e: 0 failed, 564/564 pairs covered
- print screenshots: 320/320 unchanged
