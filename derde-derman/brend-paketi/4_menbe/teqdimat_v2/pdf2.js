const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/deck.html');await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(800);
const els=await p.$$('.pg');for(let i=0;i<els.length;i++)await els[i].screenshot({path:__dirname+`/out/hi${String(i+1).padStart(2,'0')}.png`});
await b.close();})();
