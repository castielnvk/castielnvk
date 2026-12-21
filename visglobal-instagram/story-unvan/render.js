// Location story: node render.js [--stills]  -> video-silent.mp4 (then see README for the audio mux)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const HERE = __dirname, FPS = 30;
const stills = process.argv.includes('--stills');
const at = process.argv.find(a => a.startsWith('--at='));

const server = http.createServer((req, res) => {
  const p = path.join(HERE, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(HERE) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  const ext = path.extname(p);
  res.writeHead(200, { 'Content-Type': { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' }[ext] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
}).listen(0);

(async () => {
  const port = server.address().port;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1, ignoreHTTPSErrors: true });
  const pg = await ctx.newPage();
  pg.on('console', m => { if (m.type() === 'error') console.error('page:', m.text()); });
  await pg.goto(`http://127.0.0.1:${port}/anim.html`);
  await pg.evaluate(() => window.ready);
  const dur = await pg.evaluate(() => window.DURATION);
  const shot = () => pg.screenshot({ type: 'jpeg', quality: 93 });

  if (stills || at) {
    fs.mkdirSync(path.join(HERE, 'stills'), { recursive: true });
    const ts = at ? at.slice(5).split(',').map(Number) : [0.6, 2.0, 3.4, 4.6, 5.2, 6.0, 7.0, 9.3];
    // walk the timeline in order so the one-time building grab happens as in the video
    for (let t = 0, i = 0; i < ts.length; t += 1 / FPS) {
      if (t + 1e-6 >= ts[i]) { await pg.evaluate(t => window.render(t), ts[i]); fs.writeFileSync(path.join(HERE, 'stills', `t${ts[i].toFixed(1)}.jpg`), await shot()); i++; }
      else if (t > 4.2 && t < 4.4) await pg.evaluate(t => window.render(t), t);
    }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path.join(HERE, 'video-silent.mp4')], { stdio: ['pipe', 'inherit', 'inherit'] });
    const N = Math.round(dur * FPS);
    for (let i = 0; i < N; i++) {
      await pg.evaluate(t => window.render(t), i / FPS);
      const buf = await shot();
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 30 === 0) process.stdout.write(`${i}/${N} `);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); server.close();
})();
