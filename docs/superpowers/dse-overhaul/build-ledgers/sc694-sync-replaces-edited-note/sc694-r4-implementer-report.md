# SC-694 r4 implementer report

## Executive summary
- STATUS: DONE. dse head `614ae1b7` (5 commits on 17187e4c, all trailer-free). Superproject `7c04393a` (CHANGELOG only; submodule pointer left UNSTAGED for wt-finish).
- O4: summary says "1 kept (you edited it)" for one note. O5: a name repeated within the kept list shows `parent/name` (new jest test). O6: SYNC-S04 syncs v2 a second time before deleting (kept Notice again, bytes unchanged). O7/O1: `docs/compendium-sync.md` names the kept Notice, the delete-and-Sync-again way out, and that any byte change (CRLF, trailing newline) counts as an edit. Changelogs mention the singular wording.
- Found while testing: the kept-note order (Notice names and console list) was not stable, because Phase 1 settles files in parallel (the r2 ">5" test passed by luck). Both are now sorted by path.
- O2: trailers stripped from all branch commits; trees identical old->new (5/5); `%(trailers)` empty on every dse and superproject branch commit.
- Gates: tsc 0, lint 0, jest 15030 passed / 2 skipped / 0 failed (15029 + 1), e2e full 938/957 ok, 0 failed, 19 known-bug, 540/540; sync element 93/103 ok, 10 known-bug; styles.css sha 50436d6b...37e98 unchanged. Lifecycle not re-run (as instructed).

## Commits (dse, on 17187e4c)
27f1b40a fix: Sync keeps a compendium note the user edited (was a928eb2c)
85e91cf7 test: e2e SYNC-S04, SYNC-K03 plain (was cbffa6d1)
68db1114 docs: changelog, migrating-to-7 (was 50c183a3)
47391f99 fix: "you edited it", parent/name, e2e second Sync, docs/compendium-sync.md (was 8a1affc5)
614ae1b7 fix: sort the kept list by path (was 81dce6e2)
Old -> new trees (identical, `diff` of `git log --format=%T` lists empty): b8280f20.., 5195b090.., 460e91a6.., 9d538a01.., 5e92f615.. (first 8 hex).
Superproject: 7c04393a on ddda07ec. The old cf86c31a (with pointer bump and trailers) is gone from the branch.

## Drive-by fixes:
- Sorted the kept list by path in `showSummary` (unstable order; same file, obviously correct, no baseline moved).

## Follow-ups:
- none new (SC-710 owns the reconcile issue; untouched).

## Artifacts
Logs in /tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc694-r4-impl/: gates1-exits.log, jest-full-r4.out, tsc-r4.log, lint-r4.log, e2e-sync-r4.out, e2e-full-r4.out, old-trees.txt, new-trees.txt.
