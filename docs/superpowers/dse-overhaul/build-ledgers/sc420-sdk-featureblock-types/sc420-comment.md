**Done and ready to land: the SDK now has typed fields for a featureblock feature's `power_roll`, `sections`, `enhancements`, `intro`, `body`, `trailing` and `level`, and it keeps them when it writes.** Nothing is needed from you to land it.

The ticket said nothing was broken, but something was. The SDK read these fields and then dropped all seven when it wrote JSON or YAML. Across the 156 featureblocks in the unified data, every one is now kept, and nothing else in the output changed.

**Two choices you can veto**

* I added optional fields to `Feature` instead of a separate `RichFeature` class. A featureblock already holds a list of `Feature`, so existing code keeps working.
* Featureblock output gets longer. Most of these fields repeat text that is already in `effects`, and I chose to keep everything the schema declares.

**In the plugin**

* It can drop one cast when it moves to the next SDK release: the one that reads a feature's `level`. It reads none of the other six fields.
* The dropped `level` also affects the plugin today. Inserting a featureblock as a full block loses its "Level N Advancement" bands; 53 published blocks have leveled features. I found this by running the SDK and reading the plugin's code, not in Obsidian. It is filed as [draw-steel-elements #369](https://github.com/SteelCompendium/draw-steel-elements/issues/369), with what to do at the SDK bump.

**Not fixed here**

SC-805 (Backlog): the featureblock itself still loses `kind`, `role` and `terrain_type`, and dynamic terrain is written back as a plain featureblock. A written featureblock also fails its own schema, as it did before this change. Both need small decisions first.

npm users get this with the next SDK release. The changelog entry is under Unreleased and I did not bump the version; publishing is yours.

**For the record**

* `data-sdk-npm` commit `59343cb`, one commit on top of `v3` (`8b14cf1`). Files changed: the feature model, its DTO, two test files and the changelog.
* Build clean, 16 of 16 test suites, 555 tests (548 before). An independent review repeated the build, the tests and the full data check with its own scripts and found nothing that needs fixing. The current plugin source also compiles against this version.
