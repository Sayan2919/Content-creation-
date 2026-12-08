#!/usr/bin/env bash
# Make one Reel: ./make_reel.sh <name>   (uses scenes/<name>.py, writes ../content/reels/<name>/video.mp4)
set -euo pipefail
cd "$(dirname "$0")"
NAME="$1"; WORK="work/$NAME"; OUT="../content/reels/$NAME"
mkdir -p "$OUT"
python3 build_audio.py "scenes/$NAME.py" "$WORK"
node render.js "$WORK"
D=$(python3 -c "import json;print(json.load(open('$WORK/meta.json'))['D'])")
ffmpeg -y -loglevel error -framerate 30 -i "$WORK/frames/f%04d.jpg" -i "$WORK/voice.wav" \
  -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -c:a aac -b:a 160k -ar 44100 -ac 2 \
  -af "loudnorm=I=-14:TP=-1.5" -t "$D" -movflags +faststart "$OUT/video.mp4"
echo "Done: $OUT/video.mp4"
