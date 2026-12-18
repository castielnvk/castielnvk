// VELIZAR — «Vay Vay Vay» — 9:16 kinetic-typography lyric video (1080x1920, 30 fps), v2.
//   node render.js still OUTDIR t1 t2 ...   -> JPG stills
//   node render.js video F0 F1 OUT.mp4      -> frames [F0,F1) to H.264 (no audio)
//   node render.js info
const fs = require('fs'), path = require('path');
const { spawn } = require('child_process');
const C = require('./core');
const { W, H, FPS, DUR, P, clamp, lerp, smooth, hit, rgba, canvas, beatPulse, loud, tracked } = C;
const { S } = require('./scenes');
const L = require('./timing.json');

const ORDER = ['street', 'drops', 'glass', 'film', 'freeze', 'neon', 'mirror', 'tunnel', 'counter', 'map', 'heart', 'riser', 'drop',
  'grid', 'slam', 'page', 'vtunnel', 'eq', 'kaleido', 'street2', 'barrage'];
const SCENES = L.map((l, i) => ({ fn: S[ORDER[i]], name: ORDER[i], line: l, t0: i === 0 ? 0 : (i === 12 ? l.t - 0.02 : l.t - 0.3) }));
SCENES.push({ fn: S.outro, name: 'outro', line: null, t0: 48.3 });
SCENES.forEach((s, k) => { s.t1 = k + 1 < SCENES.length ? SCENES[k + 1].t0 : DUR + 1; s.idx = k; });
// transition per cut: whip (h/v), zoom-burn, glitch slices
const TRANS = ['whipL', 'zoom', 'whipU', 'glitch', 'whipR', 'zoom', 'whipD', 'glitch', 'whipL', 'zoom', 'whipU', 'glitch', 'flash',
  'whipR', 'glitch', 'zoom', 'whipU', 'glitch', 'whipL', 'zoom', 'glitch', 'flash'];

const main = canvas(), M = main.getContext('2d');
const SC = canvas(), SX = SC.getContext('2d');           // scene buffer
const A = canvas(), AX = A.getContext('2d'), B = canvas(), BX = B.getContext('2d'); // chroma buffers
const BL = canvas(W / 4, H / 4), BLX = BL.getContext('2d'); // bloom
const SCAN = (() => { const c = canvas(), x = c.getContext('2d'); x.fillStyle = 'rgba(0,0,0,0.5)'; for (let y = 0; y < H; y += 4) x.fillRect(0, y, W, 1.5); return c; })();
function sceneAt(t) { for (let k = SCENES.length - 1; k >= 0; k--) if (t >= SCENES[k].t0) return k; return 0; }

function hud(ctx, t, sc) {
  const a = 0.8 * smooth(0.3, 1.2, t) * (1 - smooth(48.0, 48.6, t)) * (sc.name === 'page' ? 0 : 1);
  if (a <= 0) return;
  const hk = sc.idx >= 12, ac = hk ? P.red : P.amber;
  ctx.save(); ctx.globalAlpha = a;
  ctx.fillStyle = rgba(P.cream, 0.85); tracked(ctx, 'VELIZAR', 70, 112, 'MonoB', 22, 6, 'left');
  ctx.fillStyle = ac; tracked(ctx, 'VAY VAY VAY', W - 70, 112, 'MonoB', 22, 6, 'right');
  ctx.fillStyle = rgba(P.cream, 0.2); ctx.fillRect(70, 132, W - 140, 1);
  // crop marks
  ctx.strokeStyle = rgba(P.cream, 0.35); ctx.lineWidth = 2;
  for (const [x, y, dx, dy] of [[40, 160, 1, 1], [W - 40, 160, -1, 1], [40, H - 160, 1, -1], [W - 40, H - 160, -1, -1]]) { ctx.beginPath(); ctx.moveTo(x + dx * 26, y); ctx.lineTo(x, y); ctx.lineTo(x, y + dy * 26); ctx.stroke(); }
  // vertical rail
  ctx.save(); ctx.translate(46, H / 2); ctx.rotate(-Math.PI / 2); ctx.fillStyle = rgba(P.cream, 0.35); tracked(ctx, 'BAKI · GECƏ · 103 BPM · LYRIC VIDEO', 0, 0, 'Mono', 15, 5, 'center'); ctx.restore();
  // live waveform (last 3 s of real audio)
  const y0 = H - 150; ctx.strokeStyle = rgba(ac, 0.7); ctx.lineWidth = 2; ctx.beginPath();
  for (let i = 0; i <= 120; i++) { const tt = t - 3 + i * 0.025, v = tt < 0 ? 0 : loud(tt); const x = 70 + (i / 120) * (W - 140); ctx.moveTo(x, y0 - v * 26); ctx.lineTo(x, y0 + v * 26); }
  ctx.stroke();
  ctx.fillStyle = rgba(P.cream, 0.18); ctx.fillRect(70, H - 112, W - 140, 2);
  ctx.fillStyle = ac; ctx.fillRect(70, H - 113, (W - 140) * (t / DUR), 4);
  ctx.fillStyle = rgba(P.cream, 0.65);
  tracked(ctx, `${String(Math.floor(t / 60)).padStart(2, '0')}:${String(Math.floor(t % 60)).padStart(2, '0')}.${String(Math.floor((t % 1) * 30)).padStart(2, '0')}`, 70, H - 74, 'Mono', 20, 3, 'left');
  tracked(ctx, sc.line ? `${String(sc.idx + 1).padStart(2, '0')} / 21` : '— / 21', W / 2, H - 74, 'Mono', 20, 3, 'center');
  tracked(ctx, sc.idx < 11 ? 'I · GECƏ' : 'II · VAY', W - 70, H - 74, 'Mono', 20, 3, 'right');
  ctx.restore();
}

function chroma(amt) { // split R / GB channels horizontally
  if (amt < 0.6) return;
  AX.globalCompositeOperation = 'copy'; AX.drawImage(main, 0, 0); AX.globalCompositeOperation = 'multiply'; AX.fillStyle = '#ff0000'; AX.fillRect(0, 0, W, H);
  BX.globalCompositeOperation = 'copy'; BX.drawImage(main, 0, 0); BX.globalCompositeOperation = 'multiply'; BX.fillStyle = '#00ffff'; BX.fillRect(0, 0, W, H);
  M.save(); M.globalCompositeOperation = 'copy'; M.drawImage(B, -amt, 0); M.globalCompositeOperation = 'lighter'; M.drawImage(A, amt, 0); M.restore();
}

function renderFrame(t) {
  const k = sceneAt(t), sc = SCENES[k];
  const s = { t, t0: sc.t0, t1: sc.t1, lt: t - sc.t0, d: sc.t1 - sc.t0, idx: k, line: sc.line, words: sc.line ? sc.line.words : [], fx: { ca: 0 } };
  s.u = clamp(s.lt / s.d);
  SX.setTransform(1, 0, 0, 1, 0, 0); SX.globalAlpha = 1; SX.globalCompositeOperation = 'source-over'; SX.shadowBlur = 0; SX.filter = 'none';
  SX.fillStyle = '#000'; SX.fillRect(0, 0, W, H);
  const hook = (t >= 27.7 && t < 48.3) || t >= 50.6;
  const z = 1 + (hook ? 0.025 * beatPulse(t, 8) : 0.012 * Math.sin(t * 0.7));
  const shx = hook ? Math.sin(t * 91) * 6 * beatPulse(t, 12) : 0, weave = Math.sin(t * 13) * 0.8;
  SX.save(); SX.translate(W / 2 + shx, H / 2 + weave); SX.scale(z, z); SX.translate(-W / 2, -H / 2); sc.fn(SX, s); SX.restore();

  // composite scene with the cut transition
  M.save(); M.globalCompositeOperation = 'source-over'; M.globalAlpha = 1; M.fillStyle = '#000'; M.fillRect(0, 0, W, H);
  const tr = k > 0 ? TRANS[(k - 1) % TRANS.length] : 'none', p = clamp(s.lt / 0.22), e = 1 - Math.pow(1 - p, 3);
  if (p < 1 && tr.startsWith('whip')) {
    const dir = { whipL: [-1, 0], whipR: [1, 0], whipU: [0, -1], whipD: [0, 1] }[tr], off = (1 - e) * 420;
    for (let g = 4; g >= 0; g--) { M.globalAlpha = g ? 0.22 : 1; M.drawImage(SC, dir[0] * (off + g * 60 * (1 - e)), dir[1] * (off + g * 60 * (1 - e))); }
  } else if (p < 1 && tr === 'zoom') {
    const zz = lerp(1.35, 1, e); M.translate(W / 2, H / 2); M.scale(zz, zz); M.translate(-W / 2, -H / 2); M.drawImage(SC, 0, 0); M.setTransform(1, 0, 0, 1, 0, 0);
    M.globalCompositeOperation = 'lighter'; M.fillStyle = rgba(P.sodium, 0.22 * Math.pow(1 - e, 2)); M.fillRect(0, 0, W, H);
  } else if (p < 1 && tr === 'glitch') {
    M.drawImage(SC, 0, 0); const r = C.rng(Math.floor(t * 60));
    for (let i = 0; i < 9; i++) { const y = Math.floor(r() * H), h = 20 + r() * 120, dx = (r() - 0.5) * 300 * (1 - e); M.drawImage(SC, 0, y, W, h, dx, y, W, h); }
    s.fx.ca = Math.max(s.fx.ca, 18 * (1 - e));
  } else M.drawImage(SC, 0, 0);
  M.restore();
  if (k > 0 && (tr === 'flash' || tr === 'zoom')) { const f = hit(t, sc.t0, 10); if (f > 0.02) { M.save(); M.globalCompositeOperation = 'lighter'; M.fillStyle = rgba(k >= 12 ? P.red : P.amber, 0.18 * f); M.fillRect(0, 0, W, H); M.restore(); } }

  // bloom (quarter-res blur, added back)
  BLX.globalCompositeOperation = 'copy'; BLX.filter = 'blur(10px)'; BLX.drawImage(main, 0, 0, W / 4, H / 4); BLX.filter = 'none';
  M.save(); M.globalCompositeOperation = 'lighter'; M.globalAlpha = hook ? 0.55 : 0.42; M.drawImage(BL, 0, 0, W, H); M.restore();
  // light leaks drifting across the frame
  M.save(); M.globalCompositeOperation = 'screen';
  for (const [ph, col, sp] of [[0, P.sodium, 0.11], [2.1, hook ? P.red : P.mint, 0.07]]) {
    const lx = W * (0.5 + 0.7 * Math.sin(t * sp * 6 + ph)), ly = H * (0.5 + 0.6 * Math.cos(t * sp * 4 + ph * 1.7)), a = 0.10 + 0.06 * Math.sin(t * 0.9 + ph) + (hook ? 0.08 * beatPulse(t, 5) : 0);
    const g = M.createRadialGradient(lx, ly, 0, lx, ly, 900); g.addColorStop(0, rgba(col, a)); g.addColorStop(1, rgba(col, 0)); M.fillStyle = g; M.fillRect(0, 0, W, H);
  }
  M.restore();
  // chromatic aberration on impacts and hook beats
  chroma(s.fx.ca + (hook ? 4 * beatPulse(t, 10) : 0));
  if (hook) { M.save(); M.globalAlpha = 0.12; M.drawImage(SCAN, 0, 0); M.restore(); }
  M.save(); M.globalCompositeOperation = 'overlay'; M.globalAlpha = 0.18; M.drawImage(C.GRAIN[Math.floor(t * FPS) % 4], 0, 0, W, H); M.restore();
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
