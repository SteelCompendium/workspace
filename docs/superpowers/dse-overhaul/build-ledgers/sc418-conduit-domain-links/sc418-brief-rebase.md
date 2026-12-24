# SC-418 rebase brief

W = /home/scott/code/steelCompendium/worktrees/sc418-conduit-domain-links. LEDGER = the folder this file is in. Read
LEDGER/decisions.md first. The footguns, commit rules and v2 restore commands of LEDGER/sc418-brief-r1.md still apply.

1. steel-etl: `git -C W/steel-etl fetch origin`, then rebase the branch onto 6ffde40 (SC-751). It touches no file this
   branch touches, so no conflicts are expected. If origin/main is past 6ffde40, rebase onto that and say so. Show
   `git range-diff` old vs new: every commit must be "=".
2. Superproject: rebase the branch onto its origin/main (effaf52a or later). CHANGELOG.md may conflict: keep both bullets. The
   branch's commits touch only AGENTS.md, CHANGELOG.md, docs/scc-log.md and docs/scc-reference.md, and carry no submodule
   pointer change. Any submodule checkout in W that is behind its new pin (`git -C W submodule status`) moves to the pin, so
   the landing cannot revert it; steel-etl stays on the branch.
3. Gates: go build, go vet, gofmt -l on touched files, go test ./... (8 packages ok), gen --all and the site build with
   `--config ../v2/site.yaml`, 0 WARN lines each.
4. Output diff: build once from plain 6ffde40 (a separate `git worktree` or clone under your scratch folder, removed with
   its literal path afterwards) and once from the branch, and diff the two. Expected: the same kinds of change as the round
   1 report lists plus the line 6306 link, and nothing from SC-751. Registry 3,109, heroes 1,975, twelve codes added, none
   removed. The order of same-named entries in `_index` files is known noise (SC-758).
5. Leave steel-etl, v2 and steelCompendium.github.io clean. Do not push, do not bump pointers. No attribution trailers.

Append an addendum to LEDGER/sc418-impl-r1-report.md. Return raw facts: new shas, bases, range-diff, gate numbers, output
diff summary, evidence paths.
