**Fixed and ready to land: abilities written to sc-md and read back now keep their cost, usage and keywords in the right fields, and files with Windows line endings read correctly.** Nothing is needed from you to land it.

Checked by writing all 527 statblocks in the unified data and reading them back:

* **Cost read as ability type:** 61 statblocks before, 0 now.
* **Usage read as a keyword:** 97 before, 0 now.
* **Text after a roll:** the text in Throw Fit and No Escape now becomes its own effect, instead of attaching to the roll above it.
* **Windows line endings:** every statblock now reads the same as with normal line endings.
* No statblock or feature field that was right before is wrong now, and the files the SDK writes are unchanged.

**The rule I chose for the `(…)` in a title:** it is an ability type only if it says Signature, Signature Ability, Heroic, Heroic Ability, Triggered or Free Strike. Anything else is a cost.

**This changes one thing for SDK users:** a villain action read from sc-md now has `cost: "Villain Action 1"`, where it used to have that as `ability_type`. The published JSON already does it this way. The changelog says so.

**Not changed:** in 38 statblocks, effects still come back split in two or merged, with no text lost. The sc-md format can't tell those cases apart. The default icon also still comes back as if it had been set. The reader's code comment now lists these limits.

npm users get the fix with the next SDK release. The changelog entries are under Unreleased and I did not bump the version; publishing is yours.

**Other problems found, not fixed here (all in Backlog)**

* SC-751: the possible content bug in this ticket is real. steel-etl publishes the roll line of Laser Lancet and Flashing Fangs as effect text.
* SC-752: reading a feature from sc-md drops some bulleted lines (18 features) and paragraph breaks (about 156).
* SC-753: the summoner's Call Forth is published with its cost inside its name.

**For the record**

* `data-sdk-npm` commits `b779cae`, `297ba71` and `0efdae5`, on top of `v3` (`4eb6517`).
* Build clean, 16 of 16 test suites, 507 tests (466 before).
* An independent review found two regressions in edge cases that only hand-written files can hit. Both are fixed. The final reader code is identical to the copy the reviewer tested.
* One extra fix: a link inside a power roll line no longer loses its colons, which broke the link.
