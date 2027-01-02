#!/bin/sh
# Cuts the card films, both languages, into public/video. Usage: FOOTAGE=dir PY=python3 scripts/films/build.sh [film ...]
# Python 3.12 with numpy, opencv-python and skia-python; ffmpeg. FOOTAGE is the folder the capture scripts were run in.
# One contact sheet instead of a film: FOOTAGE=dir python3 render.py sheet <film> <cs|en> 12 /abs/out.png
cd "$(dirname "$0")" || exit 1
OUT=$(cd ../../public/video && pwd); PY=${PY:-python3}; FOOTAGE=${FOOTAGE:?the folder with shots/ and seq/}; export PY OUT FOOTAGE
[ $# -gt 0 ] || set -- $("$PY" -c 'from films import F; print(*F)')
for f in "$@"; do for l in cs en; do echo "$f $l"; done; done | xargs -P 5 -L 1 sh -c '"$PY" render.py "$1" "$2" "$OUT/$1-$2.mp4" $([ "$1" = kick-clips ] && echo 30 || echo 25) || echo "FAILED $1 $2"' _
