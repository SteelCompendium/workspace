#!/bin/bash
# Builds, in the scratch folder: b-base (5eca7d82 bundle), b-head (worktree HEAD bundle), p-new (HEAD tree + probe patch), p-old (5eca7d82 tree + probe patch).
S=/tmp/claude-1000/s/064837149387/scratchpad/gh254-r1b-impl
W=/home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements
LEDGER=/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61
exec > $S/logs/gh254-r1b-mk.log 2>&1
set -x
mkdir -p $S/trees $S/logs
for spec in "base 5eca7d82" "head HEAD"; do
  set -- $spec
  d=$S/trees/b-$1
  mkdir -p $d
  git -C $W archive $2 | tar -x -C $d
  ln -sfn $W/node_modules $d/node_modules
  (cd $d && node esbuild.config.mjs production) || { echo "rc=1" > $S/logs/gh254-r1b-mk.rc; exit 1; }
done
for spec in "new HEAD" "old 5eca7d82"; do
  set -- $spec
  d=$S/trees/p-$1
  mkdir -p $d
  git -C $W archive $2 | tar -x -C $d
  ln -sfn $W/node_modules $d/node_modules
  python3 -I $LEDGER/gh254-tool-probe-patch.py $d/visual-harness/obsidian-lifecycle.mjs $d/visual-harness/obsidian-lifecycle-probe.mjs || { echo "rc=2" > $S/logs/gh254-r1b-mk.rc; exit 2; }
  (cd $d && node --check visual-harness/obsidian-lifecycle-probe.mjs) || { echo "rc=3" > $S/logs/gh254-r1b-mk.rc; exit 3; }
done
sha256sum $S/trees/b-base/main.js $S/trees/b-head/main.js $S/trees/b-base/styles.css $S/trees/b-head/styles.css $S/trees/b-base/manifest.json $S/trees/b-head/manifest.json
echo "rc=0" > $S/logs/gh254-r1b-mk.rc
