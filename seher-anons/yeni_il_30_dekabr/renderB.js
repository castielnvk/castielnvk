const {chromium}=require('playwright');(async()=>{const list=process.argv[2]==='part'?[...Array(360).keys()].map(x=>x+1).filter(x=>x%+process.argv[4]==+process.argv[3]):process.argv[2].split(',').map(Number);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`file://${process.cwd()}/bayram.html`);
await p.evaluate(async()=>{await Promise.allSettled([...document.fonts].map(f=>f.load()));await document.fonts.ready});await p.evaluate(()=>setT(5,5));await p.waitForTimeout(300);
for(const i of list){await p.evaluate(([t,i])=>setT(t,i),[(i-1)/24,i]);await p.screenshot({path:`out/B/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:96})}await b.close()})();
