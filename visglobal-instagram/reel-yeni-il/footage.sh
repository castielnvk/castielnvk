#!/bin/bash
# Səsin sözlərinə uyğun kadrlar (Pexels + night.mp4) -> base.mp4 (18.3 s)
set -e; cd "$(dirname "$0")"; mkdir -p seg
G="eq=contrast=1.06:saturation=1.1,colorbalance=rm=.03:bm=-.03"
S() { # n src start dur speed crop zoom grade
  ffmpeg -v error -y -ss $3 -t $(python3 -c "print($4*$5+.2)") -i clips/$2.mp4 -an -vf "setpts=(PTS-STARTPTS)/$5,fps=30,$6,scale=1620:2880:flags=lanczos,zoompan=z='1+$7*on/(30*$4)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,setsar=1,${8:-$G},tpad=stop_mode=clone:stop_duration=1" -frames:v $(python3 -c "print({1:68,2:40,3:32,4:112,5:32,6:31,7:26,8:54}[$1])") -c:v libx264 -preset fast -crf 14 -pix_fmt yuv420p seg/$1.mp4; }
S 1 px32535998 12  2.25 1   crop=1215:2160:1300:0 .07 &
S 2 px33497150 8   1.35 1.3 "crop=607:1080:'720+60*t':0" .02 &
S 3 px33400550 1   1.05 1   crop=2160:3840 .05 &
S 4 px19150390 9.3 3.75 .7 crop=1215:2160:1480:0 .04 "$G,curves=all='0/0 .5/.44 1/.86'" &
wait
S 5 px19403780 6   1.05 1.2 crop=1215:2160:1700:0 .04 &
S 6 px29902530 1   1.05 1   crop=700:1244:1010:140 .07 &
S 7 px6185447  23.6 0.85 1 crop=1215:2160:1900:0 .03 &
S 8 px20237317 1   1.80 1.5 crop=1440:2560 .03 &
wait
rm -f seg/list; for i in 1 2 3 4 5 6 7 8; do echo "file $i.mp4" >> seg/list; done
ffmpeg -v error -y -f concat -i seg/list -c copy seg/a.mp4
# gecə: ağ işıqla açılış
ffmpeg -v error -y -i seg/a.mp4 -i night.mp4 -filter_complex "[1:v]trim=duration=5.15,setpts=PTS-STARTPTS,setsar=1,fade=in:st=0:d=0.35:color=0xFFF1D6[n];[0:v]setsar=1[a];[a][n]concat=n=2:v=1,format=yuv420p[v]" -map "[v]" -r 30 -c:v libx264 -preset fast -crf 14 base.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 base.mp4
