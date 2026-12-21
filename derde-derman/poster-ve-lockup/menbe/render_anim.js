// node render_anim.js <outDir> [fps=30] [only=t1,t2,...|all] [səhifə=anim.html]
// Kadrları PNG kimi yazır (3 paralel səhifə). "only" verilsə, yalnız həmin anları çəkir (yoxlama üçün).
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const out=process.argv[2],fps=+(process.argv[3]||30),only=process.argv[4]&&process.argv[4]!=="all"?process.argv[4]:null,PAGE=process.argv[5]||"anim.html";fs.mkdirSync(out,{recursive:true});
const N=15*fps;const list=only?only.split(',').map(Number).map(t=>Math.round(t*fps)):[...Array(N).keys()];
(async()=>{const b=await chromium.launch();const W=3;
 await Promise.all([...Array(W).keys()].map(async w=>{
  const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));
  await p.goto(`file://${__dirname}/${PAGE}`);await p.waitForFunction(()=>window.done===true&&window.setT);
  for(let i=w;i<list.length;i+=W){const f=list[i];
   await p.evaluate(t=>{setT(t)},f/fps);await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   await p.screenshot({path:path.join(out,(only?'t'+(f/fps).toFixed(2):String(f).padStart(4,'0'))+'.png')});}
  await p.close()}));
 await b.close();})();
