#!/bin/sh
# text.mov + base.mp4 -> video; mix.wav -> -14 LUFS
cd "$(dirname "$0")"
ffmpeg -v error -y -i base.mp4 -i text.mov -filter_complex "[0:v][1:v]overlay=0:0:format=auto,fade=in:st=0:d=0.5,fade=out:st=14.3:d=0.7,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -preset slow -crf 17 -maxrate 20M -bufsize 40M video-silent.mp4
I=$(ffmpeg -nostats -i mix.wav -af ebur128 -f null - 2>&1 | awk '/Integrated loudness/{f=1} f&&/I:/{print $2; exit}')
G=$(python3 -c "print(-14 - ($I))")
ffmpeg -v error -y -i video-silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy \
  -af "volume=${G}dB,alimiter=limit=0.79:attack=1:release=40:level=false" -ar 48000 -c:a aac -b:a 256k \
  -shortest -movflags +faststart ../posts/07-hemreylik-yeni-il-reels.mp4
ffmpeg -v error -y -ss 11.0 -i ../posts/07-hemreylik-yeni-il-reels.mp4 -frames:v 1 ../posts/07-hemreylik-yeni-il-reels-cover.png
echo "mix I=$I gain=$G"
