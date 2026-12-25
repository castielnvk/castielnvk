#!/bin/sh
cd "$(dirname "$0")"
I=$(ffmpeg -nostats -i mix.wav -af ebur128 -f null - 2>&1 | awk '/Integrated loudness/{f=1} f&&/I:/{print $2; exit}')
G=$(python3 -c "print(-14 - ($I))")
ffmpeg -v error -y -i video-silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy \
  -af "volume=${G}dB,alimiter=limit=0.79:attack=1:release=40:level=false" -ar 48000 -c:a aac -b:a 256k \
  -shortest -movflags +faststart ../posts/07-hemreylik-yeni-il-reels.mp4
ffmpeg -v error -y -ss 12.6 -i ../posts/07-hemreylik-yeni-il-reels.mp4 -frames:v 1 ../posts/07-hemreylik-yeni-il-reels-cover.png
echo "mix I=$I gain=$G"
