// Render anim.html frame by frame into an H.264 video, then mux the sound design.
// node render.js [--stills]   (python3 sfx.py writes sfx.wav first)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const FPS = 30;
const HERE = __dirname;
const stills = process.argv.includes('--stills');

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + path.join(HERE, 'anim.html'));
  await pg.evaluate(() => window.ready);
  const dur = await pg.evaluate(() => window.DURATION);
  const canvas = await pg.$('#c');

  if (stills) {
    fs.mkdirSync(path.join(HERE, 'stills'), { recursive: true });
    for (const t of [0.5, 2.9, 4.4, 6.6, 9.9, 11.6, 12.4, 13.3, 16.0]) {
      await pg.evaluate(t => window.render(t), t);
      await canvas.screenshot({ path: path.join(HERE, 'stills', `t${t.toFixed(1)}.png`) });
    }
    await b.close(); return;
  }

  const silent = path.join(HERE, 'video-silent.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.round(dur * FPS);
  for (let i = 0; i < N; i++) {
    await pg.evaluate(t => window.render(t), i / FPS);
    const buf = await canvas.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('frames', N);
})();
