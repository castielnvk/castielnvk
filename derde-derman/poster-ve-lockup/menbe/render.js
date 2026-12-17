// node render.js  → ../poster_*.png və ../araz-x-derde-derman_*.png
const {chromium}=require('playwright');const path=require('path');
const OUT=path.join(__dirname,'..');
const jobs=[...['A','B','C','D'].map(v=>['poster.html',v,1080,1920,`poster_${v}_9x16.png`,false]),
 ['lockup.html','yan',1920,1080,'araz-x-derde-derman_yan_1920x1080.png',false],
 ['lockup.html','yan-seffaf',1920,1080,'araz-x-derde-derman_yan_seffaf_1920x1080.png',true],
 ['lockup.html','kvadrat',1080,1080,'araz-x-derde-derman_kvadrat_1080.png',false],
 ['lockup.html','kvadrat-seffaf',1080,1080,'araz-x-derde-derman_kvadrat_seffaf_1080.png',true],
 ['lockup.html','story',1080,1920,'araz-x-derde-derman_story_9x16.png',false]];
(async()=>{const b=await chromium.launch();
for(const [f,v,w,h,out,tr] of jobs){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log(v,e.message));p.on('console',m=>console.log(v,m.text()));
 await p.goto(`file://${__dirname}/${f}?v=${v}`);await p.waitForFunction(()=>window.done===true,null,{timeout:15000});await p.waitForTimeout(200);
 await p.screenshot({path:path.join(OUT,out),omitBackground:tr});await p.close();}
await b.close();})();
