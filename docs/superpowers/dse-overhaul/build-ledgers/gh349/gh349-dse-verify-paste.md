# dse-verify paste for #349

Six exact replacements, all in `.claude/skills/dse-verify/SKILL.md`. Each old text occurs exactly once in the file as it stands now. Replace only the quoted text; the rest of the line stays.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `53d5ae53` (
````

New:

````text
**CURRENT — dse develop @ `ee569d82` (2026-12-26; GitHub #349 on `53d5ae53`; `npm run shots` compares its copy of Obsidian's button CSS with the pinned Obsidian, not the newest installed one; harness, tests, docs and comments only, no plugin code; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16467 passed / 1 skipped** (353 suites passed + 1 skipped) with the shots cache (+16, `test/unit/build/obsidianHostPin.test.ts`); expect 16466 / 2 in a fresh worktree · e2e **`OBSIDIAN-E2E done: 1050/1057 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`** (no new scenario) · lifecycle **66/66** (21 · 16 · 9 · 4 · 7 · 4 · 5; no new scenario) · shots **656**, `shots strict: OK` with the ORDINARY HOME and 1.16.2 installed (the private HOME is no longer needed) · freeze **320/320** · parity **0 / 0 / 24** · `main.js` sha256 `64c6bf872fe569f921d5c3bd0bb38476a16b77643634c88ad75a91a8e7a057c7`, `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (both unchanged). Every gate ran once on this commit, no reruns. shots, lifecycle and e2e now share one cache-folder function, `obsidianCacheDir()` in `obsidian-host-pin.mjs`, where an empty `OBSIDIAN_CACHE` or `XDG_CACHE_HOME` counts as unset. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh349/`.

**PREVIOUS — dse develop @ `53d5ae53` (
````

## 2. Battery table, row 5: when the host-copy pin prints PARTIAL

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
the host-copy pin printing `PARTIAL` (no `~/.config/obsidian/obsidian-<x.y.z>.asar` at 1.15.0 or newer; CI fetches the lifecycle-pinned 1.15.1 asar into that place)
````

New:

````text
the host-copy pin printing `PARTIAL` (no readable app asar of the pinned Obsidian, 1.15.1, in `~/.config/obsidian/` or the `npm run e2e` / `npm run obsidian-lifecycle` cache, since GitHub #349; CI fetches it into the first place)
````

## 3. Host-copy pin bullet: what it compares with

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
against the newest
  installed Obsidian asar (`~/.config/obsidian/obsidian-*.asar`; the `/opt` installer copy
  is years stale and deliberately never used as a comparison source).
````

New:

````text
against the
  **pinned** Obsidian, `LIFECYCLE_OBSIDIAN.app` in `obsidian-lifecycle.pin.mjs` (1.15.1), since GitHub #349; before that it was the newest
  installed one. It reads `~/.config/obsidian/obsidian-<pin>.asar`, then `obsidian-app/obsidian-<pin>.asar` in the e2e and lifecycle cache
  (`$OBSIDIAN_CACHE`, default `~/.cache/dse-e2e-obsidian`), and downloads nothing.
````

## 4. Host-copy pin bullet: PARTIAL, the notice and the remedy

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
On a machine with no asar at/above the pinned
  version (currently **1.15.0, SC-497**; a machine whose newest asar is 1.14.x): **`host-copy pin PARTIAL` — expected, not a failure**; the in-repo
  sheet-vs-model fence check still runs unconditionally, and the pin never compares
  against an asar older than the pinned version. Real failures print
  `HOST COPY DRIFTED` / `IN-REPO HOST-MODEL CHECK FAILED` with a drift-kind-specific
  remedy — follow the printed remedy (an Obsidian self-update means re-extract and update
  `PINNED_OBSIDIAN` + both copies; a sheet-listing drift means fix the comment/model, NOT
  re-extract).
````

New:

````text
With no readable
  copy in either place: **`host-copy pin PARTIAL`, expected, not a failure** (a failure under strict); it prints the fetch command. The in-repo
  sheet-vs-model fence check still runs unconditionally. **`OBSIDIAN HOST COPY NOTICE` is expected on Scott's machine and leaves rc 0:** a newer
  installed Obsidian that differs from the copy is only reported (1.16.2 adds one declaration, `-webkit-user-select: none`, to the base `button`
  rule). Real failures print `HOST COPY DRIFTED` / `IN-REPO HOST-MODEL CHECK FAILED` with a drift-kind-specific remedy; follow the printed
  remedy. `HOST COPY DRIFTED` now means the copy was edited or the pin was bumped, never an Obsidian self-update: on a bump re-extract from
  the pinned asar and update `PINNED_OBSIDIAN` + both copies. A sheet-listing drift means fix the comment/model, NOT re-extract.
 
````

## 5. Which Obsidian each gate uses: the host-copy sentences

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
Shots' host-copy model is checked against the
  NEWEST installed asar (floor `PINNED_OBSIDIAN`, 1.15.0): on Scott's machine that is his self-updated 1.16.1; **in CI it is the pinned
  1.15.1 asar the `shots-freeze` job places in `~/.config/obsidian/`**. An Obsidian self-update therefore moves shots' host-copy check
  and `--obsidian=installed` lifecycle runs on his machine, but not the default lifecycle, e2e, the app.css sweeps, or CI.
````

New:

````text
Shots' host-copy model is checked against the
  lifecycle pin's app version, **1.15.1**, on every machine and in CI (GitHub #349); the `shots-freeze` job places that asar in
  `~/.config/obsidian/`. An Obsidian self-update therefore moves only `--obsidian=installed` lifecycle runs on his machine (and can add an
  `OBSIDIAN HOST COPY NOTICE` to shots), not the default lifecycle, e2e, any shots result, or CI.
````

## 6. Strict shots on Scott's machine: the private-HOME workaround is no longer needed

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
- **Strict shots on Scott's machine (2026-12-22, #332):** the installed Obsidian updated itself to 1.16.2, and
  `DSE_SHOTS_STRICT=1 npm run shots` now exits 1 on `HOST COPY DRIFTED`. #332 ran it with a private HOME that holds the
  1.15.1 asar: copy `~/.config/obsidian/obsidian-1.15.1.asar` into `<scratch>/.config/obsidian/`, then
  `HOME=<scratch> PLAYWRIGHT_BROWSERS_PATH=/home/scott/.cache/ms-playwright DSE_SHOTS_STRICT=1 npm run shots`.
````

New:

````text
- **Strict shots on Scott's machine:** `DSE_SHOTS_STRICT=1 npm run shots` works with the ordinary HOME since `ee569d82` (GitHub #349), whatever
  Obsidian is installed. On an older commit with 1.16.2 installed it exits 1 on `HOST COPY DRIFTED`: copy `~/.config/obsidian/obsidian-1.15.1.asar`
  into `<scratch>/.config/obsidian/`, then
  `HOME=<scratch> PLAYWRIGHT_BROWSERS_PATH=/home/scott/.cache/ms-playwright DSE_SHOTS_STRICT=1 npm run shots`.
````
