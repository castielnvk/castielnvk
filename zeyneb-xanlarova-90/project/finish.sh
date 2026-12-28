O=../zeyneb-xanlarova-90_araz-fm.mp4; L=$(ffmpeg -hide_banner -i work/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | tail -12)
g(){ echo "$L" | grep "\"$1\"" | cut -d'"' -f4; }
ffmpeg -v error -y -f concat -safe 0 -i work/l.txt -i work/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):linear=true,aresample=48000" -c:a aac -b:a 256k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -show_entries format=duration,size -of compact $O
ffmpeg -v error -y -ss 16 -t 10 -i $O -vf "fps=1.8,scale=200:-1,tile=9x2" -frames:v 1 work/sh/V.png
