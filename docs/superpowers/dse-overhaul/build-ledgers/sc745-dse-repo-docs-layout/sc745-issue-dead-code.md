Every element now runs on Element Framework v2, but some of the code it replaced is still in the tree, and several comments still say the old path is in use. A contributor who reads `main.ts` first gets the wrong picture. Nothing a plugin user sees is affected.

**Code the plugin no longer needs**

- `src/utils/RegisterElements.ts`: `registerElements()` has an empty body. `main.ts` still imports and calls it.
- `src/framework/host/LivePreviewBlockHost.ts`: a stub that is never constructed. Live Preview works without it.
- `parseEncounterData` in `src/drawSteelAdmonition/EncounterData.ts`: called only by tests.
- The `ReferenceResolver` class in `src/utils/ReferenceResolver.ts`: used only by `parseEncounterData` and tests.
- The static `parseYaml` methods in `src/model/`, and the schema registry in `src/utils/JsonSchemaValidator.ts` that `main.ts` still sets up for them.

**Comments that are no longer true**

- `main.ts`: the import block, the comment above `initializeElementFrameworkV2`, and the `onload` comments about "not-yet-migrated" elements.
- `src/framework/registerFrameworkElements.ts` header: "Both paths coexist".
- `src/framework/seams/refs.ts` and `src/framework/validation.ts` headers: say the old files stay live for legacy elements.
- `src/framework/host/BlockHost.ts` header: describes `LivePreviewBlockHost` as a planned host.
- `src/elements/horizontal-rule/view.ts` header: says `horizontalRuleProcessor.ts` is kept. It is deleted.

**Take care with**

- `extractFirstDsBlock` in `ReferenceResolver.ts` is still used by `seams/refs.ts` and `SccRefProvider.ts`. Keep it, or move it.
- The initiative tests use `parseEncounterData` as the reference result that the new parser is compared with. Decide what replaces that check before deleting it.
- `test/dom/framework/plugin-wiring.test.ts` asserts that `registerElements()` registers nothing. That test goes with the function.
- `.repo-docs/architecture.md` lists these leftovers. Update it in the same change.

Found while correcting the developer docs (SC-745).
