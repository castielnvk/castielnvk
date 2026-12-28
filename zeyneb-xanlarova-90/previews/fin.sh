n=$1; o=$2; printf "file pv${n}_%d.mp4\n" 0 1 2 3 > work/lp$n.txt
ffmpeg -v error -y -f concat -safe 0 -i work/lp$n.txt -i work/pv$n.wav -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 224k -shortest -movflags +faststart $o
ffprobe -v error -show_entries stream=codec_name,width,height,duration -show_entries format=size -of compact=nk=1 $o; ffmpeg -v error -y -i $o -vf "fps=2,scale=150:-1,tile=9x2" -frames:v 1 work/sh/f$n.png
