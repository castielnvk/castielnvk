const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));
await p.goto('file://'+__dirname+'/deck.html');await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(800);
await p.pdf({path:__dirname+'/out/deck.pdf',width:'1920px',height:'1080px',printBackground:true,preferCSSPageSize:true});
const n=await p.evaluate(()=>document.querySelectorAll('.pg').length);
for(let i=0;i<n;i++){const el=(await p.$$('.pg'))[i];await el.screenshot({path:__dirname+`/out/pg${i+1}.png`});}
await b.close();})();
