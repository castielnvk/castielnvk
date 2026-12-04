// usage: node render.js d1 [still|video] [stillTime]
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');const fs=require('fs');
(async()=>{
  const [name,mode='still',st='3.2']=process.argv.slice(2);
  const out=path.join(__dirname,'output');fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:+(process.env.DSF||1)});
  await p.goto('file://'+path.join(__dirname,name+'.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
  const seek=t=>p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000}),t);
  if(mode==='still'){await seek(+st);await p.screenshot({path:path.join(out,name+(process.env.DSF?'-4k':'')+'.png')});}
  else{
    const fps=30,dur=10;
    const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',path.join(out,name+'.mp4')],{stdio:['pipe','inherit','inherit']});
    for(let i=0;i<fps*dur;i++){await seek(i/fps);const buf=await p.screenshot({type:'jpeg',quality:96});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
    ff.stdin.end();await new Promise(r=>ff.on('close',r));
  }
  await b.close();console.log('done',name,mode);
})();
