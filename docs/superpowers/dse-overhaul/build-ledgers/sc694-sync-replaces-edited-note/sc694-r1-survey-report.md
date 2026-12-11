# SC-694 r1 design survey: what Sync does with a compendium note the user edited

## Executive summary

1. **Today, same root** (`applySync`, `src/data/CompendiumSyncService.ts:197-260`). Not edited + changed: write, "updated". Not edited + unchanged: no write, "unchanged". Not edited + removed: trash, "removed". **Edited + changed: overwritten, no copy, counted "updated" (the ticket).** **Edited + unchanged: also overwritten (reverted to the release text), counted "updated". This happens on every Sync, even of the same release** (pinned at `test/unit/data/compendiumSyncMatrix.test.ts:73`). Edited + removed: kept in place, dropped from the manifest, counted in "N file(s) skipped to protect your changes". Deleted by the user: re-created, "new".
2. **The overwrite arm is the only one that never compares the file against the hash the manifest recorded** (`:222-230`). Every other arm where the user changed something leaves the file alone: removed upstream (`:257-258`) and the SC-706 changed-Destination case (`:223`, `:231-233`).
3. **The migration's backup** goes to the sibling folder `<root> backup (pre-7.0.0)`, which gets a `(2)` suffix if the folder exists, and mirrors the old relative paths. A report note is written at the vault root. The backup folder is promised "never touched again", so Sync cannot reuse it.
4. **The docs already promise option A.** `docs/compendium-sync.md:55-57` says "upstream files you've edited, are left alone". The code contradicts it.
5. **Option B has a real hazard.** Backup copies keep their `scc:` frontmatter. The plugin's SCC index covers the whole vault and keeps one path per code, last indexed wins (`src/refs/SccResolver.ts:189-205`). `CompendiumIndex.getEntry` reads that index first (`src/services/CompendiumIndex.ts:70-71`), so search, insert and embeds can show the backup copy instead of the real note. Obsidian also gets duplicate basenames, so `[[panther]]` links become ambiguous.
6. **RECOMMENDATION: A.** Keep the edited note in place and keep the hash recorded at install (the note stays managed). Report the note as kept, naming the count, and say how to get the release text back: delete the note and Sync again. That path is verified: a deleted managed file is re-created, `:205-210`, matrix rows 66 and 70. Also fix the "edited + unchanged" arm. Leave the migration unchanged: its adopted hash is the current bytes (`CompendiumMigration.ts:713`), so its own "the next sync replaces them" wording stays true.
7. **Text that must change under A:** the summary Notice (`CompendiumSyncService.ts:464-467`) and the "skipped" Notice and console labels (`:472-483`); `docs/migrating-to-7.md:156-158` ("the same rule that has always applied"); a new CHANGELOG [FIX] entry. These stay true under A: `SettingsTab.ts:582`, `docs/compendium-sync.md:8-12,55-57`, `getting-started.md:52-53`, the migration window and report strings.
8. **Under B these become false:** `SettingsTab.ts:582`, `docs/compendium-sync.md:55-57`, `docs/getting-started.md:52-53` and `CHANGELOG.md:1237-1238`.
9. **Markers that flip under either option:** the F1 pin `test/unit/data/compendiumSync.test.ts:284`, the matrix row `compendiumSyncMatrix.test.ts:73`, `[BUG-1]` `test/dom/framework/syncCompendiumBugs.test.ts:47` (plain) and `:54` (`test.failing`), and e2e `knownBug('SC-694')` `[SYNC-K03]` `e2e/specs/sync/known-bugs.e2e.ts:73` (failsWith `:86`).

---

## 1. Today's per-file decision table (dse `17187e4c`, post SC-706)

Code: `src/data/CompendiumSyncService.ts`. "Edited" means the current bytes' sha256 differs from `oldManifest.files[rel]`. `installedHere` (`:194-195`) is true when the old manifest's root equals the Destination. Phase 1 (`:197-241`) walks the incoming paths only. Phase 2 (`:247-260`) walks the old manifest's paths that are absent upstream. The new manifest's `files` is built only from Phase 1's `newFiles` (`:176`, `:262-271`), so Phase 2 files always leave the manifest.

| # | User edited? | Upstream | What Sync does | Bucket | Manifest after | What the user sees |
|---|---|---|---|---|---|---|
| 1 | no | changed | `modifyBinary` (`:228`) | `updated` | incoming hash | "N updated" (`:466`) |
| 2 | no | unchanged | nothing (`:218-221`) | `unchanged` | same hash | not mentioned |
| 3 | no | removed | `fileManager.trashFile` (`:254-256`) | `trashed` | dropped | "N removed" (`:467`) |
| 4 | **yes** | changed | **`modifyBinary`, edit lost, no copy** (`:222-230`) | `updated` | incoming hash | **"N updated", nothing else** |
| 5 | **yes** | unchanged | **`modifyBinary`: reverts the edit to the release text** (same arm, because current ≠ incoming) | `updated` | incoming hash | **"N updated"** |
| 6 | yes | removed | left in place (`:257-258`) | `keptModified` | dropped (now unmanaged) | "N file(s) skipped to protect your changes — see the developer console for the list." (`:475-476`); console key `userModifiedRemovedUpstream` (`:481`) |
| 7 | (deleted) | present | `createBinary` (`:205-210`) | `created` | incoming hash | "N new" |

Notes on the table:

- **Row 5 is wider than the ticket.** The ticket says "the next Sync that updates that note". In fact any Sync reverts an edit. `applySync` never reads the tag, and `main.syncCompendium` (`main.ts:744-861`) has no "already up to date" check, so pressing Sync twice on the same release still overwrites. Pinned as current behaviour, labelled BUG, at `test/unit/data/compendiumSyncMatrix.test.ts:73`: incoming `v1`, installed `v1`, disk `v1 + my edit`, bucket `updated`, after `v1`.
- The overwrite arm's own comment cites the spec: "Spec-sanctioned (F2 §3.4 step 3): upstream overwrites even if the user edited this managed file since install — deliberate, not a bug (review F1)" (`:226-227`). The same spec's design principle says "never hard-delete user modifications" (`workspace/docs/superpowers/dse-overhaul/F2-data-unified-sdk-integration-spec.md:298`). Overwriting with no copy is a hard delete of the modification.
- **SC-706 path (Destination changed, `installedHere` false).**
  - A file holding exactly the recorded bytes is updated (`:223`).
  - An edited file falls to `:231-233` and goes to `skippedConflicts`. It is not recorded, so it becomes an unmanaged squatter, and every later Sync skips it again.
  - It is reported by the same "N file(s) skipped to protect your changes — see the developer console for the list." Notice. The console key is `squattingOnCompendiumPaths` (`:480`); a folder squatting on a path (`:212-215`) also lands there.
  - Pinned by `test/unit/data/compendiumSync.test.ts:183` ("SC-706: a renamed compendium folder with a file the user EDITED … is skipped, bytes untouched").
  - Note the skipped count lumps `skippedConflicts + keptModified + rejectedPaths` (`:472`). The only per-file list is `console.warn` (`:477-483`). No report note is written.
- Summary Notice (verbatim, `:464-467`): `Draw Steel Elements: compendium ${tag} synced — ${created} new, ${updated} updated, ${trashed} removed.`

## 2. The migration's backup (`src/data/CompendiumMigration.ts`)

**Folder:**
- Name comes from `backupFolderName(root)`: `${root} backup (pre-7.0.0)` (`:208-212`).
- It is a sibling of the root. The doc comment at `:200-207` gives the reason: "A SIBLING of the compendium root, never a child … it would report every backup file as unmanaged content squatting on the compendium". That reason is slightly inaccurate: `applySync` only walks incoming and manifest paths, so a backup inside the root would not be seen by Sync. Other code does walk the root, though; see §4.
- If the folder already exists, the name gets a `(2)`, `(3)` suffix (`resolveBackupFolder`, `:830-837`). This is resolved at plan time and re-resolved at execute time (`:569-571`).

**Files inside:** `${folder}/${rename.oldRelative}`, the old legacy relative path, with the folder tree mirrored (`:580`). Example from `docs/migrating-to-7.md:134-135`: `DS Compendium backup (pre-7.0.0)/Rules/Careers/Disciple.md`.

**When:** Phase 0, before any move (`:553-599`). Only files with `modified !== false` are copied, which means edited files plus files whose state cannot be known (`:440-441`, `:564`). A file that could not be copied is not moved (`:589-595`, `:622-624`).

**Report note:**
- `writeReportNote` (`:743-823`) writes a new note at the vault root named `Draw Steel Elements migration report <stamp>.md`, with `(n)` added on collision (`:811-815`).
- Key strings in it:
  - `:766-770`: "**N file(s) were copied to `<folder>` before anything moved** — every compendium file whose contents did not match the final legacy release, so nothing you had written into one can be lost. That folder is yours: nothing in this plugin reads it, writes to it again, or deletes it. Delete it yourself once you are satisfied."
  - Section "Backed up before the move" (`:781-785`): "The copies are at the paths below. They are the recovery path if the sync replaces something you had written."
  - Section "Moved, but their content did not match the last legacy release" (`:786-791`): "You edited these, or you were on an older compendium release. They were moved like any other file. **The next sync overwrites them with the current official text** — copy anything of your own out of them first if you want to keep it."

**Migration window** (`src/views/CompendiumMigrationModal.ts`):
- Preview `:125-129`: "Before anything moves, N file(s) — every one whose contents do not match the final legacy release — are copied to "<folder>", a new folder beside your compendium. Nothing you wrote into a compendium file can be lost, and that folder is yours to delete whenever you are satisfied."
- Preview `:105-107`: "N of them do not match the final legacy release — either you edited them, or you were on an older compendium release. They are moved too, and listed at the end so you can check them."
- Summary `:303-305`: "N file(s) were copied to "<folder>" before anything moved. Delete that folder yourself once you are satisfied — nothing here ever touches it again."
- Summary list `:325`: "Your recovery path if the sync replaces something you had written."
- Summary list `:330`: "Edited by you, or from an older release. The next sync replaces them with the current official text."
- `describePlan` `:857` (console and dry run): "N of them are copied to "<folder>" first, so nothing you edited can be lost."

**How migrated files reach Sync:** `reconcile` adopts every moved file into the manifest with the hash of its *current* bytes (`:708-715`), edits included. So the first Sync after a migration sees those files as unedited (current = recorded) and overwrites them through row 1. The backup is what protects them. This holds under either option, so the migration's "the next sync replaces them" strings stay true under A.

## 3. Option A: keep the edited note, report it as kept

There are two possible manifest records:

- **A1 (recommended): keep `oldManifest.files[rel]`, the install hash.**
  - The note stays managed with a stale hash, and "edited" keeps being detected (current ≠ recorded). Every later Sync skips it while it stays edited.
  - If upstream later removes it, Phase 2 sees it and puts it in `keptModified`, which is consistent with row 6.
  - If the user reverts the edit by hand to the installed bytes, updates resume.
  - Upstream unchanged + edited (row 5) needs no write. It can be reported as unchanged or kept; suggestion: report "kept" only when incoming ≠ recorded, meaning a release change is being withheld.
  - Cost: the matrix assertion `manifest.files["f.md"] === hash(incoming)` (`compendiumSyncMatrix.test.ts:103`) becomes per-cell. The mixed-release test title "never … a kept edit" (`:112`) describes the removed-upstream kind of keep, and its assertions are unaffected.
- **A2: drop it from the manifest**, like SC-706's skip and `keptModified`.
  - The note becomes a squatter: skipped in `skippedConflicts` on every Sync forever, and a later upstream removal never considers it.
  - It is less informative than A1 ("yours" and "plugin-installed but edited" become indistinguishable).

**Is the note frozen forever?** Yes, under both A1 and A2, until the user acts. That is the intended meaning of "kept". The user never sees later release fixes to that note unless the report tells them. That is why the Notice must give the count and the way out.

**How the user gets the release version back:** delete the note (or move it aside) and Sync again. This is verified:
- `existing === null` leads to `createBinary` with no manifest check (`CompendiumSyncService.ts:205-210`).
- Pinned by the matrix rows "same tag again, file absent (the user deleted it): it comes back" (`compendiumSyncMatrix.test.ts:66`) and "newer tag, file absent … it comes back at the new content" (`:70`).
- This works under both A1 and A2.

**Risk of false "edited" positives under A** (incidental rewrites would freeze notes silently):
- The plugin's own compendium blocks (`ds-sb`, `ds-fb`, `ds-feature`, `ds-kit` in the fixtures) are read-only: "serialize (nothing persists)" (`src/elements/statblock/definition.ts:10`, `featureblock/definition.ts:10`, `feature/definition.ts:7`). DSE never writes into a compendium note.
- md-dse links are `scc.v1:` URIs, not vault paths, so Obsidian's link-rewrite-on-rename leaves them alone.
- The remaining risk is third-party plugins (Linter, property editors, line-ending tools). It is low, and the report would surface it.

## 4. Option B: write the new version, copy the user's version to a backup

**It is necessarily a hybrid.** Backing up and overwriting when upstream is *unchanged* (row 5) would shuffle the edit away on every same-release Sync. So B must still keep in place when incoming = recorded. Combined with row 6, B ends up with three behaviours for "user edited": removed → keep, unchanged → keep, changed → backup and overwrite.

**Location:**
- **Sibling, not inside the Destination.** Inside, `applySync` would not see it: Phase 1 walks incoming paths, Phase 2 walks manifest paths, so only an incoming path collision could hit it. But other code does walk the root:
  - The legacy window's "Move old compendium to trash" trashes the whole Destination folder (`main.ts:848`), backups included.
  - Migration `detect` and `unmapped` count every file under the root.
  - SC-706 first-sync detection opens "Existing compendium folder found" for a non-empty folder.
- **The migration's folder cannot be reused.** It is contractually never written again (`CompendiumMigration.ts:827-828`; modal `:304-305`; `docs/migrating-to-7.md:143-146`: "it will not overwrite an existing backup (a second migration makes `… (2)`)").
- So B needs a new name, e.g. `<root> backup (sync)`.
- **Naming on repeated syncs:**
  - Per-run folders, like the migration, would make one folder per release that changed an edited note, and these would pile up.
  - A single folder with `<rel stem> (<tag>).md` per file avoids that. A second edit plus a second release gives a second file with no collision. The same tag cannot produce a second backup unless the release is republished; add `(n)` dedupe anyway.

**Obsidian and plugin indexing (the real hazard):**
- Backups keep their frontmatter, e.g. `scc: mcdm.heroes.v1/kit/panther` (`test/fixtures/md-dse/kit/panther.md:10`).
- `SccResolver.seedIndex` and `handleChanged` index every markdown file in the vault by frontmatter `scc` into a `Map<code, path>`. Last write wins and there is no folder filter (`src/refs/SccResolver.ts:164-168`, `:189-205`).
- `resolve()` is safe while the Destination setting is current, because path derivation runs first (`:100-101`).
- `CompendiumIndex.getEntry` consults `codeToPath` (the index) **first** (`src/services/CompendiumIndex.ts:70-71`). `query` and `resolveSlug` walk `entries()` (`:154-172`).
- So compendium search, `/ds` insert and `RefUnwrapView` embeds can resolve a code to the old backup copy. Which file wins depends on event order and `getMarkdownFiles()` order, so it is nondeterministic.
- Mitigations: make `indexFile` ignore backup folders (a cross-cutting change; the migration's backup folder could get the same fix if legacy files carried `scc:`, which I did not verify), or give backups a non-`.md` extension (which makes them hard to read in Obsidian).
- Obsidian itself would show duplicate search hits, Quick Switcher entries and graph nodes, and a basename wikilink such as `[[panther]]` becomes ambiguous.

**Other B consequences:**
- The user's words leave the note their own links and embeds point at. After a Sync, an embed of the annotated note shows the official text, and the annotation exists only in the backup.
- The Notice cannot list paths. Following the migration's precedent ("Counts in a Notice are not 'left in place and listed'", `CompendiumMigration.ts:734-742`), B would also need a report note per Sync.

## 5. User-facing text that must change

| Text (verbatim) | Where | Under A | Under B |
|---|---|---|---|
| `compendium ${tag} synced — N new, N updated, N removed.` | `src/data/CompendiumSyncService.ts:464-467` | add a kept count, e.g. "…, N kept (you edited them)" | add "N backed up to <folder>" |
| `N file(s) skipped to protect your changes — see the developer console for the list.` and console keys `squattingOnCompendiumPaths` / `userModifiedRemovedUpstream` / `rejectedUnsafePaths` | `:472-483` | add the edited-and-kept list, plus a one-line way out: "delete the note and Sync again to get the release version" | add the backup list |
| "The compendium syncs into a folder in your vault. Only files installed by the plugin are updated or removed — your own notes in that folder are never touched." | `src/views/SettingsTab.ts:582` | stays true (optionally add "a compendium note you edited is kept as you left it") | **becomes false**: must say an edited compendium note is replaced and your version copied to <folder> |
| "Files you added yourself, or upstream files you've edited, are left alone; anything skipped is listed in a Notice and the developer console." | `docs/compendium-sync.md:55-57` | **already describes A** (the code contradicts it today) | **must change** |
| "Your own notes in the destination folder … are never touched" | `docs/compendium-sync.md:8-12` | stays | qualify |
| "Your own notes are never touched: the plugin only ever updates files it installed itself." | `docs/getting-started.md:52-53` | stays | qualify |
| "your own notes inside the compendium folder are never touched" | `CHANGELOG.md:1237-1238` (7.0.0 bullet) | stays | qualify |
| "This is the same rule that has always applied to plugin-installed compendium files, now applied to yours because the migration adopts them" | `docs/migrating-to-7.md:156-158` | **reword**: migrated files are still replaced by the next Sync because migration adopts them at their current bytes, but this is no longer "the rule" for edited synced notes | stays |
| Migration window `:325`, `:330`; report note `:783-790`; `describePlan :857` | `CompendiumMigrationModal.ts`, `CompendiumMigration.ts` | stay true (see §2, adoption hash) | stay true |
| "Files you keep are never overwritten or deleted; any that collide with compendium paths are skipped and reported." | `src/views/LegacyCompendiumModal.ts:42` | unaffected (first sync, no manifest) | unaffected |
| new [FIX] entry under 7.0.0 Unreleased | `CHANGELOG.md` (next to SC-706's entry at `:25-27`) | needed | needed |

## 6. Tests that pin today's behaviour

- `test/unit/data/compendiumSync.test.ts:284` — "F1 pin: managed file with BOTH a user edit AND an upstream change is overwritten (spec-sanctioned)". Asserts `updated` and the new content (`:290-291`). **Flips under A and under B.**
- `test/unit/data/compendiumSyncMatrix.test.ts:73` — row "newer tag, release unchanged for this file but the user edited it (current behaviour: BUG …)": bucket `updated`, after `v1`. **Flips under A and under B**: kept in place, no write. Header comment at `:7-8` names the F1 pin. Under A1 the per-cell recorded-hash assertion (`:103`) also needs a per-cell expected hash.
- `test/dom/framework/syncCompendiumBugs.test.ts:36` describe "SC-694 a sync overwrites a compendium file the user edited":
  - `:47` plain "current behaviour: the edit is gone, no copy is kept anywhere, and the Notice only says "1 updated"". Delete it.
  - `:54` `test.failing` "correct behaviour: the user's edit survives somewhere (kept in place or copied aside)". Drop `.failing`. It passes under A or B.
- `e2e/specs/sync/known-bugs.e2e.ts:73` — `knownBug('SC-694', '[SYNC-K03] a Sync keeps what the user wrote in a compendium file it updates (in place or copied aside)')`, failsWith `/the user's edit is gone from the vault/` (`:86`). `everyText` (`:23-34`) skips `.obsidian/`, so under B a backup under the plugin data folder would *not* satisfy it. A sibling folder would.
- Unaffected but adjacent:
  - `compendiumSync.test.ts:183` (SC-706 edited skip)
  - `compendiumSyncMatrix.test.ts:76`, `:112`, `:197` (removed-upstream kept)
  - `compendiumMigration.test.ts:308` ("THE POINT: the next sync UPDATES the moved files"; it holds under A because of the adoption hash)
  - `compendiumMigration.test.ts:823` (report note contains "overwrites them with the current official text")
  - e2e `sync-runs.e2e.ts:73` [SYNC-S02]
  - `known-bugs.e2e.ts:342` [SYNC-D14] ("25 updated" after migration; holds under A)

I did not run jest: the worktree has no `node_modules` (`Module ts-jest … was not found`), and I did not install it so the tree stays as found. The pins above are quoted from source. The ledger's measured baseline at `17187e4c` is jest 15018 passed, which includes them.

## 7. Recommendation: A (variant A1), with the row-5 fix and reporting

What A changes:
- Same-root managed file: when current ≠ recorded (the user edited it), keep it in place.
  - Record the install hash (A1), so the note stays managed.
  - Put it in a new bucket (e.g. `keptEdited`) when incoming ≠ recorded; when incoming = recorded it is not in conflict with anything (no write).
  - Name it in the Notice count and the console list, with the one-line way out: "delete the note and Sync again".
- Unedited files keep updating exactly as today.

Why A:
1. **Consistency within Sync.** Every other arm where the user changed a file leaves it alone: removed upstream (`:257-258`) and the SC-706 changed Destination (`:231-233`). The same-root update arm is the only one that skips the hash check. B would add a third behaviour instead of removing the exception.
2. **The published promise.** The settings help (`SettingsTab.ts:582`), `docs/compendium-sync.md:55-57` ("upstream files you've edited, are left alone"), `getting-started.md:52-53` and the 7.0.0 CHANGELOG all already describe A. B would require walking all of them back.
3. **What a user expects.** An edit to a compendium note is an annotation ("added a note to a statblock", `docs/migrating-to-7.md:153-154`). It belongs where the user's links and embeds point. B silently moves it out of that place.
4. **No index pollution.** B's backup copies duplicate `scc:` codes in a vault-wide, last-wins index that `CompendiumIndex.getEntry` reads first, plus duplicate Obsidian basenames. Making B safe needs a cross-cutting index exclusion.
5. **The migration is not a precedent against A.** Its backup-then-overwrite was forced by a one-shot move: the files had to be adopted or they could never update (`CompendiumMigration.ts:677-689`). It stays as it is: adoption records the current bytes (`:713`), so its "the next sync replaces them" text stays accurate.
6. A is also less code, but that is not the reason.

Sub-decisions for Scott, if he picks A:
- (a) A1 (stay managed) or A2 (become the user's file, like SC-706). Recommend A1.
- (b) Whether "kept" also gets a durable per-file list (a report note, as the migration does) or the Notice plus console is enough. Today's skipped list is console-only.
- (c) Whether SC-706's edited-skip should also switch to A1 recording, for symmetry. That is out of SC-694 scope; a follow-up at most.
- (d) Whether migrated-and-flagged files should also be kept rather than replaced. Recommend no: that would leave them at the old, pre-7.0.0 text forever, which is the outcome `reconcile` exists to prevent, and they already have a backup.
