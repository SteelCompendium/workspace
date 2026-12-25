The same SDK release will also change how a featureblock itself is written (Linear SC-805). When the plugin moves to it:

- `kind` is now typed on `Featureblock` and written by `toDTO()`. Both `kind` casts can go: `featureblockKindOf` in `src/elements/featureblock/view.ts`, and the one in `trimSnapshotDTO` in `src/authoring/compendiumInsert.ts`. This replaces the note above that the `kind` cast has to stay.
- `role` and `terrain_type` are now written too, so they appear in an inserted full block. The card does not read them. One test fails because of this: `test/dom/authoring/compendiumSearchModal.test.ts`, "featureblock: every other surviving top-level key changes the render when removed" (the `pillar` fixture). Either render the two fields, or drop them in `trimSnapshotDTO`.
- Dynamic terrain is now written as `type: dynamic-terrain`, not `type: featureblock`. It therefore skips the `trimmed.type === 'featureblock'` branch in `trimSnapshotDTO`. The result is the same today, but any trimming added to that branch has to cover both types.
- A featureblock's features are no longer written with `type` or `feature_type`. Blocks that already have them still read correctly.
- The comments in `compendiumInsert.ts` and the test titles that say `kind` never reaches `toDTO()` will be out of date.

Found by running the plugin's type check and jest against the new SDK build: the type check is clean, and that one test is the only failure.
