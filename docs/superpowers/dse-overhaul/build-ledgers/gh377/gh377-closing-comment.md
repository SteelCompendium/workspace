Fixed on `develop`: a montage with `success_limit: .inf` or `failure_limit: .inf` draws and says "no limit set" instead of freezing Obsidian. It is not in a release yet.

Reopen this if you disagree with one of these choices:

- A huge ordinary limit is not capped. From about 55 the boxes should start to run off the card, and `success_limit: 100000` still hangs Obsidian. A cap needs a decision on what the card shows instead of the boxes.
- `successes: .inf` and `failures: .inf` also read as 0. The issue only asked for the limits.

Also filed: #379, `recoveries_max: .inf` crashes the tab in a stamina bar and in the hero sheet.

Commit: `426b9cee` on `develop`.
