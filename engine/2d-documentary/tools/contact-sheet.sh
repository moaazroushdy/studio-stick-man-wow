#!/usr/bin/env bash
# One frame every half second, tiled 4 wide, with the time burnt in.
# The spec's QA starts by looking at a sheet, not by trusting the render.
set -euo pipefail
IN="${1:?usage: contact-sheet.sh in.mp4 out.jpg [interval]}"
OUT="${2:?usage: contact-sheet.sh in.mp4 out.jpg [interval]}"
STEP="${3:-0.5}"
ffmpeg -y -loglevel error -i "$IN" \
  -vf "fps=1/${STEP},scale=480:-1,drawtext=text='%{pts\\:hms}':x=8:y=8:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,tile=4x3" \
  -frames:v 1 "$OUT"
echo "$OUT"
