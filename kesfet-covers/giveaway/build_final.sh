#!/bin/bash
# build.sh REEL.mp4 ANSWER.mov OUT.mp4 [@winner DRAW.mp4]
set -e
H=$(cd "$(dirname "$0")"&&pwd);T=$(mktemp -d)
cat > $T/f.js <<J
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
await Promise.all([['b',0,83],['b',83,165],['c',0,60],['c',60,120],['d',0,1],['e',0,75],['e',75,150]].map(async([s,a,z])=>{const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://$H/ov.html?win='+encodeURIComponent(process.argv[2]||''));await p.evaluate(()=>{draw('b',5);draw('c',3);return document.fonts.ready});await p.waitForTimeout(400);
for(let i=a;i<z;i++){await p.evaluate(([s,t])=>draw(s,t),[s,i/30]);await p.screenshot({path:'$T/'+s+String(i).padStart(4,'0')+'.png',omitBackground:true})}}));await b.close()})()
J
node $T/f.js "$4"
MD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$5" | awk '{printf "%.3f",$1+5}')
HDR="zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
ffmpeg -v error -y -ss 11.75 -t 3.25 -i "$1" -ss 0.85 -t 5.5 -i "$2" -framerate 30 -i $T/b%04d.png -framerate 30 -i $T/c%04d.png -ss 21.3 -t 2.3 -i "$1" -framerate 30 -i $T/e%04d.png -i "$5" -i $T/d0000.png -filter_complex "
[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[v0];
[1:v]fps=30,$HDR,setpts=PTS-STARTPTS,zoompan=z='1.0+0.0006*in':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.35':d=1:s=1080x1920:fps=30[v1];
[v1][2:v]overlay=format=auto,setsar=1,format=yuv420p[vb];[3:v]setsar=1,format=yuv420p[vc];
[5:v]setsar=1,format=yuv420p[ve];[6:v]fps=30,setsar=1,setpts=PTS-STARTPTS[v6];[v6][7:v]overlay=format=auto,format=yuv420p[vd];[v0][vb][ve][vd][vc]concat=n=5:v=1[v];
[0:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st=3.1:d=0.15,loudnorm=I=-15:TP=-1.5,aresample=48000,atrim=0:3.25,apad=whole_dur=3.25[a0];
[1:a]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-15:TP=-1.5,aresample=48000,atrim=0:5.5,apad=whole_dur=5.5[a1];
[4:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[m1][m2][m3];[m3]aloop=-1:size=110400,atrim=0:$MD,volume=0.55,afade=t=in:d=0.2,afade=t=out:st=$(awk "BEGIN{print $MD-0.4}"):d=0.4[am];[m1][m2]acrossfade=d=0.5,atrim=0:4,afade=t=in:d=0.1,afade=t=out:st=3:d=1,apad=whole_dur=4[a2];
[a0][a1][am][a2]concat=n=4:v=0:a=1[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart "$3"
rm -rf $T
