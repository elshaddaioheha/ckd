#!/bin/sh
# Renders the film end to end. Needs node + playwright, python3 + numpy, ffmpeg.
set -e; cd "$(dirname "$0")"; OUT="${OUT:-$PWD/out}"; export OUT
[ -n "$SKIP_VIDEO" ] || node render.js
python3 sound.py "$OUT"
ffmpeg -y -loglevel error -i "$OUT/video.mp4" -i "$OUT/sound.wav" -map 0:v -map 1:a -c:v copy \
  -af "volume=4.5dB,alimiter=limit=0.7:level=0:attack=2:release=60" -ar 48000 -c:a aac -b:a 256k -movflags +faststart -t 32 oheha-film.mp4
