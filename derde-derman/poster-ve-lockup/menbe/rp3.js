// node rp3.js → real fotolu C və D variantları
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const [v,n] of [['D','kapsul'],['C','kardioqram']]){const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(v,e.message));
 await p.goto(`file://${__dirname}/poster.html?v=${v}&r=1`);await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(300);
 await p.screenshot({path:path.join(__dirname,'..',`poster_5-yanvar_natevan-axundova_${n}_9x16.png`)});await p.close();}
await b.close();})();
