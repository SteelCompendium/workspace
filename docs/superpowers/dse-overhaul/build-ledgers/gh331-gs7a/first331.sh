O=/tmp/claude-1000/s/064837149387/scratchpad/gh331-owner
X=/home/scott/code/steelCompendium/worktrees/gh331-gs7a/draw-steel-elements
until grep -q ALLDONE "$O/g3/rc.txt"; do sleep 10; done
cd "$X" || exit 9
git show origin/develop:visual-harness/obsidian-lifecycle.mjs > "$O/first/base.mjs"
python3 "$O/../gh331-r2/mkinject.py" "$O/first/base.mjs" visual-harness/obsidian-lifecycle.gh331old.mjs || exit 8
python3 "$O/../gh331-r2/mkinject.py" visual-harness/obsidian-lifecycle.mjs visual-harness/obsidian-lifecycle.gh331fix.mjs || exit 8
go() { # harness scenario hold n
 for i in $(seq 1 $4); do
  L="$O/first/$1-$2-$3-$i.log"
  GH331_STOP_GPU_MS=$3 timeout 600 node visual-harness/obsidian-lifecycle.gh331$1.mjs --only=$2 > "$L" 2>&1
  echo "$1 $2 hold=$3 #$i rc=$? $(grep -oE "$2 (ok|FAIL: .{0,230})" "$L" | head -1)" >> "$O/first/summary.txt"
 done; }
for h in old fix; do for s in G-S115 G-S83 G-S59; do go $h $s 7000 3; done; go $h G-S115 15000 2; done
rm visual-harness/obsidian-lifecycle.gh331old.mjs visual-harness/obsidian-lifecycle.gh331fix.mjs
git status --short >> "$O/first/summary.txt"
echo ALLDONE >> "$O/first/summary.txt"
