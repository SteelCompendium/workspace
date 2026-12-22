#!/bin/bash
# usage: gh254-r1b-probe.sh <new|old> <id> [K=V env knobs ...]
S=/tmp/claude-1000/s/064837149387/scratchpad/gh254-r1b-impl
WHICH="$1"; ID="$2"; shift 2
case "$WHICH" in
  new) TREE=$S/trees/p-new; BUNDLE=$S/trees/b-head ;;
  old) TREE=$S/trees/p-old; BUNDLE=$S/trees/b-base ;;
  old557) TREE=$S/trees/p-old557; BUNDLE=$S/trees/b-base ;;
  *) exit 9 ;;
esac
LOG=$S/logs/gh254-r1b-$ID.log
RC=$S/logs/gh254-r1b-$ID.rc
{ echo "probe: $WHICH tree, env: $*"; echo "uptime before: $(uptime)"; } > $LOG
for kv in "$@"; do export "$kv"; done
cd $TREE || exit 9
DSE_LIFECYCLE_BUNDLE=$BUNDLE node visual-harness/obsidian-lifecycle-probe.mjs --only=G-S61 >> $LOG 2>&1
rc=$?
{ echo "uptime after: $(uptime)"; } >> $LOG
echo "rc=$rc" > $RC
