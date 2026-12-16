const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const m of ['two','l','r']){await p.goto('file://'+__dirname+'/bd.html?m='+m);await p.waitForFunction(()=>window.done===true);await p.screenshot({path:__dirname+'/out/bd_'+m+'.png'});}
await b.close();})();
