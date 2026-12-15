const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [mode,dur,out]=[process.argv[2],+process.argv[3],process.argv[4]];const fps=30,N=Math.round(dur*fps);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/anim.html');await p.waitForFunction(()=>window.ready===true);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-r',String(fps),out]);
for(let i=0;i<N;i++){await p.evaluate(([t,m])=>render(t,m),[i/fps,mode]);const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
