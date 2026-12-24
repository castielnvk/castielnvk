h=$6; w=$(( h*4/5/2*2 )); x=$(( $5-w/2 )); n=$(python3 -c "print(round($4*25))")
g="eq=contrast=1.09:brightness=-0.015:saturation=1.10,colorbalance=rs=-0.02:bs=0.02:rh=0.03:bh=-0.03"
s=0.5; [ $h -lt 900 ] && s=0.8
ffmpeg -v error -y -ss $3 -i $2.mp4 -t $(python3 -c "print($4+0.2)") -an -vf "fps=25,crop=$w:$h:$x:0,scale=1080:1350:flags=lanczos,unsharp=5:5:$s,$g,setsar=1,format=yuv420p" -frames:v $n -c:v libx264 -crf 11 -preset veryfast -threads 2 cut/$1.mp4
