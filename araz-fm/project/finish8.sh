set -e
D=/tmp/claude-0/s/941751227324/scratchpad/araz4; A2=/tmp/claude-0/s/941751227324/scratchpad/araz2; cd $D
FIT="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"
ffmpeg -v error -y -loop 1 -i seg/last.png -filter_complex "[0:v]$FIT,gblur=sigma=22,eq=brightness=-0.30:saturation=0.55,vignette=PI/3.5,fps=24,fade=t=in:st=0:d=0.8,fade=t=out:st=8.5:d=1.0[o]" -map "[o]" -frames:v 228 -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -r 24 seg5/s12.mp4
(cd seg5 && for i in 00 01 02 03 04 05 06 07 08 09 10 11 12; do echo "file 's$i.mp4'"; done > list.txt)
ffmpeg -v error -y -f concat -safe 0 -i seg5/list.txt -c copy seg5/base.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 seg5/base.mp4
ffmpeg -v error -y -i seg5/base.mp4 -i $A2/scan.png -loop 1 -i $A2/logo_c.png -loop 1 -i logo_small.png -filter_complex "\
[0:v][1:v]overlay=0:0:enable='between(t,4.64,37.56)'[a];\
[3:v]format=rgba,fade=t=in:st=0.2:d=0.6:alpha=1,fade=t=out:st=57.4:d=0.6:alpha=1[ls];\
[a][ls]overlay=(W-w)/2:150:shortest=1[a2];\
[2:v]format=rgba,fade=t=in:st=58.2:d=0.9:alpha=1,fade=t=out:st=62.6:d=0.8:alpha=1[lg];\
[a2][lg]overlay=(W-w)/2:860:shortest=1:enable='gte(t,58.2)'[b];\
[b]subtitles=subs4.ass:fontsdir=$A2/fonts[v]" -map "[v]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -r 24 -t 63.5 seg5/video.mp4
ffmpeg -v error -y -i seg5/video.mp4 -i mix8.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart -shortest araz_fm_31dekabr_v8.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 araz_fm_31dekabr_v8.mp4
