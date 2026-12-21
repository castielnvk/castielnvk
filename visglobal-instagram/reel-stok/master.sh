#!/bin/sh
# Final audio master: static gain to -14 LUFS (keeps the effects' punch, unlike one-pass loudnorm), then a peak limiter.
cd "$(dirname "$0")"
I=$(ffmpeg -nostats -i mix.wav -af ebur128 -f null - 2>&1 | awk '/Integrated loudness/{f=1} f&&/I:/{print $2; exit}')
G=$(python3 -c "print(-14 - ($I))")
ffmpeg -v error -y -i video-silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy \
  -af "volume=${G}dB,alimiter=limit=0.79:attack=1:release=40:level=false" -ar 48000 -c:a aac -b:a 192k \
  -shortest -movflags +faststart ../posts/01-tanitim-reels-stok.mp4
echo "mix I=$I gain=$G"
