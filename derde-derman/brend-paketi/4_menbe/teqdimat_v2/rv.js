const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>console.log(e.message));
const shot=async(url,out,transp)=>{await p.goto('file://'+__dirname+'/'+url);await p.waitForFunction(()=>window.done===true);await p.waitForTimeout(200);await p.screenshot({path:__dirname+'/out/'+out,omitBackground:!!transp});};
for(const t of ['bug','lt_aparici','lt_qonaq','movzu','split'])await shot('vmix.html?t='+t,t+'.png',1);
for(const t of ['fasile','baslangic'])await shot('vmix.html?t='+t,t+'.png',0);
for(const t of ['lt_aparici','lt_qonaq','movzu','baslangic'])await shot('vmix.html?t='+t+'&blank=1',t+'_bos.png',t!=='baslangic');
for(const m of ['two','l','r'])await shot('bd.html?m='+m,'bd_'+m+'.png',0);
await b.close();})();
