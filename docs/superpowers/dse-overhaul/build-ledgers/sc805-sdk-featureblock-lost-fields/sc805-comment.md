**Done and ready to land: the SDK now keeps a featureblock's `kind`, `role` and `terrain_type`, and dynamic terrain stays dynamic terrain.** Nothing is needed from you to land it.

All 156 published featureblocks now pass `featureblock.schema.json` after the SDK reads and writes them. None did before. 155 of them come back identical to the published record; the other one, Gnoll Malice, gains an empty `effects` list on one feature.

**Two choices you can veto**

* **Dynamic terrain:** the block remembers the type it was read with. I did not make a separate class, because the schema calls dynamic terrain a featureblock.
* **The schema failure:** the SDK no longer writes `type` and `feature_type` on a featureblock's features. I left the schema alone. The published data has neither key, and the SDK works out the feature type from the feature itself. Code that reads `feature_type` from SDK-written featureblocks will no longer find it there. Standalone features and statblock features still have both keys.

**Also fixed**

The SDK's format detection did not recognize published dynamic terrain at all. It now reads it as a featureblock.

**In the plugin, at the next SDK release**

It can drop both casts that read `kind`. One plugin test will fail at that point, because inserted dynamic terrain will contain `role` and `terrain_type`, which the card does not draw. I added the details to [draw-steel-elements #369](https://github.com/SteelCompendium/draw-steel-elements/issues/369), which already tracks that update.

**Not fixed here**

SC-806 (Backlog): featureblocks read from the SDK's own Markdown format still fail the schema, as they did before. They use older fields that the schema does not declare, and fixing that needs a decision.

npm users get this with the next SDK release. The changelog entries are under Unreleased and I did not bump the version; publishing is yours.

**For the record**

* `data-sdk-npm` commits `e8bf236` and `c414811`, on top of `v3` (`59343cb`).
* Build clean, 16 of 16 test suites, 576 tests (555 before). Output for the 2,120 published features and statblocks did not change.
* An independent review repeated the build, the tests and the full data check with its own scripts. It found two small things, both fixed in the second commit and checked again.
