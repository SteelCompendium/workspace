# SC-759 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc759-unified-perks-rewards-chapters (branch sc759-unified-perks-rewards-chapters)
Base: steel-etl 941f3e9, superproject f7d83074.

## Rulings
- Scott, via dispatcher, 2026-12-24: he is at work and can answer few design questions; the owner makes the call wherever the ticket and
  conventions allow. No comment-level rulings on the ticket.
- Ticket text (the spec): "A fix changes unified file paths, or needs a rule for what a shared path holds, so tools that read the unified folder may notice."

## Owner findings
- F1: worse than missing files. In today's unified data, every link to these two chapters means the Heroes book's (43 `scc.v1:mcdm.heroes.v1/chapter/{perks,rewards}`
  links in md-dse, 100 relative links in md-linked), and they open the Beastheart Perks or Summoner Rewards file.
- F2: the DSE plugin (draw-steel-elements/src/refs/SccResolver.ts) resolves a code by (1) path derivation without the book, no check of the file's own
  code, then (2) an index of frontmatter `scc`, then (3) the website. A file at chapter/perks.md captures all books' `chapter/perks` codes. With NO file there, step 2
  finds the right one. So released plugins resolve all five codes correctly only if chapter/perks.md and chapter/rewards.md do not exist.
- F3: the plugin's migrationMap.json targets 18 other `chapter/*.md` paths and neither of these two. Moving all chapters would break it.
- F4: nothing reads scc-to-path.json (LoadSCCMap has no caller). The site reads en/books only.

## Owner decisions
- D1: when two or more codes derive the same unified path, EVERY one of them moves into a folder named for its book, right before the file name:
  chapter/heroes/perks.md, chapter/beastheart/perks.md, chapter/{heroes,beastheart,summoner}/rewards.md. Nothing is left at the shared path. Folder names are those in en/books/<dir>.
  Same rule for all six unified formats, the md `_index`, relative links in the `*-linked` formats, and scc-to-path.json.
- D2: all other unified paths, en/books, the SCC API and the site stay byte-identical. SCC codes do not change.
- D3 (rejected): Heroes keeps the short path (released plugins open the Heroes chapter for the other books' codes, F2); all chapters by book (breaks F3);
  one merged file (one file cannot carry several codes).
- D4: if two codes still share a path after the rule, `gen` fails with both codes named. Never overwrite silently.
- D5: no v2 change, no plugin change on this ticket.

## Log
- 2026-12-24: ticket -> Awaiting, worktree created.
- 2026-12-24: implementer dispatched on sc759-brief-r1.md; review brief prepared.
- 2026-12-24: round 1 done: steel-etl 69a801a, superproject 080edc0d. Owner read the diff: matches D1-D4 (scc.Layout, scc.NewLayout). build/vet/test rc 0, 8 packages ok.
  Real output: en/books 0 differences, API timestamps only, site 0 differences, each unified format 2 gone / 5 added; dead links 0 before and after.
- F1 correction: 82 relative links in md-linked (not 100) plus 43 in md-dse-linked changed target.
- D6 (supersedes the round 1 gate "moved md-dse file is byte-identical to its en/books twin"): in the unified md-dse and md-dse-linked trees, `file_dpath` names the folder
  the file really sits in (chapter/heroes). The plugin's CompendiumMigration.namesItsOwnPath reads file_dpath + file_basename as the note's own path. en/books keeps `chapter`.
- Follow-up rulings on the round 1 report:
  - file_dpath -> folded in (D6).
  - user-edited chapter/perks.md survives a sync and keeps capturing the codes -> dropped: that is the plugin's keep-edited-notes rule, only affects a user who edited that very note.
  - gen without --all writes unmoved paths in scc-to-path.json -> dropped: no reader, documented in ARCHITECTURE.md.
  - scc-specification.md section 6.3 -> folded in: one sentence if the text is now untrue, else leave.
- 2026-12-24: fix round 2 sent to the implementer (D6).
- 2026-12-24: round 2 done: steel-etl c0fe894, superproject 42c503b0. file_dpath matches the real folder in all 3,109 files of both DSE formats. Reviewer dispatched on sc759-brief-review.md (D1-D6).
- 2026-12-24: dispatcher: SC-756 landed, steel-etl main 941f3e9..01c7be5 (Heroes link edits, docs/linking-guide.md; workspace CHANGELOG.md, docs/scc-log.md), workspace main past
  33736aef. Rebase onto steel-etl 01c7be5 and current workspace main before land-ready. Supersedes the Base line at the top. Held until the reviewer is done in the worktree.
- 2026-12-24: independent review PASS (HIGH 0, MEDIUM 0, LOW 2, INFO 5), inline (its harness blocks report files). F2 proved with the real SccResolver: before, 2 of 5 codes open their own
  book's chapter; after, 5 of 5, and all 3,109 codes resolve to their own file. Synced vault: 5 created, 2 trashed, 0 conflicts. 16 of 16 mutations caught.
- Review rulings:
  - LOW-1 (a book without output.dir inherits the primary's folder name) -> fold into round 3: `dirs[b.Book] = b.Output.Dir` plus a test, so gen fails as ARCHITECTURE.md says.
  - LOW-2 (plugin comment and .repo-docs state the old rule) -> GitHub issue on draw-steel-elements, out of scope here (D5).
  - INFO-1 malformed codes, INFO-4 search lists same-named chapters -> dropped: no real code affected; search tells them apart by source.
  - INFO-2 layout check also runs with the aggregate off -> dropped: loud, and no such config exists.
  - INFO-3 hand-written wikilinks to chapter/perks or chapter/rewards break after a sync -> accepted cost of D1; say so on the ticket.
- 2026-12-24: LOW-2 filed as draw-steel-elements #357 (also the two unmapped migration notes, same regeneration as #354). Round 3 (LOW-1 fix + rebase) running.
- 2026-12-24: round 3 done: steel-etl 9d8e18d on 01c7be5, superproject 4c9cbd58 on 76e1d315. Gates and data comparison repeated on the new base, same result. Scoped re-review of the delta sent to the reviewer.
- 2026-12-24: scoped re-review PASS, no findings. LOW-2 is covered by #357. Land-ready comment posted; reported to dispatcher.
