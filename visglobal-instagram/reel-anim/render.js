// node render.js            -> video-silent.mp4 + events.json
// node render.js --stills   -> stills/*.png
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const http = require('http');

const HERE = __dirname, FPS = 30;
fs.copyFileSync(path.join(HERE, '..', '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-yazi-ag.svg'), path.join(HERE, 'mark.svg'));
const srv = http.createServer((q, s) => {
  const f = path.join(HERE, decodeURIComponent(q.url.split('?')[0]));
  if (!fs.existsSync(f)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'Content-Type': f.endsWith('.svg') ? 'image/svg+xml' : 'text/html' }); fs.createReadStream(f).pipe(s);
}).listen(8765);

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('http://localhost:8765/anim.html');
  await pg.evaluate(async () => {
    await Promise.all(['700 58px "JetBrains Mono"', '600 25px Inter', '400 40px Inter', '600 64px "Inter Display"'].map(f => document.fonts.load(f)));
    await new Promise(r => { const m = document.getElementById('mark'); m.complete ? r() : m.onload = r; });
  });
  const D = await pg.evaluate(() => window.DURATION);
  fs.writeFileSync(path.join(HERE, 'events.json'), JSON.stringify(await pg.evaluate(() => window.events())));
  if (process.argv.includes('--stills')) {
    fs.mkdirSync(path.join(HERE, 'stills'), { recursive: true });
    for (const t of [0.3, 1.2, 2.0, 3.0, 4.0, 5.2, 6.2, 7.2, 9.0, 13.9]) {
      await pg.evaluate(t => window.render(t), t);
      await pg.screenshot({ path: path.join(HERE, 'stills', `t${t.toFixed(1)}.png`) });
    }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path.join(HERE, 'video-silent.mp4')], { stdio: ['pipe', 'inherit', 'inherit'] });
    const N = Math.round(D * FPS);
    for (let i = 0; i < N; i++) {
      await pg.evaluate(t => window.render(t), i / FPS);
      const buf = await pg.screenshot({ type: 'jpeg', quality: 95 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close(); console.log('ok');
})();
