#!/bin/bash
# After the voice clips are made: timeline + voice mix, then render in 4 parallel pieces and join with the voice.
set -e
cd "$(dirname "$0")"
python3 build.py
python3 assemble.py
TOTAL=$(python3 -c "import json;print(json.loads(open('work/timeline.js').read()[len('window.TL = '):-2])['total'])")
mkdir -p work/parts; rm -f work/parts/*.mp4
N=4
for i in $(seq 0 $((N-1))); do
  T0=$(python3 -c "print(round($TOTAL*$i/$N,3))"); T1=$(python3 -c "print(round($TOTAL*($i+1)/$N,3))")
  node render_mp4.js $T0 $T1 work/parts/p$i.mp4 30 > work/parts/p$i.log 2>&1 &
done
wait
for i in $(seq 0 $((N-1))); do echo "file 'p$i.mp4'"; done > work/parts/list.txt
ffmpeg -v error -y -f concat -safe 0 -i work/parts/list.txt -i work/voice.wav -c:v copy -c:a aac -b:a 160k -shortest hips_week2.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 hips_week2.mp4
