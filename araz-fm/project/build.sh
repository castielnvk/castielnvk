#!/bin/bash
# Builds the Araz FM "31 Dekabr" reel: segments -> concat -> subtitles/logo -> audio mix
set -e
D=/tmp/claude-0/s/941751227324/scratchpad/araz2; cd $D
mkdir -p seg
ENC="-c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -r 24 -an"
FIT="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"
# VHS look: soft resolution, chroma bleed, faded blacks, grain, vignette, scanlines (overlay added later)
VHS="scale=540:960:flags=bilinear,scale=1080:1920:flags=bicubic,rgbashift=rh=3:bh=-3,eq=saturation=0.70:contrast=0.97,curves=all='0/0.05 0.5/0.48 1/0.93',colorbalance=rs=0.03:gs=0.0:bs=-0.03:rh=0.03:bh=-0.02,noise=alls=13:allf=t+u,vignette=PI/4.2"
MOD="eq=contrast=1.05:saturation=1.07,colorbalance=rs=0.04:bs=-0.03:rm=0.02,noise=alls=4:allf=t,vignette=PI/5"

seg(){ # out src filter
  ffmpeg -v error -y -i src/$2 -filter_complex "[0:v:0]$3[o]" -map "[o]" $ENC seg/$1.mp4; }
SCAN="[s]"
# S0 hook background: dark blurred river (v1 5.5-10.0) -> 4.9s
seg s0 v1.mp4 "trim=5.5:10.0,setpts=(PTS-STARTPTS)*4.9/4.5,$FIT,gblur=sigma=7,eq=brightness=-0.10,$VHS,fade=t=in:st=0.15:d=0.8"
# S1 Araz bank (v1 0-5.5) -> 6.1s
seg s1 v1.mp4 "trim=0:5.5,setpts=(PTS-STARTPTS)*6.1/5.5,$FIT,$VHS"
# S2 crowd (v2 0.5-4.7) 4.2s
seg s2 v2.mp4 "trim=0.5:4.7,setpts=PTS-STARTPTS,$FIT,$VHS"
# S3 two banks (v1 6.5-9.5) 3.0s
seg s3 v1.mp4 "trim=6.5:9.5,setpts=PTS-STARTPTS,$FIT,$VHS"
# S4 fence: 0-4.0 stretched to 4.6 so the post hits the ground on "sökdü", then 4.0-5.68
seg s4a v3.mp4 "trim=0:4.0,setpts=(PTS-STARTPTS)*4.6/4.0,$FIT,$VHS"
seg s4b v3.mp4 "trim=4.0:5.68,setpts=PTS-STARTPTS,$FIT,$VHS"
# S5 embrace (v4 0.8-8.22) 7.42s, flash to white at the end
seg s5 v4.mp4 "trim=0.8:8.22,setpts=PTS-STARTPTS,$FIT,$VHS,fade=t=out:st=7.22:d=0.2:color=white"
# S6 today (v5 0.3-7.2) 6.9s, from white
seg s6 v5.mp4 "trim=0.3:7.2,setpts=PTS-STARTPTS,$FIT,$MOD,fade=t=in:st=0:d=0.35:color=white"
# S7 brothers slow-motion close (v4 8.22-10.0) -> 3.8s, to black
seg s7 v4.mp4 "trim=8.22:10.0,setpts=(PTS-STARTPTS)*3.8/1.78,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,$FIT,$VHS,fade=t=out:st=3.3:d=0.5"
# S8 end card background: last embrace frame, blurred & dark, 8.4s
ffmpeg -v error -y -sseof -0.1 -i src/v4.mp4 -map 0:v:0 -frames:v 1 seg/last.png
ffmpeg -v error -y -loop 1 -i seg/last.png -filter_complex "[0:v]$FIT,gblur=sigma=22,eq=brightness=-0.30:saturation=0.5,vignette=PI/3.5,zoompan=z='1.0+0.0004*on':d=1:s=1080x1920:fps=24,fade=t=in:st=0:d=0.8,fade=t=out:st=7.4:d=1.0[o]" -map "[o]" -frames:v 202 $ENC seg/s8.mp4

printf "file 's0.mp4'\nfile 's1.mp4'\nfile 's2.mp4'\nfile 's3.mp4'\nfile 's4a.mp4'\nfile 's4b.mp4'\nfile 's5.mp4'\nfile 's6.mp4'\nfile 's7.mp4'\nfile 's8.mp4'\n" > seg/list.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -c copy seg/base.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 seg/base.mp4

# scanlines only on VHS ranges, subtitles, logo on end card
ffmpeg -v error -y -i seg/base.mp4 -i scan.png -loop 1 -i logo_c.png -filter_complex "\
[0:v][1:v]overlay=0:0:enable='lt(t,31.9)+between(t,38.8,42.6)'[a];\
[2:v]format=rgba,fade=t=in:st=45.6:d=0.9:alpha=1,fade=t=out:st=50.0:d=1.0:alpha=1[lg];\
[a][lg]overlay=(W-w)/2:860:shortest=1:enable='gte(t,45.6)'[b];\
[b]subtitles=subs.ass:fontsdir=fonts,fade=t=out:st=50.2:d=0.8[v]" -map "[v]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -r 24 -t 51 seg/video.mp4

# voice: insert 1.0s after "sökdü" and 1.2s after "qucaqlaşdı", start at 1.0s
ffmpeg -v error -y -i src/vo.mp3 -filter_complex "\
[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=3[a][b][c];\
[a]atrim=0:22.48,asetpts=PTS-STARTPTS[a1];[b]atrim=22.48:28.70,asetpts=PTS-STARTPTS[b1];[c]atrim=28.70,asetpts=PTS-STARTPTS[c1];\
anullsrc=r=48000:cl=stereo,atrim=0:1.0[s1];anullsrc=r=48000:cl=stereo,atrim=0:1.2[s2];anullsrc=r=48000:cl=stereo,atrim=0:1.0[s0];\
[s0][a1][s1][b1][s2][c1]concat=n=6:v=0:a=1,highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=180:makeup=2,aecho=0.85:0.5:45|70:0.12|0.08,apad=whole_dur=51[vo]" -map "[vo]" -t 51 vo_edit.wav

# mix: duck music under voice
ffmpeg -v error -y -i vo_edit.wav -i music.wav -i fx.wav -filter_complex "\
[0:a]asplit=2[vo][sc];\
[1:a]highpass=f=35,equalizer=f=180:t=q:w=1:g=-3,volume=0.55[m];\
[m][sc]sidechaincompress=threshold=0.04:ratio=3.5:attack=30:release=600:makeup=1[md];\
[2:a]volume=0.8[fx];\
[vo]volume=1.25[v2];\
[v2][md][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]" -map "[out]" -c:a pcm_s16le -t 51 mix.wav

ffmpeg -v error -y -i seg/video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest araz_fm_31dekabr.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 araz_fm_31dekabr.mp4
