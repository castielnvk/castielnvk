const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const h of [1350,1920]){const p=await b.newPage({viewport:{width:1080,height:h},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/poster.html?h='+h);await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(300);
await p.screenshot({path:`${__dirname}/p_${h}.png`});await p.close();}
await b.close();})();
