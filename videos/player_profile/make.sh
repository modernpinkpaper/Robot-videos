#!/bin/bash
# Render all frames in 4 parallel parts, then join them with the audio.  Run from the repo root:  videos/player_profile/make.sh
set -e; cd "$(dirname "$0")"; ROOT=../..
TOTAL=$(python3 -c "import json;print(json.load(open('work/timeline.json'))['total'])"); N=$(python3 -c "print(int($TOTAL*24))")
mkdir -p work/frames; (cd $ROOT && (python3 -m http.server 8766 >/dev/null 2>&1 &) ; sleep 1)
P=4; STEP=$(( (N + P - 1) / P ))
for i in $(seq 0 $((P-1))); do node render.js work/frames $((i*STEP)) $(( (i+1)*STEP < N ? (i+1)*STEP : N )) & done; wait
ffmpeg -v error -y -framerate 24 -i work/frames/f_%04d.jpg -i work/audio.wav -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart player_profile.mp4
echo done: player_profile.mp4
