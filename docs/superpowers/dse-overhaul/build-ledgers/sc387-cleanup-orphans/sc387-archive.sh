#!/usr/bin/env bash
# SC-387 step 2: archive every branch tip + HEAD of the six finished envs into the MAIN
# checkout's repos under refs/archive/sc387/<env>/..., so `wt-rm` (which deletes the per-env
# submodule git dirs) cannot lose a commit. Read-only toward the envs; writes only refs under
# refs/archive/sc387/ in the main checkout's repos (no working-tree change, no branch change).
# Run with plain bash (git is on the system PATH; no devbox). Last line is ARCHIVE OK / ARCHIVE FAIL.
set -u
M=/home/scott/code/steelCompendium/workspace
W=/home/scott/code/steelCompendium/worktrees
SUBS="compendium data-gen data-sdk-npm draw-steel-elements statblock-adapter-gl-pages steelCompendium.github.io steel-etl v2"
ENVS="sc191-montage-design sc-201 sc201-finish sc201-project-cards sc-277 sc-300"
fail=0

for e in $ENVS; do
  # Superproject: the env branch lives in the main repo already (shared object store).
  if git -C "$M" update-ref "refs/archive/sc387/$e/super" "refs/heads/$e"; then
    echo "super  $e -> $(git -C "$M" rev-parse --short=8 "refs/archive/sc387/$e/super")"
  else
    echo "FAIL super $e"; fail=1
  fi
  for s in $SUBS; do
    [ -e "$W/$e/$s/.git" ] || continue          # submodule not initialised in this env
    if ! git -C "$M/$s" fetch --no-tags --quiet "$W/$e/$s" \
         "+refs/heads/*:refs/archive/sc387/$e/*" "+HEAD:refs/archive/sc387/$e/HEAD"; then
      echo "FAIL fetch $e/$s"; fail=1; continue
    fi
    # Verify every head + HEAD of the env clone now resolves in the main repo.
    for sha in $(git -C "$W/$e/$s" for-each-ref --format='%(objectname)' refs/heads) $(git -C "$W/$e/$s" rev-parse HEAD); do
      if git -C "$M/$s" cat-file -e "$sha^{commit}" 2>/dev/null; then :; else echo "FAIL missing $e/$s $sha"; fail=1; fi
    done
    echo "sub    $e/$s HEAD $(git -C "$W/$e/$s" rev-parse --short=8 HEAD) archived ($(git -C "$M/$s" for-each-ref refs/archive/sc387/$e | wc -l) refs)"
  done
done

if [ "$fail" -eq 0 ]; then echo "ARCHIVE OK"; else echo "ARCHIVE FAIL"; exit 1; fi
