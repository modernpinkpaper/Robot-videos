#!/bin/bash
# Put a fresh voice track on videos that are already rendered (pictures stay the same).
# Use after a voice clip is fixed:  WEEK=2 DAYS="1 2 3" ./remux.sh
set -e
cd "$(dirname "$0")"
W=${WEEK:-2}
for D in ${DAYS:-1 2 3}; do
  python3 build.py --week $W --day $D | tail -1
  cmp -s work/timeline.js work/timeline_w${W}d$D.js || { echo "timing changed for day $D: render it again"; exit 1; }
  ffmpeg -v error -y -i out/hips_week${W}_day$D.mp4 -i work/voice.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out/tmp.mp4
  mv out/tmp.mp4 out/hips_week${W}_day$D.mp4; cp work/voice.wav work/voice_w${W}d$D.wav
  echo "week $W day $D: new voice on"
done
