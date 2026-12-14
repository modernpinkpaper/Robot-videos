#!/bin/bash
# Make every voice clip for all 4 weeks (Week 2 first), check the short ones, remake bad ones (up to 4 rounds).
cd "$(dirname "$0")"
export CHATTERBOX_PY=/home/user/Robot-videos/voices/cbenv/bin/python WEEKS=2,1,3,4
for round in 1 2 3 4; do
  python3 synth.py >> work/synth.log 2>&1
  out=$($CHATTERBOX_PY check_voice.py 2>/dev/null | tee -a work/check.log | tail -1)
  echo "round $round: $out"
  [ "$out" = "bad 0" ] && break
  $CHATTERBOX_PY count_cut.py >> work/cut.log 2>&1   # backup: record short words inside a count, cut them out
done
ls work/voice | wc -l
