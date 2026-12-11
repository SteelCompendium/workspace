# SC-653 r1 — survey report (read-only)

**Executive summary**
- **Recommend A + C:** the trash button appears only when the folder looks like a compendium, and when it is used the folder goes to the vault's own `.trash` folder (`vault.trash(folder, false)`), never to `fileManager.trashFile`. B (a second confirmation that names the file counts) is optional; Scott decides.
- **Detector:** a folder looks like a compendium when at least 20 of its files are compendium files. A compendium file is a file at a known compendium path (`detect().legacyPaths + newLayoutPaths`, already computed), or, as an option, a file whose frontmatter `file_dpath`/`file_basename` names its own path (3070 of 3093 data-unified files do this).
- **Key history:** since SC-125, any folder with at least 20 pre-7.0.0 paths gets the *migration* offer instead (`main.ts:763`). So this window now only sees (i) folders of user files and (ii) 7.0.0 compendiums whose sync record (manifest) was lost. It never sees "a compendium downloaded by an older version", so its wording is wrong for every case it actually gets.
- **Trash semantics (Obsidian 1.14.4 bundle):** `trashFile` maps `system` → `vault.trash(f,true)`, `local` → `vault.trash(f,false)`, `none` → `vault.delete(f,true)`, which is permanent. `vault.trash` never deletes: the system-trash failure path falls back to the local `.trash`, and the local path is a plain rename on both desktop and mobile. `promptForDeletion` is no help: users can switch it off with "don't ask again", and it calls `trashFile`.
- **Keep everything is safe** for user files. Sync never overwrites or deletes a file it did not install, and only a byte-identical copy of a compendium file is ever added to its manifest.
- **Product decisions for Scott:** (P1) what a non-compendium folder gets: "Cancel / Sync into this folder anyway", or a plain refusal; (P2) the vault `.trash` vs the system trash for the folder; (P3) whether to add B; (P4) whether the per-file sync removals keep following Obsidian's "Deleted files" setting.
- No shot, freeze, e2e or lifecycle test captures this window. Jest tests and docs move.

Worktree `draw-steel-elements` @ `7b9e82cf`, clean before and after. Bundle: `obsidian-1.14.4.asar` → `app.js` sha256 `958ce57f…a2df9` (identical to SC-643 r2's copy), `main.js` `5d90e373…2cba`.

## 1. Every path that can trash, delete or move what Sync did not install

| # | Site | Reaches | Guards |
|---|---|---|---|
| 1 | `main.ts:818` `fileManager.trashFile(root)` | **The whole Destination folder, user notes included.** It is permanent under "Permanently delete". | Fires when there is no manifest (`:743`), the folder has children (`:761`), it is not a legacy layout (`:763`), and the user clicks the danger button in `LegacyCompendiumModal`. Other guards: busy lock (`:793`), setting re-read (`:801`), changed-folder check (`:807`), vault-root checks (`:757`, `:814`, `LegacyCompendiumModal.ts:31`). **Nothing checks what the folder contains.** |
| 2 | `CompendiumSyncService.ts:245` `trashFile(existing)` (sync phase 2) | Only `TFile`s listed in the *old* manifest, missing upstream, and byte-identical to the recorded hash (`:240-244`). Never folders. | A manifest entry plus a hash match. A user file can get in only if it was byte-identical to the incoming compendium file at first sync (adopted as `unchanged`, `:210-213`) or was adopted by migration (#4). |
| 3 | `CompendiumSyncService.ts:214-218` `modifyBinary` | Overwrites a managed file even if the user edited it (by design, F2 §3.4). | Manifest membership. |
| 4 | `CompendiumMigration.ts:620` `renameFile` (migration, "Migrate compendium" command `main.ts:601-603` → `offerMigration` `:853`) | Moves files sitting at exact legacy paths. Nothing is deleted. Modified or unknown files are first backed up with `createBinary` into a backup folder. `reconcile` (`:672-704`) then adds the moved paths to the manifest, so the next sync may overwrite them (#3). | ≥20 legacy paths, or a pending migration; dry-run modal; vault-root guards (`:855`, `plan` `:381`). |
| 5 | `manifest.ts:82` `adapter.remove` | Only our own `compendium-manifest.json`, in the plugin's config folder. | Fixed path. |
| — | `e2e/driver/dse.ts:179` `vault.delete` | e2e scratch vault only (test harness). | Not product code. |

Entry points to #1: the `sync-compendium` command (`main.ts:589`), the Settings Sync button (`SettingsTab.ts:600`) and the search modal's empty-state Sync button (`compendiumInsert.ts:402`). `src/` has no `vault.delete`, `vault.trash`, `adapter.rmdir` or `adapter.trashLocal`. Unit tests currently **encode the bug**: `syncCompendiumBusy.test.ts:51-57` sets up `homebrew.md` ("not a compendium file") and `:169` expects it to be trashed. `syncCompendiumDestination.test.ts:85,142-152` does the same.

## 2. What an old compendium really looks like

**Download history (git):**
- Every *released* version up to 6.0.2 (tags 2.0.0…6.0.2) used `CompendiumDownloader` against `steelCompendium/data-md-dse` (`main.ts:14-15` at those tags), asset `repo.zip`, Destination default `DS Compendium`.
- On every download it **deleted the folder outright**: `vault.delete(dir, true)` (`1dc8f654^:src/utils/CompendiumDownloader.ts`, "Delete the existing compendium"), then extracted the zip at the folder root.
- So an old install holds exactly one data-md-dse release, plus whatever the user added since.
- Layout: `Rules/…`, `Bestiary/…`, in 2024 trees also top-level `Abilities/`, `Kits/`, `Cultures/`…, plus `README.md`, `Rules/README.md`, `Bestiary/README.md` (`docs/compendium-migration-map.md:751-790`).
- No marker file exists. The 2024 trees have no `source` frontmatter key (map doc :35).
- 7.0.0 (unreleased, `1dc8f654` 2026-07-16, not in any tag) syncs data-unified `md-dse-unified-en.zip`: 20 type folders (`feature` 1592, `monster` 699, …), no files at the top level.
- Its frontmatter carries `scc` (3060/3093), `source: mcdm.*` (3057) and `file_dpath`+`file_basename` that equal the file's own relative path (**3070/3093**). Measured on `workspace/data/data-unified/en/unified/md-dse`.

**Existing check:** `detect()` (`CompendiumMigration.ts:343-365`) counts `legacyPaths` (exact keys of `migrationMap.json`: 3290 mapped old paths from 243 releases, 2036 in the final release) and `newLayoutPaths` (2058 distinct mapped 7.0.0 targets). `isLegacyLayout = legacyPaths ≥ 20`.
- **Order matters.** When the window was added (`1dc8f654`) it was the *only* path for old installs: `main.ts` checked `manifest === null && children > 0` and showed it.
- SC-125 (`85761dfe`, 2026-08-10) put the ≥20-legacy check *ahead* of it. Real data-md-dse installs now go to migration.
- What is left for this window: user folders, an old tree pruned below 20 legacy paths, and an **intact 7.0.0 tree without a manifest**. A plugin reinstall deletes `.obsidian/plugins/<id>/`; so does a device whose `.obsidian` is not synced. Such a tree measures `newLayoutPaths` = 2058.

**Proposed detector** `looksLikeCompendium(root)`:
- `compendiumFiles = legacyPaths + newLayoutPaths` (from `detect()`; synchronous, no reads), optionally plus unmapped files whose `metadataCache` frontmatter has `file_dpath/file_basename` equal to their relative path.
- The folder looks like a compendium iff `compendiumFiles ≥ LEGACY_DETECTION_THRESHOLD (20)`.
- Report `otherFiles = filesInRoot − compendiumFiles` for the window's text.
- Path-only undercounts a data-unified tree by about 1035 files, so `otherFiles` is wrong without the frontmatter term. Use the frontmatter term if the count is shown.

| Case | Result | Error |
|---|---|---|
| (a) folder of user notes | 0 hits → no trash | FP only if the user keeps ≥20 notes at exact compendium paths (`condition/bleeding.md`, `Rules/Conditions/Bleeding.md`). In practice those are copies of compendium files. |
| (b) old compendium + a few user notes | data-md-dse: never reaches this window (migration). data-unified: detected → trash offered. **The user notes go into the trash with the folder.** | Safety FN. Mitigated by C (recoverable) and by B or the `otherFiles` count in the text. |
| (c) old compendium the user edited | Paths unchanged → detected. Frontmatter self-location survives unless edited out. | Edits go to `.trash` (recoverable under C). |
| (d) each historical layout | data-md-dse 2024 / 2025 / final (6.0.2 = same downloader): ≥20 legacy hits → migration. **Unverified offline:** per-release hit counts for the earliest 2024 tags (no clone, no network). The code comment at `CompendiumMigration.ts:93-99` claims ">2,400" for the smallest release; top-level 2024 folders alone account for 118 mapped keys. data-unified without manifest: 2058 path hits + 3070 frontmatter. | A future data-unified release that renames paths lowers the path hits, but stays far above 20. The frontmatter term doesn't depend on paths. |
| (e) near-empty folder, one stray file | 0 hits → no trash | none |

`metadataCache` may be incomplete just after start-up. Fall back to the path-only count, which errs on the safe side (fewer hits → no trash).

## 3. Obsidian 1.14.4 trash semantics (bundle evidence)

All offsets are into `scratchpad/sc653-r1-survey/obs1144-app-sc653.js`.

- **`FileManager.trashFile`** @1797133: `trashOption` `"system"` → `vault.trash(e,!0)`; `"local"` → `vault.trash(e,!1)`; `"none"` → **`vault.delete(e,!0)`, a permanent delete**; any other value → no-op. Default `trashOption:"system"` @1410471.
- **`Vault.trash(e,system)`** @1429414: the vault root is a no-op. If `system` is true it calls `adapter.trashSystem(path)`; **only if that returns true does it stop**, otherwise it falls through to `adapter.trashLocal`. With `system` false it goes straight to `trashLocal`. No path in `Vault.trash` calls delete or remove.
  - Desktop `trashSystem` @552798: `this.trash(fullPath)` → `ipcRenderer.sendSync("trash")` (@3936620). `main.js` @193957 runs `shell.trashItem` in a try block and returns `false` on any error, which triggers the local fallback. So Linux without a trash, or a failed OS trash, ends in `.trash/`, never a delete.
  - Mobile (Capacitor) `trashSystem` @1350601: native `Dw.trash` in try/catch, failure → `false` → local fallback. What the native call does when it succeeds can't be read from JS.
  - `trashLocal`, desktop @553093: `mkdir .trash` (recursive), then `fsPromises.rename` to `.trash/<name>` or `<name> 2`, `3`…, never overwriting. Mobile @1351007: `fs.mkdir` + `fs.rename`, same unique naming. A failure throws; nothing is deleted.
- **So `vault.trash(f, false)` always moves the file or folder into `<vault>/.trash/`.** It is a public API (`obsidian.d.ts` 1.13.1 :7449, since 0.9.7) that can never be a permanent delete, on any platform. `vault.trash(f, true)` can't be permanent either, but on mobile it relies on the native call.
- **`Vault.delete`** @1424171: `adapter.remove` / `adapter.rmdir`. Permanent.
- **`FileManager.promptForDeletion`** (public since 0.15.0) @1794331: shows Obsidian's own confirmation (with a warning when the setting is permanent delete or the folder is non-empty) **only if `promptDelete` is on**. Users can switch it off with "Don't ask again". It then calls `trashFile`. So it is neither a reliable second confirmation nor a safe path.
- **Costs of C:**
  - `vault.getConfig("trashOption")` is not in the public d.ts, so the plugin can't follow the user's choice of "system" vs "local".
  - `eslint-plugin-obsidianmd` 0.3.0 `prefer-file-manager-trash-file` is on at **warn** in `recommended` and flags `vault.trash`/`vault.delete`. It needs a justified `eslint-disable-next-line`, and community review may ask about it.
  - `.trash` is hidden in Obsidian's file list. The "Show trash" command only appears when the setting is "local" (@2903380).

## 4. What Sync does after "Keep everything" (`CompendiumSyncService.applySync` `:156-267`)

- **Phase 1, per incoming path under the root:**
  - Path absent → created (`:196-202`).
  - Path occupied by a folder → skipped (`:204-207`).
  - Path occupied by a byte-identical file → `unchanged`, and **added to the manifest** (`:210-213`).
  - Path occupied by a different file with no old-manifest entry → **`skippedConflicts`, never written** (`:219-222`).
  - On a case-insensitive file system, a file that differs only in case makes `vault.createBinary` throw "File already exists." (bundle @1422429, `adapter.exists` check). The sync errors out; nothing is overwritten.
- **Phase 2** trashes only old-manifest entries that still hash-match. On a first sync the old manifest is null, so nothing is trashed.
- **Later syncs:** the manifest holds only created or byte-identical files. A user's own note never enters it, so it is never updated or trashed (r2 probe, `sc643-r2-review-report.md:77-79`). The one exception is migration-adopted files (§1 #4), which only exist after the user accepted the migration.
- **Cost to the user:** about 3,000 compendium files in ~20 type folders land inside their notes folder. Removing them later has to be done by hand; the manifest says which files are ours.
- **Verdict:** "Sync into this folder anyway" is data-safe and can be offered. Whether it *should* be (clutter) is P1.

## 5. Options

| Option | User sees | Build cost | Moves |
|---|---|---|---|
| **A. Detector gates trash** | Compendium-like folder: today's window with corrected text (e.g. "looks like a Draw Steel compendium with no sync record"). Other non-empty folder: a window with no trash button. P1 options: (i) "“Notes” already has your own files" + **Cancel** (focus) / **Sync into this folder** (adds the compendium beside them; nothing of yours changes), plus a pointer to Settings → Destination folder; or (ii) a refusal Notice: "pick an empty folder or DS Compendium". | `main.ts:761-826` branch plus a detector helper next to `detect()` (~30 lines with frontmatter). Modal gets a `kind`/variant param, or a new class. **A new `Modal` class must be swept or declared in `visual-harness/shoot.mjs:3795-3806` `HOSTLEAK_MODALS_UNREACHABLE`**, or `assertModalRegistry` fails. | The jest tests in §6 |
| **B. Second confirmation** | After the danger click: "Move “X” (N files, M of them not compendium files) to the trash?" with Cancel focused. | One more confirm step (an in-modal second state, or a small DseModal: same registry note). | Modal tests |
| **C. Never permanent** | "…moved to the `.trash` folder in your vault" (or the system trash with local fallback, P2). | `main.ts:818` → `vault.trash(root, false)` + eslint-disable with reason. Fakes need `trash()`: `test/fakes/fakeObsidian.ts` (`FakeFileManager` @208, the vault) and `test/mocks/obsidian-core.ts`. | `syncCompendiumBusy:169`, `syncCompendiumDestination:142-152` assertions |
| D. Trash only compendium files (considered) | Trashes the files at compendium paths and keeps the rest. | Per-file loop, partial-failure handling, larger tests. | — |

**Recommendation: A + C.**
- A meets the spec's first clause directly: a notes folder is never offered for trash.
- C meets "never deletes permanently" for the one remaining trash path, and it also covers case (b) user notes caught inside a real compendium folder.
- `promptForDeletion` can't stand in for B (see §3).
- Add B only if Scott wants belt-and-braces. If B is skipped, put the `otherFiles` count in the window text (it needs the frontmatter term).

**P4:** the per-file sync removal (`CompendiumSyncService.ts:245`) only trashes unmodified compendium files, which can be downloaded again. Recommend leaving it on `trashFile` (it respects the user's setting) but **fixing its false comments**: `:74` "recoverable" and `:245` "never vault.delete" (`trashFile` *is* `vault.delete` under "none").

## 6. Test surface

- **Jest:**
  - `test/dom/views/legacy-compendium-modal.test.ts`: 6 tests (`:32` title "Existing compendium folder found", body contains root + "never"; `:46` button labels; `:55` focus; `:60`/`:67` onChoice; `:86` source hygiene).
  - `test/dom/framework/syncCompendiumBusy.test.ts`: `seedLegacyModalTrigger` `:51-57` seeds `homebrew.md`; `:127` (busy refusal, no trash), `:169` (idle trash, then sync), with `stubMigrationPlan` detection `:62`.
  - `test/dom/framework/syncCompendiumDestination.test.ts`: seed detection `:85`; window and `trashFile(folder)` `:142-152`; no-window/no-trash cases `:111-113`, `:177-179`, `:194`, `:207-208`, `:221-227`, `:241-247`.
  - `test/unit/data/compendiumMigration.test.ts` (`detect`) and `compendiumDestinationGuard.test.ts`, if `detect` changes.
  - Several seeds must become compendium-like for any test that still expects the trash button.
- **e2e:** none. No spec opens this window. SC-441 owns real-Obsidian e2e for it. The `_census` manifests don't list it.
- **Lifecycle:** none (`obsidian-lifecycle.mjs` has no sync, legacy or trash scenario).
- **Visual harness:** no shot. `shoot.mjs:3802` declares `LegacyCompendiumModal` unreachable ("opened only by main.ts…"). As long as no CSS changes, **freeze, parity and shots don't move**; only a new Modal class touches the registry.
- **Docs and text that become wrong or must change:**
  - `docs/compendium-sync.md:63-80` ("Anything else … move that folder to the trash").
  - `docs/migrating-to-7.md:170-177` ("anything moved to the trash is recoverable": false today).
  - Plugin `CHANGELOG.md:1195-1199` ("never a hard delete"; "offers … moving a pre-7.0 compendium folder to the trash").
  - `.repo-docs/decisions/2026-07-01-data-unified-and-scc-resolution.md:44-46`.
  - `LegacyCompendiumModal.ts:1-13` header ("confirmed action", "pre-7.0.0 CompendiumDownloader install").
  - `main.ts:696-701` doc ("confirmed legacy-folder choice").
  - `CompendiumSyncService.ts:74,245`.
  - Workspace `CHANGELOG.md` `## Unreleased` bullet.

## Artifacts (scratch, `…/scratchpad/sc653-r1-survey/`)
`asar_extract_sc653.py`, `ctx_sc653.py`, `obs1144-app-sc653.js`, `obs1144-main.js-sc653`, `obs1144-package-sc653.json`, `detector_stats_sc653.py`, `detector-stats-sc653.out`.
