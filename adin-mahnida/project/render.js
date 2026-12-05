const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const FPS=25,ANIM=1.3;const plan=JSON.parse(fs.readFileSync(__dirname+'/plan.json'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/full.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const [i,dur,src,st] of plan){const n=String(i).padStart(2,'0');
 await p.evaluate(x=>{document.getElementById('p').style.transform=`translateX(${-x}px)`},(i-1)*1080);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+FPS,'-c:v','mjpeg','-i','-',
  '-ss',''+st,'-t',''+dur,'-i',__dirname+'/../yt/'+src,
  '-filter_complex',`[0:v]tpad=stop_mode=clone:stop_duration=${dur},format=yuv420p[v];[1:a]loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.3,afade=t=out:st=${dur-0.7}:d=0.7[a]`,
  '-map','[v]','-map','[a]','-t',''+dur,'-c:v','libx264','-crf','17','-preset','medium','-r',''+FPS,'-c:a','aac','-b:a','192k','-movflags','+faststart',`${__dirname}/vid/adin-mahnida_${n}.mp4`],{stdio:['pipe','inherit','inherit']});
 const frames=Math.round(ANIM*FPS);
 for(let f=0;f<frames;f++){await p.evaluate(t=>window.setT(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',n);}
await b.close();})();
