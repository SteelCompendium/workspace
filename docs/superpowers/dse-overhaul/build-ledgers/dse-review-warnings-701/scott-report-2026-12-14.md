# Scott's report, 2026-12-14 (verbatim, relayed by the dispatcher)

Context (dispatcher facts): DSE 7.0.1 was released 2026-12-14T13:40:29Z on Scott's go. It is the GitHub release `7.0.1` (Latest), tag at dse `1c7300bd`, and dse `main` = `develop` = `1c7300bd`. It is SC-736's fix for Obsidian's review rejecting 7.0.0. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/dse-obsidian-review-701/`. The local mirror of the review is `npm run lint:review` (dse-verify battery row 2b). Standing order: no tag, release or main push without Scott's explicit in-session go (`docs/working-preferences.md`).

Scott's message, verbatim:

7.0.1 results are in and they passed.  There are still some warnings:

```
Releases

Recommendation
Missing GitHub artifact attestations for release assets
main.js, styles.css
Artifact attestations let users cryptographically verify the provenance of the release assets, proving they were built from the source repository. Learn more

Network requests

Pass
No suspicious network patterns found.

Behavior

Warning
Direct Filesystem Access: Uses the Node.js fs module to access the filesystem outside of the Obsidian vault API. Can read and write any file on the system.

Recommendation
Vault Enumeration: Enumerates all files in the vault (vault.getFiles, getMarkdownFiles, etc.). Gives the plugin access to every file path in the vault.

Recommendation
Clipboard Access: Reads or writes the system clipboard. May expose content copied from outside Obsidian.

Recommendation
Dynamic Code Execution: Executes dynamically generated code via eval() or new Function(). Prevents full static analysis of plugin behavior.

Pass
Vault Read: Reads individual vault files via the Obsidian API (vault.read, vault.cachedRead)

Pass
Vault Write: Creates or modifies vault files via the Obsidian API (vault.modify, vault.create, etc.)

Source code

Warning
Do not import Node.js built-in module "node:child_process". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
e2e/driver/artifacts.ts:5

Warning
Do not import Node.js built-in module "node:fs". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
e2e/driver/artifacts.ts:6
e2e/driver/authoring.ts:14
e2e/driver/authoringTrips.ts:4
e2e/driver/dse.ts:13
e2e/driver/pendingReporter.ts:6
e2e/driver/state.ts:4
e2e/driver/sync.ts:16
e2e/specs/compendium/prose-card.e2e.ts:5
e2e/specs/sync/known-bugs.e2e.ts:6

Warning
Do not import Node.js built-in module "node:os". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
e2e/driver/artifacts.ts:7
e2e/driver/sync.ts:17

Warning
Do not import Node.js built-in module "node:path". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
e2e/driver/artifacts.ts:8
e2e/driver/authoring.ts:15
e2e/driver/authoringTrips.ts:5
e2e/driver/dse.ts:14
e2e/driver/env.ts:3
e2e/driver/pendingReporter.ts:7
e2e/driver/state.ts:5
e2e/driver/sync.ts:18
e2e/specs/compendium/prose-card.e2e.ts:6
e2e/specs/sync/known-bugs.e2e.ts:7

Warning
Obsidian's configuration folder is not necessarily .obsidian, it can be configured by the user. Use Vault#configDir to get the current value
e2e/driver/dse.ts:161
e2e/driver/sync.ts:48
e2e/driver/sync.ts:90
e2e/driver/sync.ts:91
e2e/driver/sync.ts:92
e2e/driver/sync.ts:101
e2e/driver/sync.ts:101
e2e/driver/sync.ts:101
e2e/driver/sync.ts:124
e2e/driver/sync.ts:558
e2e/driver/sync.ts:579
e2e/driver/sync.ts:579
e2e/driver/syncMigration.ts:56
e2e/driver/syncMigration.ts:56
e2e/specs/sync/known-bugs.e2e.ts:29
e2e/specs/sync/known-bugs.e2e.ts:166
e2e/specs/sync/known-bugs.e2e.ts:168
e2e/specs/sync/known-bugs.e2e.ts:215
e2e/specs/sync/known-bugs.e2e.ts:217
e2e/specs/sync/known-bugs.e2e.ts:221
e2e/specs/sync/known-bugs.e2e.ts:221
e2e/specs/sync/migration-run.e2e.ts:17
e2e/specs/sync/migration-summary.e2e.ts:47

Warning
Unexpected await of a non-Promise (non-"Thenable") value.
e2e/driver/dse.ts:313
e2e/driver/dse.ts:333
e2e/driver/dse.ts:352
e2e/driver/dse.ts:442
e2e/driver/dse.ts:450
e2e/driver/dse.ts:467
e2e/specs/counter/counter-bugs.e2e.ts:110
e2e/specs/counter/counter-focus.e2e.ts:44
e2e/specs/stamina-bar/stamina-modal-stepper-focus.e2e.ts:61

Warning
Avoid unnecessary logging to console
Learn more
e2e/driver/session.ts:27
e2e/specs/sync/canary.e2e.ts:9
e2e/specs/sync/canary.e2e.ts:13
e2e/specs/sync/legacy-window.e2e.ts:140
e2e/specs/sync/migration-preview.e2e.ts:24
e2e/specs/sync/migration-run.e2e.ts:27
e2e/specs/sync/migration-run.e2e.ts:35
e2e/specs/sync/migration-run.e2e.ts:88
e2e/specs/sync/migration-run.e2e.ts:205
e2e/specs/sync/migration-summary.e2e.ts:38
e2e/specs/sync/migration-summary.e2e.ts:131
e2e/specs/sync/migration-summary.e2e.ts:151
e2e/specs/sync/migration-summary.e2e.ts:165
e2e/specs/sync/migration-summary.e2e.ts:207

Warning
Do not import Node.js built-in module "node:crypto". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
e2e/driver/sync.ts:15

Warning
Use 'window.setTimeout()' instead of 'setTimeout()' for popout window compatibility.
e2e/driver/sync.ts:668
e2e/driver/sync.ts:705
e2e/specs/sync/migration-summary.e2e.ts:200

Warning
Use 'FileManager.trashFile()' instead of 'Vault.trash()' to respect the user's file deletion preference.
main.ts:892

Warning
Uses document.createElement instead of Obsidian's createEl helpers
obsidianmd/prefer-create-el
src/framework/host/previewScrollPin.ts:491
visual-harness/shim/obsidian.ts:52

CSS lint

Warning
Unexpected browser feature "multicolumn" is only partially supported by Obsidian 1.11.4
styles-source.css:129
styles-source.css:295
styles-source.css:838
styles-source.css:1001
styles-source.css:1154
styles-source.css:2820
styles-source.css:2924
styles-source.css:3159
styles-source.css:3238
styles-source.css:3239
styles-source.css:3248
styles-source.css:3391
styles-source.css:3593
styles-source.css:4381
styles-source.css:4523
styles-source.css:5362
styles-source.css:5600
styles-source.css:5702
styles-source.css:12183
styles-source.css:13489
styles-source.css:13525
styles-source.css:13612
styles-source.css:13659
styles-source.css:16209
styles-source.css:16270
visual-harness/sc379/round2.css:474
visual-harness/sc379/sc379.css:189
visual-harness/sc379/sc379.css:992
visual-harness/sc191/round4.css:424
visual-harness/sc191/round5.css:135
visual-harness/sc191/round5.css:436
visual-harness/sc191/round6.css:79
visual-harness/sc191/round6.css:422

Warning
Unexpected browser feature "css-display-contents" is only partially supported by Obsidian 1.11.4
styles-source.css:140
styles-source.css:301
styles-source.css:1010
styles-source.css:4386
styles-source.css:15473
visual-harness/sc191/candidates.css:389
visual-harness/sc191/candidates.css:435
visual-harness/sc191/candidates.css:577

Warning
Unexpected browser feature "text-decoration" is only partially supported by Obsidian 1.11.4
styles-source.css:577
styles-source.css:2895
styles-source.css:3045
styles-source.css:18239
styles-source.css:19723
styles-source.css:19724
styles-source.css:19752
visual-harness/sc379/sc379.css:127
visual-harness/sc379/sc379.css:365
visual-harness/sc191/round2.css:1335

Warning
Unexpected browser feature "css-clip-path" is only partially supported by Obsidian 1.11.4
styles-source.css:5515
styles-source.css:5519
styles-source.css:5773
styles-source.css:5777
styles-source.css:9582
styles-source.css:9648
styles-source.css:9918
styles-source.css:15640
styles-source.css:15644
styles-source.css:15648
styles-source.css:15652
styles-source.css:15679
styles-source.css:15716
styles-source.css:17220
visual-harness/sc191/candidates.css:130
visual-harness/sc191/candidates.css:140
visual-harness/sc191/round2.css:78
visual-harness/sc191/round2.css:1193
visual-harness/sc191/round2.css:1205
visual-harness/sc191/round2.css:1553
visual-harness/sc191/round3.css:99

Warning
Unexpected browser feature "extended-system-fonts" is not supported by Obsidian 1.11.4
styles-source.css:10426

Warning
Unexpected browser feature "css-text-indent" is only partially supported by Obsidian 1.11.4
styles-source.css:18283

Warning
Unexpected duplicate "border-color"
styles-source.css:433

Warning
Unexpected duplicate "color"
styles-source.css:437

Warning
Unexpected duplicate "background-image"
styles-source.css:10220

Warning
Unexpected duplicate "background"
styles-source.css:10554
styles-source.css:10672
styles-source.css:11088
styles-source.css:11252
styles-source.css:11257

Warning
Unexpected duplicate "border-bottom"
styles-source.css:10560
styles-source.css:10678

Warning
Unexpected duplicate "box-shadow"
styles-source.css:10631
styles-source.css:10726

Warning
Avoid !important — override styles by increasing selector specificity or using CSS variables instead.
styles-source.css:588
styles-source.css:589
styles-source.css:596
styles-source.css:16153
styles-source.css:16236
styles-source.css:17080
styles-source.css:17217
styles-source.css:17452
styles-source.css:17473
styles-source.css:17474
styles-source.css:17475
styles-source.css:17476
styles-source.css:17486

Warning
Avoid :has — it can cause significant performance issues due to broad selector invalidation.
styles-source.css:111
styles-source.css:112
styles-source.css:113
styles-source.css:114
styles-source.css:115
styles-source.css:116
styles-source.css:9243
styles-source.css:12167
styles-source.css:12207
styles-source.css:12773
styles-source.css:12789
styles-source.css:12795
styles-source.css:12815
styles-source.css:12827
styles-source.css:12838
styles-source.css:12842
styles-source.css:12846
styles-source.css:12862
styles-source.css:12900
styles-source.css:12915
styles-source.css:12941
styles-source.css:13013
styles-source.css:13019
styles-source.css:13024
styles-source.css:13031
styles-source.css:13256
styles-source.css:13317
styles-source.css:13323
styles-source.css:13398
styles-source.css:13456
styles-source.css:13459
styles-source.css:13465
styles-source.css:14043
styles-source.css:14044
styles-source.css:14059
styles-source.css:14060
styles-source.css:14079
styles-source.css:14080
styles-source.css:14081
styles-source.css:14093
styles-source.css:14097
styles-source.css:14103
styles-source.css:14104
styles-source.css:14105
styles-source.css:14109
styles-source.css:14110
styles-source.css:14114
styles-source.css:14115
styles-source.css:14460
styles-source.css:14461
styles-source.css:14463
styles-source.css:14464
styles-source.css:14471
styles-source.css:14472
styles-source.css:14479
styles-source.css:14480
styles-source.css:14482
styles-source.css:14483
styles-source.css:15840
styles-source.css:17216
styles-source.css:17289
styles-source.css:17293

Dependencies

Warning
Dependency has a potential vulnerability advisory
fast-uri
Upgrade to a version outside the vulnerable range (>=3.0.0 <=3.1.3). Learn more

Build verification

Pass
Build reproduced the release main.js byte-for-byte
main.js
This confirms users are running exactly the code visible in the repository.
```
