// node render.js [--stills] -> text.mov (şəffaf yazı qatı) ; --stills: base.mp4 üstündə yoxlama kadrları
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path'), http = require('http');
const HERE = __dirname, FPS = 30, D = 18.3;
fs.copyFileSync(path.join(HERE, '..', '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-ufuqi-ag.svg'), path.join(HERE, 'logo.svg'));
const TYPES = { '.svg': 'image/svg+xml', '.css': 'text/css', '.woff2': 'font/woff2', '.html': 'text/html' };
const srv = http.createServer((q, s) => { const f = path.join(HERE, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s); }).listen(8767);
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('http://localhost:8767/text.html'); await pg.evaluate(() => window.ready);
  const shot = () => pg.screenshot({ omitBackground: true, type: 'png' });
  if (process.argv.includes('--stills')) {
    const dir = path.join(HERE, 'stills'); fs.mkdirSync(dir, { recursive: true });
    for (const t of [1.5, 2.6, 3.9, 5.6, 7.6, 9.0, 9.9, 10.9, 12.6, 13.3, 14.6, 17]) {
      await pg.evaluate(t => window.render(t), t); fs.writeFileSync(path.join(dir, 'l.png'), await shot());
      execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t), '-i', path.join(HERE, 'base.mp4'), '-i', path.join(dir, 'l.png'), '-filter_complex', 'overlay', '-frames:v', '1', path.join(dir, `t${t.toFixed(1)}.jpg`)]);
    }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-', '-c:v', 'qtrle', '-pix_fmt', 'argb', path.join(HERE, 'text.mov')], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < Math.round(D * FPS); i++) { await pg.evaluate(t => window.render(t), i / FPS); const buf = await shot(); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close(); console.log('ok');
})();
