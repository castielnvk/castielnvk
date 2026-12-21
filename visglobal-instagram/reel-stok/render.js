// Stock-footage reel: cut the Pexels clips per edl.json into 1080x1920 frames, draw overlays in anim.html, encode.
// node render.js [--stills]     (python3 music.py writes music.wav; mux step is in README)
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const HERE = __dirname;
const EDL = JSON.parse(fs.readFileSync(path.join(HERE, 'edl.json')));
const FPS = EDL.fps;
const FR = path.join(HERE, 'frames');
const stills = process.argv.includes('--stills');

function extract() {
  fs.mkdirSync(FR, { recursive: true });
  for (const s of EDL.segments) {
    const dir = path.join(FR, s.clip);
    const n = Math.round(s.len * FPS);
    if (fs.existsSync(dir) && fs.readdirSync(dir).length >= n) continue;
    fs.mkdirSync(dir, { recursive: true });
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(s.src), '-i', path.join(HERE, 'clips', s.clip + '.mp4'),
      '-vf', `fps=${FPS},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920`,
      '-frames:v', String(n), '-q:v', '2', path.join(dir, '%04d.jpg')]);
  }
}
function at(t) {
  const s = [...EDL.segments].reverse().find(x => t >= x.at - 1e-6);
  const dir = path.join(FR, s.clip), files = fs.readdirSync(dir).length;
  const i = Math.min(files, Math.floor((t - s.at) * FPS + 1e-6) + 1);
  return { seg: s, url: 'file://' + path.join(dir, String(i).padStart(4, '0') + '.jpg') };
}

(async () => {
  extract();
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + path.join(HERE, 'anim.html'));
  await pg.evaluate(() => window.ready);
  const canvas = await pg.$('#c');
  const draw = async t => { const { seg, url } = at(t); await pg.evaluate(([t, url, seg]) => window.render(t, url, seg), [t, url, seg]); };

  if (stills) {
    fs.mkdirSync(path.join(HERE, 'stills'), { recursive: true });
    for (const t of [1.2, 2.5, 4.8, 6.5, 8.2, 9.8, 12.9, 15.3, 16.4, 18.0, 19.5, 21.4]) {
      await draw(t);
      await canvas.screenshot({ path: path.join(HERE, 'stills', `t${t.toFixed(1)}.jpg`), type: 'jpeg', quality: 85 });
    }
    await b.close(); return;
  }
  const silent = path.join(HERE, 'video-silent.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.round(EDL.duration * FPS);
  for (let i = 0; i < N; i++) {
    await draw(i / FPS);
    const buf = await canvas.screenshot({ type: 'jpeg', quality: 94 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('frames', N);
})();
