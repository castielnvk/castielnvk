for k in 0 1 2 3; do a=$((k*546)); python3 render.py seg$k.mp4 $a $((a+546)) & done 2>/dev/null; wait
printf "file seg%d.mp4\n" 0 1 2 3 > segs.txt
I=$(ffmpeg -hide_banner -i premix.wav -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-13.6-($I),2))"); echo gain $G
ffmpeg -v error -y -f concat -safe 0 -i segs.txt -i premix.wav -map 0:v -map 1:a -af "volume=${G}dB,alimiter=limit=0.80:level=false:attack=3:release=60" -c:v libx264 -preset medium -crf 18 -maxrate 6500k -bufsize 13000k -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 24 -c:a aac -ar 48000 -b:a 256k -movflags +faststart -shortest out.mp4
ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 out.mp4; python3 jumps.py out.mp4 | awk '$2>22'; echo finished
