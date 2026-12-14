# Scott's report, 2026-12-13 (verbatim, relayed by the dispatcher)

Context (dispatcher facts): DSE 7.0.0 was released 2026-12-13T01:30:29Z on Scott's go —
GitHub release `7.0.0` (Latest), tag at dse `2822d4ab`, dse `main` = `develop` = `2822d4ab`.
Release procedure + history: `docs/superpowers/dse-overhaul/build-ledgers/sc11-release-7-0-0/`.
Standing order: no tag/release/main push without Scott's explicit in-session go (`docs/working-preferences.md`).

Scott's message, verbatim:

Release got rejected by obsidian:
```
## Source code

- **Error**: Disabling 'obsidianmd/prefer-file-manager-trash-file' is not allowed.
  - main.ts:889
- **Error**: Disabling 'obsidianmd/no-tfile-tfolder-cast' is not allowed.
  - src/authoring/CompendiumSearchModal.ts:33
- **Error**: Disabling 'obsidianmd/prefer-window-timers' is not allowed.
  - src/data/CompendiumSyncService.ts:268, src/data/CompendiumSyncService.ts:471
- **Error**: Disabling '@typescript-eslint/no-explicit-any' is not allowed.
  - src/utils/ReferenceResolver.ts:66
- **Error**: Unsafe assignment to innerHTML
  - visual-harness/shim/obsidian.ts:42
- **Warning**: Do not import Node.js built-in module "node:child_process". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
  - e2e/driver/artifacts.ts:5
- **Warning**: Do not import Node.js built-in module "node:fs". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
  - e2e/driver/artifacts.ts:6, e2e/driver/authoring.ts:14, e2e/driver/authoringTrips.ts:4, e2e/driver/dse.ts:13, e2e/driver/pendingReporter.ts:6, e2e/driver/state.ts:4, e2e/driver/sync.ts:16, e2e/specs/compendium/prose-card.e2e.ts:5, e2e/specs/sync/known-bugs.e2e.ts:6
- **Warning**: Do not import Node.js built-in module "node:os". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
  - e2e/driver/artifacts.ts:7, e2e/driver/sync.ts:17
- **Warning**: Do not import Node.js built-in module "node:path". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
  - e2e/driver/artifacts.ts:8, e2e/driver/authoring.ts:15, e2e/driver/authoringTrips.ts:5, e2e/driver/dse.ts:14, e2e/driver/env.ts:3, e2e/driver/pendingReporter.ts:7, e2e/driver/state.ts:5, e2e/driver/sync.ts:18, e2e/specs/compendium/prose-card.e2e.ts:6, e2e/specs/sync/known-bugs.e2e.ts:7
- **Warning**: Obsidian's configuration folder is not necessarily `.obsidian`, it can be configured by the user. Use `Vault#configDir` to get the current value
  - e2e/driver/dse.ts:161, e2e/driver/sync.ts:48, e2e/driver/sync.ts:90, e2e/driver/sync.ts:91, e2e/driver/sync.ts:92, e2e/driver/sync.ts:101, e2e/driver/sync.ts:101, e2e/driver/sync.ts:101, e2e/driver/sync.ts:124, e2e/driver/sync.ts:558, e2e/driver/sync.ts:579, e2e/driver/sync.ts:579, e2e/driver/syncMigration.ts:56, e2e/driver/syncMigration.ts:56, e2e/specs/sync/known-bugs.e2e.ts:29, e2e/specs/sync/known-bugs.e2e.ts:166, e2e/specs/sync/known-bugs.e2e.ts:168, e2e/specs/sync/known-bugs.e2e.ts:215, e2e/specs/sync/known-bugs.e2e.ts:217, e2e/specs/sync/known-bugs.e2e.ts:221, e2e/specs/sync/known-bugs.e2e.ts:221, e2e/specs/sync/migration-run.e2e.ts:17, e2e/specs/sync/migration-summary.e2e.ts:47
- **Warning**: Unexpected `await` of a non-Promise (non-"Thenable") value.
  - e2e/driver/dse.ts:313, e2e/driver/dse.ts:333, e2e/driver/dse.ts:352, e2e/driver/dse.ts:442, e2e/driver/dse.ts:450, e2e/driver/dse.ts:467, e2e/specs/counter/counter-bugs.e2e.ts:110, e2e/specs/counter/counter-focus.e2e.ts:44, e2e/specs/stamina-bar/stamina-modal-stepper-focus.e2e.ts:61
- **Warning**: Avoid unnecessary logging to console
  - https://docs.obsidian.md/Plugins/Releasing/Plugin+guidelines#Avoid+unnecessary+logging+to+console
  - e2e/driver/session.ts:27, e2e/specs/sync/canary.e2e.ts:9, e2e/specs/sync/canary.e2e.ts:13, e2e/specs/sync/legacy-window.e2e.ts:140, e2e/specs/sync/migration-preview.e2e.ts:24, e2e/specs/sync/migration-run.e2e.ts:27, e2e/specs/sync/migration-run.e2e.ts:35, e2e/specs/sync/migration-run.e2e.ts:88, e2e/specs/sync/migration-run.e2e.ts:205, e2e/specs/sync/migration-summary.e2e.ts:38, e2e/specs/sync/migration-summary.e2e.ts:131, e2e/specs/sync/migration-summary.e2e.ts:151, e2e/specs/sync/migration-summary.e2e.ts:165, e2e/specs/sync/migration-summary.e2e.ts:207
- **Warning**: Do not import Node.js built-in module "node:crypto". Node.js APIs are not available on mobile. Use a dynamic import() or require() guarded by Platform.isDesktop instead.
  - e2e/driver/sync.ts:15
- **Warning**: Use 'window.setTimeout()' instead of 'setTimeout()' for popout window compatibility.
  - e2e/driver/sync.ts:668, e2e/driver/sync.ts:705, e2e/specs/sync/migration-summary.e2e.ts:200, visual-harness/chromeSurfaces.ts:45, visual-harness/entry.ts:2554, visual-harness/entry.ts:2556, visual-harness/entry.ts:2557, visual-harness/entry.ts:2825
- **Warning**: This assertion is unnecessary since the receiver accepts the original type of the expression.
  - jest.config.ts:66, jest.config.ts:76, src/framework/host/adoptView.ts:59, src/framework/kit/RecoveriesStrip.ts:257, src/framework/kit/stepper.ts:195, src/views/StaminaEditModal.ts:263, visual-harness/chromeSurfaces.ts:58, visual-harness/entry.ts:2357
- **Warning**: Unexpected any. Specify a different type.
  - jest.config.ts:66, jest.config.ts:76, visual-harness/entry.ts:2291, visual-harness/entry.ts:2301, visual-harness/entry.ts:2302, visual-harness/entry.ts:2303, visual-harness/entry.ts:2315, visual-harness/entry.ts:2316
- **Warning**: "builtin-modules" should be replaced with an alternative package.
  - https://github.com/es-tooling/module-replacements/blob/main/docs/modules/builtin-modules.md
  - package.json:55
- **Warning**: "js-yaml" should be replaced with an alternative package.
  - https://github.com/es-tooling/module-replacements/blob/main/docs/modules/js-yaml.md
  - package.json:65
- **Warning**: Unexpected undescribed directive comment. Include descriptions to explain why the comment is necessary.
  - src/authoring/CompendiumSearchModal.ts:33, src/data/CompendiumSyncService.ts:268, src/data/CompendiumSyncService.ts:471, src/prefs/fontStacks.ts:56
- **Warning**: Uses `document.createElement` instead of Obsidian's `createEl` helpers
  - obsidianmd/prefer-create-el
  - src/elements/conditionColorHex.ts:20, src/elements/conditionColorHex.ts:28, src/framework/errorCard.ts:59, src/framework/errorCard.ts:60, src/framework/errorCard.ts:73, src/framework/errorCard.ts:74, src/framework/host/previewScrollPin.ts:491, src/framework/kit/undoNotice.ts:49, src/framework/kit/undoNotice.ts:50, src/framework/kit/undoNotice.ts:52, src/framework/mdTableWrap.ts:40, src/framework/sidebar/DseSidebarView.ts:357, src/framework/sidebar/DseSidebarView.ts:358-363, src/framework/sidebar/SidebarPanel.ts:430, src/framework/sidebar/SidebarPanel.ts:431, src/refs/rewriteSccAnchors.ts:40, visual-harness/entry.ts:2590, visual-harness/entry.ts:2658, visual-harness/entry.ts:2662, visual-harness/shim/obsidian.ts:41, visual-harness/shim/obsidian.ts:50
- **Warning**: This assertion is unnecessary since it does not change the type of the expression.
  - src/elements/conditions/panel.ts:178, src/elements/initiative/view.ts:396, src/elements/montage/view.ts:521, src/framework/roll/diceBridge.ts:37, visual-harness/entry.ts:1379, visual-harness/entry.ts:1380
- **Warning**: Use 'window.requestAnimationFrame()' instead of 'requestAnimationFrame()' for popout window compatibility.
  - visual-harness/entry.ts:2875, visual-harness/entry.ts:2875
- **Warning**: Do not write to DOM directly using innerHTML/outerHTML property
  - visual-harness/shim/obsidian.ts:42
```
