// node render.js            -> board.mov (şəffaf tablo qatı, PNG kodek)
// node render.js --stills   -> stills/*.png
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const http = require('http');

const HERE = __dirname, FPS = 30;
fs.copyFileSync(path.join(HERE, '..', '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-ufuqi-ag.svg'), path.join(HERE, 'mark.svg'));
const TYPES = { '.svg': 'image/svg+xml', '.css': 'text/css', '.woff2': 'font/woff2', '.html': 'text/html' };
const srv = http.createServer((q, s) => {
  const f = path.join(HERE, decodeURIComponent(q.url.split('?')[0]));
  if (!fs.existsSync(f)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s);
}).listen(8765);

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('http://localhost:8765/anim.html');
  await pg.evaluate(async () => {
    await Promise.all(['600 56px "JetBrains Mono"', '500 23px Inter', '600 64px Inter', '400 58px "Cormorant Garamond"', 'italic 300 58px "Cormorant Garamond"'].map(f => document.fonts.load(f, 'Əə')));
    await new Promise(r => { const m = document.getElementById('mark'); m.complete ? r() : m.onload = r; });
  });
  const D = await pg.evaluate(() => window.DURATION);
  fs.writeFileSync(path.join(HERE, 'events.json'), JSON.stringify(await pg.evaluate(() => window.events())));
  const shot = () => pg.screenshot({ omitBackground: true, type: 'png' });
  if (process.argv.includes('--cover')) {
    await pg.evaluate(D => { window.COVER = true; window.render(D); }, D);
    fs.writeFileSync(path.join(HERE, 'cover-layer.png'), await shot());
  } else if (process.argv.includes('--stills')) {
    fs.mkdirSync(path.join(HERE, 'stills'), { recursive: true });
    for (const t of [1.5, 2.6, 4.0, 5.5, 6.8, 7.8, 9.0, 13.9]) {
      await pg.evaluate(t => window.render(t), t);
      fs.writeFileSync(path.join(HERE, 'stills', `t${t.toFixed(1)}.png`), await shot());
    }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
      '-c:v', 'qtrle', '-pix_fmt', 'argb', path.join(HERE, 'board.mov')], { stdio: ['pipe', 'inherit', 'inherit'] });
    const N = Math.round(D * FPS);
    for (let i = 0; i < N; i++) {
      await pg.evaluate(t => window.render(t), i / FPS);
      const buf = await shot();
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close(); console.log('ok');
})();
