**Fixed and ready to land: the SDK now keeps a statblock's `cost` and `flavor` when it reads and writes JSON or YAML.** Nothing is needed from you to land it.

Checked against all 527 statblocks in the unified data:

* Before the fix, all 67 costs and all 53 flavor texts were lost. Now none are.
* Nothing else in any statblock's output changed.
* A statblock with no cost or flavor, or an empty one, gets no extra field.

npm users get this with the next SDK release. The changelog entry is under Unreleased and I did not bump the version; publishing is yours.

**Not fixed here**

SC-750 (Backlog): the SDK's sc-md markdown format has no place for `cost` or `flavor`, so writing a statblock to sc-md still loses them. That needs a small decision about the format first.

**For the record**

* `data-sdk-npm` commit `4eb6517`, one commit on top of `v3` (`efeecb5`, which includes SC-746). Files changed: the statblock model, its DTO, the parity test and the changelog.
* Build clean, 16 of 16 test suites, 466 tests (461 before). An independent review repeated the build, the tests and the 527-statblock check with its own script, and found no problems.
