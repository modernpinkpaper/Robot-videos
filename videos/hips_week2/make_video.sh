#!/bin/bash
# After the voice clips are made. One video per day:  WEEK=2 DAYS="1 2 3" ./make_video.sh
# For each day: timeline + voice mix, render in 4 parallel pieces, join with the voice -> out/hips_week{W}_day{D}.mp4
set -e
cd "$(dirname "$0")"
python3 assemble.py; mkdir -p out
W=${WEEK:-2}
for D in ${DAYS:-1 2 3}; do
  python3 build.py --week $W --day $D | tail -1
  TOTAL=$(python3 -c "import json;print(json.loads(open('work/timeline.js').read()[len('window.TL = '):-2])['total'])")
  mkdir -p work/parts; rm -f work/parts/*.mp4
  N=4
  for i in $(seq 0 $((N-1))); do
    T0=$(python3 -c "print(round($TOTAL*$i/$N,3))"); T1=$(python3 -c "print(round($TOTAL*($i+1)/$N,3))")
    node render_mp4.js $T0 $T1 work/parts/p$i.mp4 30 > work/parts/p$i.log 2>&1 &
  done
  wait
  for i in $(seq 0 $((N-1))); do echo "file 'p$i.mp4'"; done > work/parts/list.txt
  ffmpeg -v error -y -f concat -safe 0 -i work/parts/list.txt -i work/voice.wav -c:v copy -c:a aac -b:a 160k -shortest out/hips_week${W}_day$D.mp4
  cp work/timeline.js work/timeline_w${W}d$D.js; cp work/voice.wav work/voice_w${W}d$D.wav
  echo "week $W day $D: $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/hips_week${W}_day$D.mp4) s"
done
