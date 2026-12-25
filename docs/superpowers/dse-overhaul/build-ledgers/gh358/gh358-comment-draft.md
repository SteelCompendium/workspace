DRAFT: fill in the gate results from r4 before posting.

The leftover code is gone, and the comments that still described it are corrected. Nothing a plugin user sees changes. This is ready to land and is not on `develop` yet.

**One choice you may want to veto.** The initiative tests compared the current parser with the old one, `parseEncounterData`. I ran the old parser one last time on all 35 test cases and saved its results as fixture files, and the tests now compare with those. The old parser is then deleted.

The alternative was to keep the old parser as a file only the tests use. The saved results have one cost: a new test case needs its expected result written by hand.

**Removed**

- `registerElements()`, the `LivePreviewBlockHost` stub, `parseEncounterData`, the `ReferenceResolver` class, the six static `parseYaml` methods and `JsonSchemaValidator.ts`.
- `extractFirstDsBlock` is still used, so it moved to `src/utils/firstDsBlock.ts`.

Checks that only the deleted tests made (file lookup, `scc:` references, refused Stamina bar and counter blocks) now run against the code the plugin uses.

**Left for later:** #371, `parseNegotiationData`, another parser only the tests call. This issue does not list it.

Tests: RESULTS
