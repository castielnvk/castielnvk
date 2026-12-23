#!/bin/bash
# 25 dekabr anım Reel. bash build.sh -> ../posts/04-25-dekabr-anim-reels.mp4
# Kadrlar (Mixkit, 4K): 40102 qürubda təyyarə qanadı, 50153 qürub səmasında uzaqlaşan təyyarə.
set -e
cd "$(dirname "$0")"
node text.js
V="scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p"
GRADE="eq=contrast=1.04:saturation=1.05,vignette=PI/5"
RISE="y='if(lt(t,%S%),26,max(0,26*(1-(t-%S%)/1.4)))'"
r() { echo "${RISE//%S%/$1}"; }
ffmpeg -y -loglevel error \
  -ss 2.0 -t 8.0 -i clips/40102.mp4 \
  -ss 0.0 -t 7.0 -i clips/50153.mp4 \
  -loop 1 -t 14 -i layers/date.png -loop 1 -t 14 -i layers/route.png \
  -loop 1 -t 14 -i layers/msg.png  -loop 1 -t 14 -i layers/mark.png \
  -filter_complex "
  [0:v]crop=1215:2160:iw*0.60-607:0,$V,fade=in:st=0:d=1.0[a];
  [1:v]crop=1215:2160:iw*0.54-607:0,$V,fade=out:st=5.6:d=1.4:color=black@0[b0];[b0]eq=brightness=0:saturation=1[b];
  [a][b]xfade=transition=fade:duration=1.0:offset=7.0,$GRADE,format=yuv420p[v0];
  [2:v]format=rgba,fade=in:st=1.2:d=1.4:alpha=1,fade=out:st=6.4:d=0.9:alpha=1[t1];
  [3:v]format=rgba,fade=in:st=3.0:d=1.2:alpha=1,fade=out:st=6.4:d=0.9:alpha=1[t2];
  [4:v]format=rgba,fade=in:st=8.4:d=1.6:alpha=1[t3];
  [5:v]format=rgba,fade=in:st=10.6:d=1.0:alpha=1[t4];
  [v0][t1]overlay=x=0:$(r 1.2):eval=frame:shortest=1[v1];[v1][t2]overlay=x=0:$(r 3.0):eval=frame[v2];
  [v2][t3]overlay=x=0:$(r 8.4):eval=frame[v3];[v3][t4]overlay=0:0,format=yuv420p[v]" \
  -map "[v]" -t 14 -c:v libx264 -preset slow -crf 18 -maxrate 20M -bufsize 40M -pix_fmt yuv420p -movflags +faststart video-silent.mp4
python3 mix.py
I=$(ffmpeg -nostats -i mix.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | grep -o "I: *-\?[0-9.]*" | grep -o -- "-\?[0-9.]*$" | tail -1)
G=$(python3 -c "print(-14-($I))")
ffmpeg -y -loglevel error -i video-silent.mp4 -i mix.wav -filter_complex "[1:a]volume=${G}dB,alimiter=limit=0.79:attack=1:release=40:level=false[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart ../posts/04-25-dekabr-anim-reels.mp4
ffmpeg -y -loglevel error -ss 5.0 -i ../posts/04-25-dekabr-anim-reels.mp4 -frames:v 1 ../posts/04-25-dekabr-anim-reels-cover.png
echo done
