// node render.js [--stills] -> video-silent.mp4
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path'), http = require('http');
const HERE = __dirname, FPS = 30;
fs.copyFileSync(path.join(HERE, '..', '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-ufuqi-ag.svg'), path.join(HERE, 'logo.svg'));
const TYPES = { '.svg': 'image/svg+xml', '.css': 'text/css', '.woff2': 'font/woff2', '.html': 'text/html', '.json': 'application/json' };
const srv = http.createServer((q, s) => { const f = path.join(HERE, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s); }).listen(8766);
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('http://localhost:8766/anim.html'); await pg.evaluate(() => window.ready);
  const cv = await pg.$('#c');
  if (process.argv.includes('--stills')) {
    fs.mkdirSync(path.join(HERE, 'stills'), { recursive: true });
    for (const t of [0.8, 2.6, 5.8, 6.3, 6.8, 8.0, 9.4, 10.5, 11.2, 12.6, 13.6, 15.5]) { await pg.evaluate(t => window.render(t), t); await cv.screenshot({ path: path.join(HERE, 'stills', `t${t.toFixed(1)}.jpg`), type: 'jpeg', quality: 85 }); }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path.join(HERE, 'video-silent.mp4')], { stdio: ['pipe', 'inherit', 'inherit'] });
    const N = Math.round(17 * FPS);
    for (let i = 0; i < N; i++) { await pg.evaluate(t => window.render(t), i / FPS); const buf = await cv.screenshot({ type: 'jpeg', quality: 95 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close(); console.log('ok');
})();
