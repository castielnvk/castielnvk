#!/bin/bash
# 25 dekabr anım Reel: uçuş tablosu (kədərli). bash build.sh -> ../posts/04-25-dekabr-anim-reels.mp4
# Arxa fon: Mixkit 40102 (qürubda təyyarə qanadı, 4K), güclü bulanıq və qaraldılmış.
set -e
cd "$(dirname "$0")"
node render.js
node render.js --cover
ffmpeg -y -loglevel error \
  -ss 2.0 -t 20 -i ../reel-pencere/clips/40102.mp4 -i board.mov \
  -filter_complex "
  [0:v]crop=1215:2160:iw*0.60-607:0,scale=1080:1920:flags=lanczos,fps=30,setsar=1,gblur=sigma=28,eq=brightness=-0.20:saturation=0.85:contrast=1.02,vignette=PI/4,fade=in:st=0:d=1.2,format=yuv420p[bg];
  [bg][1:v]overlay=0:0:format=auto,fade=out:st=19.1:d=0.9,format=yuv420p[v]" \
  -map "[v]" -t 20 -c:v libx264 -preset slow -crf 18 -maxrate 20M -bufsize 40M -pix_fmt yuv420p -movflags +faststart video-silent.mp4
python3 mix.py
I=$(ffmpeg -nostats -i mix.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | grep -o "I: *-\?[0-9.]*" | grep -o -- "-\?[0-9.]*$" | tail -1)
G=$(python3 -c "print(-14-($I))")
ffmpeg -y -loglevel error -i video-silent.mp4 -i mix.wav -filter_complex "[1:a]volume=${G}dB,alimiter=limit=0.79:attack=1:release=40:level=false[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart ../posts/04-25-dekabr-anim-reels.mp4
# Reel cover: eyni bulanıq fon + tablonun hazır halı; profil şəbəkəsində (3:4) hər şey görünsün deyə aşağı sürüşdürülüb, mesaj yoxdur
ffmpeg -y -loglevel error -ss 12.0 -i ../reel-pencere/clips/40102.mp4 -i cover-layer.png -filter_complex \
  "[0:v]crop=1215:2160:iw*0.60-607:0,scale=1080:1920:flags=lanczos,gblur=sigma=28,eq=brightness=-0.20:saturation=0.85:contrast=1.02,vignette=PI/4,format=rgba[bg];[bg][1:v]overlay=0:0" \
  -frames:v 1 ../posts/04-25-dekabr-anim-reels-cover.png
echo done
