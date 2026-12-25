// node render.js [--stills t,t,..]  src/sehne-1-2.mp4 + edl.json -> video-silent.mp4
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),path=require('path'),http=require('http');
process.chdir(__dirname);const {fps,seg}=JSON.parse(fs.readFileSync('edl.json'));
if(!fs.existsSync('frames')){fs.mkdirSync('frames');execFileSync('ffmpeg',['-v','error','-i','src/sehne-1-2.mp4','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:.45','-q:v','2','frames/%04d.jpg']);execFileSync('ffmpeg',['-v','error','-i','src/sehne-3.mp4','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:.45','-q:v','2','-start_number','481','frames/%04d.jpg'])}
const list=[];let acc=0;for(const [k,a,b] of seg){const len=k=='p'?b-a:b,n0=Math.round(acc*fps);acc+=len;const n=Math.round(acc*fps)-n0;for(let i=0;i<n;i++)list.push(Math.min(720,Math.round(k=='p'?a*fps+i:a*fps)+1))}
const srv=http.createServer((q,s)=>{const f=path.join(__dirname,q.url.split('?')[0]);if(!fs.existsSync(f)){s.writeHead(404);return s.end()}s.writeHead(200,{'Content-Type':f.endsWith('.html')?'text/html':f.endsWith('.svg')?'image/svg+xml':'image/jpeg'});fs.createReadStream(f).pipe(s)}).listen(8768);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8768/anim.html');await p.evaluate(()=>window.ready);
const draw=i=>p.evaluate(([t,u])=>window.render(t,u),[i/fps,`/frames/${String(list[i]).padStart(4,'0')}.jpg`]);const A=process.argv.indexOf('--stills');
if(process.argv[2]=='--cover'){await p.evaluate(()=>window.cover('/frames/0074.jpg'));await p.screenshot({path:'../posts/08-saxta-baba-reels-cover.png'})}
else if(A>0){fs.mkdirSync('stills',{recursive:true});let k=0;for(const t of process.argv[A+1].split(',')){await draw(Math.min(list.length-1,Math.round(t*fps)));await p.screenshot({path:`stills/${String(k++).padStart(2,'0')}.jpg`,type:'jpeg'})}}
else{const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','video-silent.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<list.length;i++){await draw(i);if(!ff.stdin.write(await p.screenshot({type:'jpeg',quality:95})))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close();srv.close();console.log('kadr',list.length,'san',(list.length/fps).toFixed(2))})();
