**Fixed and ready to land: a feature written to sc-md and read back now keeps its bulleted lines and its paragraph breaks.** Nothing is needed from you to land it.

Checked by writing all 1593 features in the unified data to sc-md, reading them back, and writing them again:

* **Changed text:** the second file differed from the first for 227 features before, and for 6 now. Those 6 have a sidebar-style callout inside their text, and the callout gains an icon. No rules text is lost.
* **`Spend 1–5 Ferocity`** and other cost ranges are now read as a cost.
* **Text after a trigger** is now its own effect. A second `**Trigger:**` no longer overwrites the first.
* No feature, statblock or featureblock field that was right before is wrong now, and the files the SDK writes are unchanged.

**Not changed, because sc-md can't tell these apart.** The text is kept, but it lands in a different field:

* A `**Label:**` paragraph inside effect text is read as its own effect.
* A callout is read as a nested feature.
* Power roll tiers written inside effect text are read as tiers.
* An effect named Trigger is read as the feature's trigger.

The reader's code comment lists these. 108 features still come back with their effects arranged differently, down from 281.

npm users get the fix with the next SDK release. The changelog entries are under Unreleased and I did not bump the version; publishing is yours.

**Other problems found**

* Feral Strike's four benefit bullets are published as one run-together line in the JSON. That is SC-314, already in Backlog.
* Minion Bridge published its "1 Essence" cost as an effect name. SC-753 picked that up.

**For the record**

* `data-sdk-npm` commits `d6dede3`, `543602f` and `8b14cf1`, on top of `v3` (`0efdae5`).
* Build clean, 16 of 16 test suites, 548 tests (507 before).
* An independent review found five minor problems, none affecting published data. All are fixed, and the final reader code is identical to the copy the reviewer tested.
* One extra fix: a link at the end of a title or effect name is no longer split into a name and a cost.
* One existing test failed in any folder with "feature" in its path. It no longer does.
