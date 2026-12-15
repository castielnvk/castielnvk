const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const v of ['A','B','C','D']){const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
p.on('pageerror',e=>console.log(v,e.message));
await p.goto('file://'+__dirname+'/v.html?v='+v);await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(300);
await p.screenshot({path:`${__dirname}/v_${v}.png`});await p.close();}
await b.close();})();
