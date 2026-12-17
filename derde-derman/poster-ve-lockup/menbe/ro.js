// node ro.js → ../overlay/*.png (1080×1920, şəffaf)
const {chromium}=require('playwright');const path=require('path');
const jobs=[['tund','0','derde-derman_overlay_1080x1920.png'],['ag','0','derde-derman_overlay_ag_1080x1920.png'],
 ['tund','1','derde-derman_overlay_kolgeli_1080x1920.png']];
(async()=>{const b=await chromium.launch();
for(const [s,k,out] of jobs){const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));
 await p.goto(`file://${__dirname}/overlay.html?s=${s}&k=${k}`);await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(200);
 await p.screenshot({path:path.join(__dirname,'..','overlay',out),omitBackground:true});await p.close();}
await b.close();})();
