// parallel renderer: node rend2.js dir html out [workers] | node rend2.js dir html stills t1 t2 ...
const {chromium}=require('playwright');const {spawn,execFileSync}=require('child_process');const path=require('path'),fs=require('fs');
const [dir,html,out,...rest]=process.argv.slice(2);const FPS=24,NF=+(process.env.NF||361);
const VF=process.env.VF||'scale=1080:1920:flags=lanczos,fps=24,setsar=1';
(async()=>{const b=await chromium.launch();
 const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(dir,html));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(900);return p;};
 if(out=='stills'){const p=await open();for(const t of rest){await p.evaluate(t=>render(t),+t);const o=path.join(dir,`o_${t}.png`);await p.screenshot({omitBackground:true,path:o});
   execFileSync('ffmpeg',['-v','error','-y','-ss',t,'-i',path.join(dir,'src.mp4'),'-i',o,'-filter_complex',`[0:v]${VF}[b];[b][1:v]overlay`,'-frames:v','1',path.join(dir,`st_${t}.png`)]);}
  await b.close();return;}
 const W=+(rest[0]||3);const segs=[];
 await Promise.all([...Array(W).keys()].map(async w=>{const a=Math.round(NF*w/W),z=Math.round(NF*(w+1)/W),so=path.join(dir,`seg${w}.mp4`);segs[w]=so;const p=await open();
  const ff=spawn('ffmpeg',['-v','error','-y','-i',path.join(dir,'src.mp4'),'-f','image2pipe','-framerate','24','-c:v','png','-i','-','-filter_complex',`[0:v]${VF},trim=start_frame=${a}:end_frame=${z},setpts=PTS-STARTPTS[b];[b][1:v]overlay=format=auto,format=yuv420p[v]`,'-map','[v]','-c:v','libx264','-preset','medium','-crf','16','-r','24','-frames:v',String(z-a),so],{stdio:['pipe','inherit','inherit']});
  for(let i=a;i<z;i++){await p.evaluate(t=>render(t),i/FPS);const s=await p.screenshot({omitBackground:true,type:'png'});if(!ff.stdin.write(s))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}));
 await b.close();fs.writeFileSync(path.join(dir,'segs.txt'),segs.map(s=>`file '${s}'`).join('\n'));
 execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',path.join(dir,'segs.txt'),'-c','copy',out]);console.log('done');})();
