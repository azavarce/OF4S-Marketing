#!/bin/bash
# fail-fast render queue: one 4K job at a time, gate after each (SKILL §21)
SP=$1; shift
for r in "$@"; do
  rm -f $SP/nr/$r/v*.mp4 $SP/nr/$r/w*.mp4
  python3 -I $SP/tools/sfdn_reel_builder.py $SP $r all > $SP/nr/${r}_build.log 2>&1 || { echo "BUILD_FAIL $r"; exit 1; }
  python3 -I $SP/tools/gate.py $SP $r > $SP/nr/${r}_gate.log 2>&1 || { echo "GATE_FAIL $r"; exit 1; }
  echo "DONE $r"
done
