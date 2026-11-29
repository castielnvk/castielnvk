#!/bin/bash
# Cinematic cut of IMG_6958.MOV. Inputs: stab.mp4 (tonemapped+stabilised 60p), score.wav, dl/IMG_6958.MOV
set -e
cd "$(dirname "$0")/.."
F=/workspace/castielnvk/sozumun-cani/01-mujgan/project/fonts
printf 'Hər məhəllənin bir sahibi olur.' > proj/t_tag.txt
printf 'KAPOTUN SAHİBİ' > proj/t_title.txt
printf 'qısa film' > proj/t_sub.txt

# segment: src_start src_end slow
seg() { echo "[0:v]trim=$1:$2,setpts=(PTS-STARTPTS)*$3,fps=24,format=yuv420p10le[$4];"; }
FC="$(seg 0.00 1.90 2.5 a)$(seg 1.90 3.30 2.0 b)$(seg 3.50 6.40 1.6 c)$(seg 9.90 11.80 2.5 d)$(seg 11.80 12.70 1.0 e)$(seg 12.70 13.60 2.5 f)$(seg 18.00 21.05 1.6 g)"
FC+="color=black:s=1080x1920:r=24:d=2.4,format=yuv420p10le[ti];color=black:s=1080x1920:r=24:d=1.5,format=yuv420p10le[en];"
FC+="[a][b][ti][c][d][e][f][g][en]concat=n=9:v=1:a=0,setsar=1[cat];"
# grade: soft S-curve with lifted blacks, teal shadows / warm highlights, slight desat
FC+="[cat]eq=saturation=0.88:contrast=1.04,format=gbrp16le,curves=master='0/0.02 0.22/0.19 0.5/0.5 0.8/0.82 1/0.95',"
FC+="colorbalance=rs=-0.04:gs=-0.005:bs=0.04:rm=0.02:bm=-0.02:rh=0.035:gh=0.01:bh=-0.03,format=gbrp,split[g1][g2];"
# halation: warm glow from highlights
FC+="[g2]curves=master='0/0 0.7/0 1/0.8',gblur=sigma=28,colorchannelmixer=rr=1:gg=0.55:bb=0.3[hal];"
FC+="[g1][hal]blend=all_mode=screen:all_opacity=0.22,format=yuv420p10le,vignette=angle=PI/4.6,"
FC+="noise=c0s=5:c0f=t+u,"
# fades: in from black, out at end
FC+="fade=t=in:st=0:d=1.6,"
FC+="drawbox=x=0:y=0:w=1080:h=150:c=black:t=fill,drawbox=x=0:y=1770:w=1080:h=150:c=black:t=fill,"
# tagline (lower letterbox area overlaps picture bottom), 1.6s-4.4s
A1="if(lt(t,1.6),0,if(lt(t,2.4),(t-1.6)/0.8,if(lt(t,3.9),1,if(lt(t,4.6),(4.6-t)/0.7,0))))"
FC+="drawtext=fontfile=$F/CG-Italic-500.ttf:textfile=proj/t_tag.txt:fontsize=58:fontcolor=0xEFE6D6:alpha='$A1':x=(w-tw)/2:y=1600:shadowcolor=black@0.6:shadowx=0:shadowy=2,"
# title card 7.55-9.95
A2="if(lt(t,7.75),0,if(lt(t,8.25),(t-7.75)/0.5,if(lt(t,9.45),1,if(lt(t,9.9),(9.9-t)/0.45,0))))"
FC+="drawtext=fontfile=$F/CG-500.ttf:textfile=proj/t_title.txt:fontsize=92:fontcolor=0xF2EBDD:alpha='$A2':x=(w-tw)/2:y=(h-th)/2-20,"
FC+="drawbox=x='540-130':y=1040:w=260:h=2:c=0xC9A86A@1:t=fill:enable='between(t,7.9,9.9)',"
FC+="drawtext=fontfile=$F/CG-Italic-300.ttf:textfile=proj/t_sub.txt:fontsize=44:fontcolor=0xC9A86A:alpha='$A2':x=(w-tw)/2:y=1062,"
FC+="fade=t=out:st=26.1:d=1.27,format=yuv420p[v];"
# audio: original street ambience (real time, low) + score
FC+="[1:a:0]aloop=loop=1:size=1012000,atrim=0:28.9,highpass=f=80,lowpass=f=9000,volume=-6dB,afade=t=in:d=1.2,afade=t=out:st=26.5:d=2.3[amb];"
FC+="[2:a]volume=0dB[mus];[mus][amb]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]"

ffmpeg -v error -y -i stab.mp4 -i dl/IMG_6958.MOV -i score.wav -filter_complex "$FC" -map "[v]" -map "[a]" \
  -c:v libx264 -preset slow -crf 19 -maxrate 14M -bufsize 28M -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 256k -movflags +faststart -t 28.87 out.mp4
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact out.mp4
