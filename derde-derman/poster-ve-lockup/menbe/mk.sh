# mk.sh <ep> <ad>
S=/tmp/claude-0/s/847967169716/scratchpad; O=/workspace/castielnvk/derde-derman/poster-ve-lockup; F=$S/f_$1; V=$O/Derde_Derman_$2_animasiya_9x16.mp4
cd $O/menbe && node rp4.js $1 poster_$2_9x16.png && rm -rf $F && node render_anim.js $F 30 all "poster4.html?ep=$1&a=1" && cd $S && \
ffmpeg -y -v error -framerate 30 -i $F/%04d.png -ss 0 -t 15 -i mus/Inspired.mp3 -i sfx_kapsul.wav -filter_complex \
"[1:a]aresample=48000,afade=t=in:d=0.15,afade=t=out:st=12.8:d=2.2,volume=-3dB[m];[2:a]aresample=48000,volume=-6dB[s];[m][s]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
-map 0:v -map "[a]" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 256k -ar 48000 -t 15 $V && \
ffmpeg -y -v error -i $F/0449.png -q:v 2 $O/Derde_Derman_$2_cover.jpg
echo "$1 $(ls $F | wc -l) $(ffprobe -v error -show_entries format=duration -of csv=p=0 $V) $(ffmpeg -nostats -i $V -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2 | tr -d '\n')"
ffmpeg -y -v error -i $V -vf "select='between(n\,20\,60)*not(mod(n\,20))+eq(n\,449)',scale=480:-1,tile=4x1" -vsync 0 -frames:v 1 x_$1.jpg; rm -rf $F
