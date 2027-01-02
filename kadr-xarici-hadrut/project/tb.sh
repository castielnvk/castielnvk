for k in 0 1 2 3; do python3 teaser.py t$k.mp4 $((k*81)) $((k*81+81)) >/dev/null 2>t$k.log & done; wait
for k in 0 1 2 3; do echo "file t$k.mp4"; done > tsegs.txt
G=$(ffmpeg -hide_banner -i tpre.wav -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 | awk '{print -13.2-$2}')
ffmpeg -v error -y -f concat -safe 0 -i tsegs.txt -i tpre.wav -af "volume=${G}dB,alimiter=limit=0.80:level=false:attack=3:release=60" -c:v libx264 -preset medium -crf 18 -maxrate 8000k -bufsize 16000k -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 -c:a aac -ar 48000 -b:a 256k -movflags +faststart -t 10.8 teaser.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 teaser.mp4
ffmpeg -v error -i teaser.mp4 -f null - && echo decode ok
ffmpeg -hide_banner -i teaser.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:" | tail -2
ffmpeg -v error -y -i teaser.mp4 -vf "fps=2.5,scale=180:-1,tile=9x3" -frames:v 1 qc/tt.jpg; ls -la teaser.mp4; echo finished
