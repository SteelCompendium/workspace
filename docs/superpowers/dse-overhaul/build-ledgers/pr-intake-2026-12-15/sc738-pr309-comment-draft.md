Thank you for this fix. Keeping non-Latin letters in condition names is something we want. It didn't make it into 7.0.2, and we can merge it after a few changes:

1. **Change the base to `develop`.** `main` only holds released versions. All work goes into `develop`.
2. **Rebase onto the current `develop`.** #308 was merged first. It moved `slugConditionKey` out of `src/elements/conditionDisplay.ts` and into `src/utils/Conditions.ts`, so your change now conflicts. Please make the same change in its new place in `Conditions.ts`. The conditions window builds its keys there, so a fix left in the old file would not reach it.
3. **Keep combining marks.** `[^\p{L}\p{N}]` treats combining marks as separators, so `हिन्दी` becomes `ह-न-द` and Thai `ไฟไหม้` loses its tone mark. `[^\p{L}\p{M}\p{N}]+` keeps them.
4. **Turn the SC-257 test into a normal test.** `test/dom/views/conditions-modal-matrix.test.ts` (about line 497) has a `test.failing('SC-257 …')` that records this exact bug. Your fix makes it pass, which fails the run. Change it to `test(...)`. Please run the full `npx jest`, not only the unit project.

Small one, if you like: Cyrillic `й` currently folds to `и`, so `бой` and `бои` get the same key.
