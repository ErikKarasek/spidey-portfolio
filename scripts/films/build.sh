#!/bin/sh
# All films in both languages into public/video. Usage: PY=path/to/python scripts/films/build.sh [film ...]
# Python 3.12 with numpy, scipy, skia-python, uharfbuzz; ffmpeg; the cinetic-studio skill for the final mix.
cd "$(dirname "$0")" || exit 1
PY=${PY:-python3}; export PY TMP_FILMS=${TMPDIR:-/tmp}/films OUT=../../public/video; mkdir -p "$TMP_FILMS"
[ $# -gt 0 ] || set -- wisp-link automation job-tracker wisp-studio kick-clips rust-sql-engine tiny-lm lol-stats monster-watch github-reels subscription-tracker nexus-grind-mobile
for f in "$@"; do for l in cs en; do echo "$f $l"; done; done | xargs -P 5 -L 1 sh -c '
  p="$TMP_FILMS/$1-$2.mp4"; "$PY" render.py "$1" "$2" "$p" && "$PY" sound.py "$1" "$p" "$TMP_FILMS/$1-$2-mix.mp4" &&
  ffmpeg -y -loglevel error -i "$TMP_FILMS/$1-$2-mix.mp4" -c copy -movflags +faststart "$OUT/$1-$2.mp4" || echo "FAILED $1 $2"' _
