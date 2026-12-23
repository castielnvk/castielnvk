#!/bin/bash
# 25 dekabr anım Reel: təyyarə pəncərəsi. bash build.sh -> ../posts/04-25-dekabr-anim-reels.mp4
set -e
cd "$(dirname "$0")"
node text.js
CROP_A="crop=1215:2160:730:0"                   # pəncərənin sol hissəsi, qanaddakı loqo kadra düşmür
CROP_B="crop=1215:2160:iw*0.60-607:0"           # qanadın ucu və üfüq
ffmpeg -y -loglevel error \
  -ss 0.4 -t 3.8 -i clips/40101.mp4 \
  -ss 2.0 -t 11.2 -i clips/40102.mp4 \
  -loop 1 -t 14 -i layers/date.png -loop 1 -t 14 -i layers/route.png \
  -loop 1 -t 14 -i layers/msg.png  -loop 1 -t 14 -i layers/mark.png \
  -filter_complex "
  [0:v]$CROP_A,scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p[a];
  [1:v]$CROP_B,scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p,fade=out:st=6.6:d=1.4[b];
  [a][b]xfade=transition=fade:duration=1.0:offset=2.8[v0];
  [2:v]format=rgba,fade=in:st=4.4:d=1.2:alpha=1[t1];
  [3:v]format=rgba,fade=in:st=6.2:d=1.2:alpha=1[t2];
  [4:v]format=rgba,fade=in:st=10.8:d=1.2:alpha=1[t3];
  [5:v]format=rgba,fade=in:st=12.0:d=1.0:alpha=1[t4];
  [v0][t1]overlay=0:0:shortest=1[v1];[v1][t2]overlay=0:0[v2];[v2][t3]overlay=0:0[v3];[v3][t4]overlay=0:0,format=yuv420p[v]" \
  -map "[v]" -t 14 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart video-silent.mp4
python3 mix.py
I=$(ffmpeg -nostats -i mix.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | grep -o "I: *-\?[0-9.]*" | grep -o -- "-\?[0-9.]*$" | tail -1)
G=$(python3 -c "print(-14-($I))")
ffmpeg -y -loglevel error -i video-silent.mp4 -i mix.wav -filter_complex "[1:a]volume=${G}dB,alimiter=limit=0.79:attack=1:release=40:level=false[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart ../posts/04-25-dekabr-anim-reels.mp4
ffmpeg -y -loglevel error -ss 8.6 -i ../posts/04-25-dekabr-anim-reels.mp4 -frames:v 1 ../posts/04-25-dekabr-anim-reels-cover.png
echo done
