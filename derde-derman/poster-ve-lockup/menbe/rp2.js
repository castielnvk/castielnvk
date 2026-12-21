// node rp2.js → ../poster_klinika_9x16.png
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log(e.message));
await p.goto(`file://${__dirname}/poster2.html`);await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(300);
await p.screenshot({path:path.join(__dirname,'..','poster_klinika_9x16.png')});await b.close();})();
