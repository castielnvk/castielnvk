const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const FPS=25;const plan=JSON.parse(fs.readFileSync(__dirname+'/plan.json'));
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});fs.mkdirSync(__dirname+'/final',{recursive:true});
for(const s of plan){ if(only&&!only.includes(s.i))continue;
 const n=String(s.i).padStart(2,'0');const bands=JSON.parse(fs.readFileSync(`${__dirname}/aud/b${n}.json`));
 await p.goto(`file://${__dirname}/${process.env.PAGE||'slide.html'}?i=${s.i}`);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+FPS,'-c:v','mjpeg','-i','-','-i',`${__dirname}/aud/a${n}.wav`,
   '-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',`${__dirname}/final/rashid-behbudov-radio_${n}.mp4`],{stdio:['pipe','inherit','inherit']});
 for(let f=0;f<bands.length;f++){await p.evaluate(([t,bd])=>window.frame(t,bd),[f/FPS,bands[f]]);
   const buf=await p.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',n);}
await b.close();})();
