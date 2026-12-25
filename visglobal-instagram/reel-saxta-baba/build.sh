#!/bin/bash
set -e; cd "$(dirname "$0")"; [ "$SES" ] || node render.js; python3 mix.py   # SES=1: yalnız səsi yenilə
I=$(ffmpeg -nostats -i mix.wav -af ebur128 -f null - 2>&1 | awk '/Integrated/{f=1} f&&/I:/{print $2; exit}')
ffmpeg -v error -y -i video-silent.mp4 -i mix.wav -c:v copy -af "volume=$(python3 -c "print(-14-($I))")dB,alimiter=limit=0.79:attack=1:release=60:level=false" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart "${1:-../posts/08-saxta-baba-1-2-qaralama.mp4}"
