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
# grade: film-look 3D LUT (proj/make_lut.py, K=0.8 CON=1.25 TON=2.2) + warm halation + vignette + grain
FC+="[cat]format=gbrp16le,lut3d=file=proj/kino.cube:interp=tetrahedral,format=gbrp,split[g1][g2];"
FC+="[g2]curves=master='0/0 0.75/0 1/0.7',gblur=sigma=30,colorchannelmixer=rr=1:gg=0.45:bb=0.2[hal];"
FC+="[g1][hal]blend=all_mode=screen:all_opacity=0.15,format=yuv420p10le,vignette=angle=PI/3.8,"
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
# audio: original ambience only (amb.wav, built in README v2 step)
FC+="[2:a]anull[a]"

ffmpeg -v error -y -i stab.mp4 -i dl/IMG_6958.MOV -i amb.wav -filter_complex "$FC" -map "[v]" -map "[a]" \
  -c:v libx264 -preset slow -crf 19 -maxrate 14M -bufsize 28M -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 256k -movflags +faststart -t 28.87 out_v3.mp4
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact out_v3.mp4
