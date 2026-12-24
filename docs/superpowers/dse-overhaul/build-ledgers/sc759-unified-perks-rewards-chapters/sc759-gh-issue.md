Two old notes, `Rules/Chapters/Perks.md` and `Rules/Chapters/Rewards.md`, have no migration target. `docs/compendium-migration-map.md` lists them as "chapter aggregate page with no unified counterpart". After migrating, links to them are not updated.

**Cause:** the compendium download was missing the Heroes book's Perks and Rewards chapters, because each book's chapter overwrote the others. steel-etl now writes one file per book (Linear SC-759): `chapter/heroes/perks.md`, `chapter/beastheart/perks.md`, and `chapter/<book>/rewards.md` for Heroes, Beastheart and Summoner. `chapter/perks.md` and `chapter/rewards.md` no longer exist.

**Fix:**

- Regenerate the map with `tools/gen-migration-map.mjs`, but only once a `data-unified` release contains the new files. #354 needs the same regeneration, so do both together. Check that the two notes map to the Heroes files.
- Correct two texts that say a compendium file's path always follows from its SCC code: the comment on `sccToFilePath` in `src/refs/SccResolver.ts`, and "Compendium data source" in `.repo-docs/integration.md`. It is no longer true for these five files. The resolver finds them by the `scc` in their frontmatter.

No resolver change is needed. The current `SccResolver` was run against the new files, and all 3,109 codes opened the right one.
