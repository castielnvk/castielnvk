// node render.js → ../ qovluğuna PNG-lər + XAML üçün mövzu mətninin yeri (pos.json)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const O=path.join(__dirname,'..');
const jobs=[['fon','1_fon/derde-derman_fon_1920x1080.png',false],['fon-cerciveli','1_fon/derde-derman_fon_cerciveli_1920x1080.png',false],
 ['titr','2_titr/derde-derman_titr_zolaq_seffaf.png',true],['titr-numune','2_titr/derde-derman_titr_numune.png',true],
 ['fasile','3_reklam_arasi/derde-derman_reklam_arasi_1920x1080.png',false],['numune','hamisi_birlikde_numune.png',false]];
(async()=>{const b=await chromium.launch();
for(const [v,out,tr] of jobs){const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(v,e.message));
 await p.goto(`file://${__dirname}/vmix.html?v=${v}`);await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(200);
 fs.mkdirSync(path.dirname(path.join(O,out)),{recursive:true});
 await p.screenshot({path:path.join(O,out),omitBackground:tr});
 if(v==='titr')fs.writeFileSync(path.join(__dirname,'pos.json'),JSON.stringify(await p.evaluate(()=>({x:window.TOPIC_X,y:window.TOPIC_Y}))));
 await p.close();}
await b.close();})();
