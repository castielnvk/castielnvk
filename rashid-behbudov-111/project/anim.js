const {chromium}=require('playwright');const {spawn}=require('child_process');
const FPS=25,DUR=8,N=10;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:10800,height:1350}});
await p.goto('file://'+__dirname+'/pano.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
let fc='[0:v]split='+N+Array.from({length:N},(_,i)=>`[s${i}]`).join('')+';';
const outs=[];for(let i=0;i<N;i++){fc+=`[s${i}]crop=1080:1350:${i*1080}:0,format=yuv420p[o${i}]`+(i<N-1?';':'');outs.push('-map',`[o${i}]`,'-c:v','libx264','-crf','17','-preset','medium','-r',''+FPS,`vid/v${String(i+1).padStart(2,'0')}.mp4`);}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+FPS,'-c:v','mjpeg','-i','-','-filter_complex',fc,...outs],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<FPS*DUR;f++){await p.evaluate(t=>window.setT(t),f/FPS);const buf=await p.locator('#pano').screenshot({type:'jpeg',quality:95});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r)); if(f%50==0)console.log('frame',f);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
