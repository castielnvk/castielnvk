const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const [dir,D,out]=process.argv.slice(2);const FPS=24,NF=361;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(dir,'anim.html')+'?d='+D);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
const ff=spawn('ffmpeg',['-v','error','-y','-i',path.join(dir,'src.mp4'),'-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
 '-filter_complex','[0:v]scale=1080:1920:flags=lanczos,fps=24,setsar=1[bg];[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v]','-map','[v]',
 '-c:v','libx264','-preset','slow','-crf','16','-r','24','-frames:v',String(NF),out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<NF;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.screenshot({omitBackground:true,type:'png'});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',D);})();
