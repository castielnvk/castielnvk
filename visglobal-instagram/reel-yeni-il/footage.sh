#!/bin/bash
# Real-footage base (Mixkit): crossfaded 9:16 edit -> base.mp4 (15 s)
set -e; cd "$(dirname "$0")"
V() { # name src dur cx  -> scaled, cropped segment label
  echo "[$1]trim=start=$2:duration=$3,setpts=PTS-STARTPTS,fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:'min(iw-1080,max(0,iw*$4-540))':0,setsar=1,eq=contrast=1.04:saturation=1.08[$5];"
}
F="$(V 0:v 5.0 4.1 .5 a)$(V 1:v 3.0 3.6 .47 b)$(V 2:v 1.5 3.6 .5 c)$(V 3:v 4.5 3.6 .45 d)$(V 4:v 8.5 3.5 .55 e)"
F="$F[a][b]xfade=transition=fade:duration=0.6:offset=3.5[ab];[ab][c]xfade=transition=fade:duration=0.6:offset=6.5[abc];"
F="$F[abc][d]xfade=transition=fade:duration=0.6:offset=9.5[abcd];[abcd][e]xfade=transition=fade:duration=0.6:offset=12.5,format=yuv420p[v]"
ffmpeg -v error -y -i clips/spark.mp4 -i clips/people.mp4 -i clips/gold.mp4 -i clips/beach.mp4 -i clips/burst.mp4 \
  -filter_complex "$F" -map "[v]" -t 15 -c:v libx264 -preset medium -crf 14 base.mp4
echo base ok
