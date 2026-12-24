# SC-759 round 3: rebase (after the review; plus any fixes the ticket-owner lists in the message)

W=/home/scott/code/steelCompendium/worktrees/sc759-unified-perks-rewards-chapters. Rules, scratch folder and report conventions as in sc759-brief-r1.md sections 3-5.

1. `git -C W/steel-etl fetch origin`, rebase the branch onto origin/main (01c7be5 or later; state the sha). Main's new commits touch only input/heroes and docs/linking-guide.md: no Go conflict expected.
2. `git -C W fetch origin`, rebase onto origin/main (76e1d315 or later). CHANGELOG.md will probably conflict: keep BOTH bullets, ours and SC-756's, unchanged. The steel-etl pointer
   must end at the rebased steel-etl HEAD in the last commit that touches it, and no commit may move it back to an older main.
3. Verify: `git diff origin/main...HEAD` in steel-etl has the same content as before the rebase (compare patch-ids); in the superproject only ARCHITECTURE.md, CHANGELOG.md and the pointer differ.
4. Gates: go build / vet / test rc 0. `gen --all` on the rebased branch, and with a binary built from origin/main on the same source: en/books 0 differences; each unified format 2 gone, 5 added;
   only link targets of files that link to the moved chapters change; dead links in both linked formats 0; file_dpath/file_basename matches the path in every DSE file.
5. Restore generated dirt, clean `git status --short` everywhere. No push. No co-author trailer or AI attribution.

Report: sc759-impl-r3-report.md in the ledger dir. Final text: shas and measured numbers only.
