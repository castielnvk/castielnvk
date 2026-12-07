set -e
cd /tmp/claude-0/s/941751227324/scratchpad/araz2
ffmpeg -v error -y -i seg/base.mp4 -i scan.png -loop 1 -i logo_c.png -filter_complex "\
[0:v][1:v]overlay=0:0:enable='lt(t,31.9)+between(t,38.8,42.35)'[a];\
[2:v]format=rgba,fade=t=in:st=45.6:d=0.9:alpha=1,fade=t=out:st=50.0:d=0.8:alpha=1[lg];\
[a][lg]overlay=(W-w)/2:860:shortest=1:enable='gte(t,45.6)'[b];\
[b]subtitles=subs.ass:fontsdir=fonts,fade=t=out:st=50.0:d=0.79[v]" -map "[v]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -r 24 seg/video.mp4
# music: "Reunited" (Kevin MacLeod) from 5.1s so the full section lands on the 1989->today transition and peaks on "qovuşdurdu"
ffmpeg -v error -y -i vo_edit.wav -i src/music_reunited.mp3 -i fx.wav -filter_complex "\
[0:a]asplit=2[vo][sc];\
[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start=5.1,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=1.5,afade=t=out:st=49.6:d=1.2,volume=0.75[m];\
[m][sc]sidechaincompress=threshold=0.035:ratio=4:attack=30:release=650:makeup=1[md];\
[2:a]volume=0.55[fx];\
[vo]volume=1.3[v2];\
[v2][md][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]" -map "[out]" -c:a pcm_s16le -t 50.79 mix.wav
ffmpeg -v error -y -i seg/video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest araz_fm_31dekabr_v2.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 araz_fm_31dekabr_v2.mp4
