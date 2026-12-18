// VELIZAR — «Vay Vay Vay» — 9:16 kinetic-typography lyric video (1080x1920, 30 fps).
//   node render.js still OUTDIR t1 t2 ...   -> JPG stills
//   node render.js video F0 F1 OUT.mp4      -> frames [F0,F1) to H.264 (no audio)
//   node render.js info
const fs = require('fs'), path = require('path');
const { spawn } = require('child_process');
const C = require('./core');
const { W, H, FPS, DUR, P, clamp, smooth, hit, rgba, canvas, beatPulse, tracked, up } = C;
const { S } = require('./scenes');
const L = require('./timing.json');

const ORDER = ['street', 'drops', 'glass', 'film', 'freeze', 'neon', 'mirror', 'tunnel', 'counter', 'map', 'heart', 'riser', 'drop',
  'grid', 'slam', 'page', 'vtunnel', 'eq', 'kaleido', 'street2', 'barrage'];
const SCENES = L.map((l, i) => ({ fn: S[ORDER[i]], name: ORDER[i], line: l, t0: i === 0 ? 0 : (i === 12 ? l.t - 0.02 : l.t - 0.3) }));
SCENES.push({ fn: S.outro, name: 'outro', line: null, t0: 48.3 });
SCENES.forEach((s, k) => { s.t1 = k + 1 < SCENES.length ? SCENES[k + 1].t0 : DUR + 1; s.idx = k; });

const main = canvas(), M = main.getContext('2d');
function sceneAt(t) { for (let k = SCENES.length - 1; k >= 0; k--) if (t >= SCENES[k].t0) return k; return 0; }

function hud(ctx, t, sc) {
  const a = 0.75 * smooth(0.3, 1.2, t) * (1 - smooth(48.0, 48.6, t));
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = rgba(P.cream, 0.75);
  tracked(ctx, 'VELIZAR', 70, 110, 'InterM', 22, 8, 'left');
  ctx.fillStyle = rgba(P.amber, 0.9); tracked(ctx, 'VAY VAY VAY', W - 70, 110, 'InterM', 22, 8, 'right');
  ctx.fillStyle = rgba(P.cream, 0.18); ctx.fillRect(70, 132, W - 140, 1);
  // bottom: progress + chapter
  ctx.fillStyle = rgba(P.cream, 0.18); ctx.fillRect(70, H - 120, W - 140, 2);
  ctx.fillStyle = sc.idx >= 12 ? P.red : P.amber; ctx.fillRect(70, H - 121, (W - 140) * (t / DUR), 4);
  ctx.fillStyle = rgba(P.cream, 0.55);
  const mm = Math.floor(t / 60), ss = Math.floor(t % 60);
  tracked(ctx, `${String(mm).padStart(2, '0')}:${String(ss).padStart(2, '0')}`, 70, H - 78, 'InterM', 20, 6, 'left');
  tracked(ctx, sc.idx < 11 ? 'I · GECƏ' : 'II · VAY', W - 70, H - 78, 'InterM', 20, 6, 'right');
  ctx.restore();
}

function renderFrame(t) {
  const k = sceneAt(t), sc = SCENES[k];
  const s = { t, t0: sc.t0, t1: sc.t1, lt: t - sc.t0, d: sc.t1 - sc.t0, idx: k, line: sc.line, words: sc.line ? sc.line.words : [] };
  s.u = clamp(s.lt / s.d);
  M.save(); M.globalAlpha = 1; M.globalCompositeOperation = 'source-over'; M.filter = 'none'; M.shadowBlur = 0;
  M.fillStyle = '#000'; M.fillRect(0, 0, W, H);
  // camera: gentle drift in verses, beat punch-ins in the hook
  const hook = t >= 27.7 && t < 48.3 || t >= 50.6;
  const cut = hit(t, sc.t0, 10);
  const z = 1 + (hook ? 0.025 * beatPulse(t, 8) : 0) + 0.035 * cut;
  const shx = hook ? Math.sin(t * 91) * 6 * beatPulse(t, 12) : 0;
  M.translate(W / 2 + shx, H / 2); M.scale(z, z); M.translate(-W / 2, -H / 2);
  // fade the outgoing line just before the hard cut
  sc.fn(M, s);
  M.restore();
  // cut flash (amber in the verse, red in the hook)
  if (k > 0 && cut > 0.02) { M.save(); M.globalCompositeOperation = 'lighter'; M.fillStyle = rgba(k >= 12 ? P.red : P.amber, 0.22 * cut); M.fillRect(0, 0, W, H); M.restore(); }
  // finishing: grain, vignette, HUD, fades
  M.save(); M.globalCompositeOperation = 'overlay'; M.globalAlpha = 0.16; M.drawImage(C.GRAIN[Math.floor(t * FPS) % 4], 0, 0, W, H); M.restore();
  M.drawImage(C.VIG, 0, 0);
  hud(M, t, sc);
  const fo = smooth(DUR - 0.9, DUR - 0.1, t), fi = 1 - smooth(0, 0.6, t);
  if (fo > 0 || fi > 0) { M.fillStyle = `rgba(0,0,0,${Math.max(fo, fi)})`; M.fillRect(0, 0, W, H); }
}

const [, , mode, ...args] = require.main === module ? process.argv : [];
if (mode === 'still') {
  const out = args[0]; fs.mkdirSync(out, { recursive: true });
  for (const ts of args.slice(1)) { const t = parseFloat(ts); renderFrame(t); fs.writeFileSync(path.join(out, `f_${t.toFixed(2).padStart(6, '0')}.jpg`), main.toBuffer('image/jpeg', 88)); }
} else if (mode === 'video') {
  const f0 = parseInt(args[0]), f1 = parseInt(args[1]), outp = args[2];
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', outp], { stdio: ['pipe', 'inherit', 'inherit'] });
  let f = f0; const t0 = Date.now();
  (function next() {
    while (f < f1) {
      renderFrame(f / FPS);
      const buf = Buffer.from(M.getImageData(0, 0, W, H).data.buffer); f++;
      if (f % 150 === 0) process.stderr.write(`[${f0}-${f1}] ${f} ${((Date.now() - t0) / 1000).toFixed(0)}s\n`);
      if (!ff.stdin.write(buf)) { ff.stdin.once('drain', next); return; }
    }
    ff.stdin.end();
  })();
} else if (mode === 'info') {
  SCENES.forEach((s) => console.log(s.idx, s.name, s.t0.toFixed(2), s.t1.toFixed(2), s.line ? s.line.text : ''));
}
module.exports = { renderFrame, SCENES, main };
void up;
