# SC-653 r1 — survey brief (orchestration:reviewer, READ-ONLY round)

## 1. Context loading

- Ledger (read first): `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/decisions.md`.
- Prior art, the effort that just landed and found this bug: `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc643-sync-empty-destination/`
  (read `decisions.md`, then only the parts of `sc643-r2-review-report.md` about the "Existing compendium folder found"
  window / trash; skim the rest only if needed).
- Worktree (READ-ONLY for this round): `/home/scott/code/steelCompendium/worktrees/sc653-existing-folder-trash`,
  plugin at `.../draw-steel-elements`, branch `sc653-existing-folder-trash`, head `7b9e82cf` (= dse develop). No rebase
  needed. Use `git -C <absolute path>` for every git command, never `cd X; git …`.
- **You never call the tracker (Linear)** — not to read history, not to post. Everything you need is in files.
- The main checkout's dse dirt (`demo-vault/Welcome.md` modified, untracked `compendium-manifest.json` /
  `demo-vault/*.md`) is Scott's live vault. Expected; do not touch, do not report.

## 2. The task — survey only, change NO source file

The bug (ticket text): with the Destination folder set to a folder of the user's own notes (e.g. `Notes`), in a vault
that has never synced, clicking Sync opens the "Existing compendium folder found" window, which calls the folder "most
likely a compendium downloaded by an older version". One click on **Move old compendium to trash** moves the whole
folder to the trash with no second confirmation. Under Obsidian's "Deleted files: Permanently delete" option those
notes are deleted for good.

Spec (ticket "Expected", verbatim):

> **Expected:** the window only offers to trash a folder that really looks like an old compendium, or it asks
> again before trashing. It never deletes notes permanently.

Answer these, each with file:line evidence:

1. **Every path in compendium code that can trash or delete a folder or file the user did not get from Sync**:
   `main.ts` first-sync branch → `LegacyCompendiumModal` → `trashFile`; the sync service; the migration service; the
   "Migrate compendium" command; anything else (`vault.delete`, `vault.trash`, `fileManager.trashFile`, `adapter.rmdir`,
   `adapter.remove`). For each: what guards it, what it can reach.
2. **What does an old compendium really look like?** Use git history of the plugin (`git -C … log -S`, older versions
   of the downloader / sync code, the release asset layout it unpacked, any marker file names, note frontmatter keys the
   data repo always writes, top-level folder names, the existing legacy-layout check). Propose a concrete detector for
   "really looks like an old compendium" and give its false positives / false negatives against: (a) a folder of user
   notes; (b) an old compendium with a few user notes added inside; (c) an old compendium the user edited; (d) an old
   compendium from each historical download layout you find; (e) an empty-ish folder with one stray file.
3. **Obsidian 1.14.4 trash semantics**, measured from the bundled app (the e2e cache
   `${XDG_CACHE_HOME:-~/.cache}/dse-e2e-obsidian`, app 1.14.4 — extract/grep its `app.js`; `grep` in agent shells is
   ugrep with `-I`, use `command grep -a` on bundles): `fileManager.trashFile` vs `vault.trash(file, system)` vs
   `vault.delete`. Which ones can delete permanently? What does `vault.trash(file, true)` do when the OS trash fails
   (Linux with no trash, mobile)? Does `vault.trash(file, false)` always go to the vault's `.trash`? Is there any
   public-API way to move a folder that can never be a permanent delete?
4. **What Sync does when the user picks "Keep everything" / continues into a non-empty user folder**: does it overwrite
   or delete user files whose names collide with compendium files? Does its manifest later treat user files as its own
   (and trash them on a later sync)? This decides what the window may safely offer instead of trashing.
5. **Options**, each with what the user sees, what it costs to build, and which tests/shots it moves: e.g. (A) detector
   gates the trash button (non-compendium folder → no trash option; offer Cancel / pick another folder / sync anyway if
   (4) shows that is safe); (B) a second confirmation before trash, naming the folder and file count; (C) always local
   `.trash` (never permanent); combinations. Say which you recommend and why. Flag anything that is a product decision
   Scott must make rather than an engineering call.
6. **Test surface**: every jest test, e2e spec, lifecycle scenario, visual-harness shot/fixture and doc
   (`draw-steel-elements/docs/compendium-sync.md`, CHANGELOG) that covers `LegacyCompendiumModal` or this branch; does
   any shot capture this modal (a change to its text/buttons would move freeze bytes)?

## 3. Safety (non-negotiable)

- **Never run a real Sync, move or trash against any vault but a throwaway test vault. Never click the trash button in
  a real vault.** This round needs no runtime at all; if you probe Obsidian behaviour, do it by reading the bundle, or in
  a throwaway scratch vault you created under your private scratch folder. No network calls to GitHub releases.
- Never `rm`, `rm -f`, `rm -rf` or `rmdir` anything in `/tmp` or the scratchpad, and no `rm` with a variable or glob
  target. Leave throwaway files in place.
- Never `pkill`/`killall` by pattern; kill only a PID whose cwd/command line is inside your own paths.
- Private scratch folder: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/be71a0a9-199f-4e14-967b-191935312b05/scratchpad/sc653-r1-survey/`
  (create it; uniquely named files only). Use the Write tool for scratch files, not heredocs.
- `devbox run -c <abs path> -- …` if you need node; never `cd` inside a compound command.

## 4. Report

Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc653-existing-folder-trash/sc653-r1-survey-report.md`.
It must open with a **≤10-line executive summary** (recommended option, the detector in one sentence, the trash
semantics finding, any product decision for Scott). Then one section per question above. Keep it under ~15 KB.
If the report-file write is blocked by your harness, return the report inline.

## 5. Return contract

Your final text goes to the ticket-owner, not a human: raw facts, no prose — verdict, the exec summary, and the path of
every artifact you produced. You cannot `SendMessage` me (a depth-2 agent cannot reach its parent; `to: "main"` reaches
the dispatcher, not me). If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question. If you ever do
send a message anyway, its first word must be `SC-653:`. Never key a wait-loop on a scratch filename; redirect long
output to a file rather than streaming it.
