#!/usr/bin/env bash
set -euo pipefail
AUDIO=${1:?"path to interview.wav"}
IMAGE=${2:?"path to bg image"}
OUT=${3:?"output mp4 path"}

# If running on Windows PowerShell without bash, copy this ffmpeg line:
# ffmpeg -loop 1 -i assets/bg.jpg -i output/interview.wav -c:v libx264 -tune stillimage -c:a aac -b:a 192k -pix_fmt yuv420p -shortest -vf "scale=1920:1080" output/interview.mp4

ffmpeg -loop 1 -i "$IMAGE" -i "$AUDIO" -c:v libx264 -tune stillimage -c:a aac -b:a 192k \
  -pix_fmt yuv420p -shortest -vf "scale=1920:1080" "$OUT"
