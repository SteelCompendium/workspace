#!/usr/bin/env bash
# SC-387 step 5: delete the main checkout's stale LOCAL dse branches that are already on
# origin/develop. Keeps develop and main, and any branch whose name matches an env still on
# disk under ../worktrees/ (deferred and live tickets keep theirs). Uses `git branch -d`,
# which itself refuses any branch not merged. Records every name + sha first.
# Usage: bash sc387-prune-local-branches.sh        -> dry run (prints the list)
#        bash sc387-prune-local-branches.sh --go   -> deletes
# Last line is PRUNE OK / PRUNE FAIL / DRY RUN.
set -u
D=/home/scott/code/steelCompendium/workspace/draw-steel-elements
W=/home/scott/code/steelCompendium/worktrees
REC=/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc387-cleanup-orphans/sc387-deleted-local-branches.txt

keep=" develop main "
for d in "$W"/*/; do keep="$keep$(basename "$d") "; done

cands=""
for b in $(git -C "$D" for-each-ref --format='%(refname:short)' --merged origin/develop refs/heads); do
  case "$keep" in *" $b "*) continue ;; esac
  cands="$cands $b"
done

echo "candidates: $(echo $cands | wc -w)"
for b in $cands; do echo "  $(git -C "$D" rev-parse "$b") $b"; done
echo "unmerged (never deleted): $(git -C "$D" for-each-ref --format='%(refname:short)' --no-merged origin/develop refs/heads | tr '\n' ' ')"

if [ "${1:-}" != "--go" ]; then echo "DRY RUN"; exit 0; fi

for b in $cands; do echo "$(git -C "$D" rev-parse "$b") $b"; done > "$REC"
fail=0
for b in $cands; do git -C "$D" branch -d "$b" >/dev/null || { echo "FAIL $b"; fail=1; }; done
echo "recorded: $REC ($(wc -l < "$REC") lines); remaining local branches: $(git -C "$D" for-each-ref refs/heads | wc -l)"
if [ "$fail" -eq 0 ]; then echo "PRUNE OK"; else echo "PRUNE FAIL"; exit 1; fi
