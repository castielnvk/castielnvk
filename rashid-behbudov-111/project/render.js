const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:10800,height:1350},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/pano.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.locator('#pano').screenshot({path:__dirname+'/pano.png'});await b.close();})();
