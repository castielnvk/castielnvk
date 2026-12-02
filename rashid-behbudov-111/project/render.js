const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/carousel.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
const fs=require('fs');fs.mkdirSync(__dirname+'/out',{recursive:true});
for(let i=1;i<=9;i++){await p.locator('#s'+i).screenshot({path:`${__dirname}/out/rashid-behbudov-111_${String(i).padStart(2,'0')}.png`});}
await b.close();})();
