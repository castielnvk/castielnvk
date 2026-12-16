// İlgara Kazımova — «İndi bilirsən» — cinematic lyric video, concept «Göy işıq» (1920x1080, 30 fps).
// Usage:
//   node render.js still OUTDIR t1 t2 ...   -> PNG stills
//   node render.js video F0 F1 OUT.mp4      -> frames [F0,F1) to H.264 (no audio)
//   node render.js info
const fs = require('fs'), path = require('path');
const { spawn } = require('child_process');
const C = require('./core');
const { W, H, FPS, TAU, P, clamp, lerp, smooth, eOut, eIO, rng, rgba, up, canvas } = C;
const S1 = require('./scenes1'), S2 = require('./scenes2');
const LINES = require('./timing.json');
const DURATION = 202.2;

// ------------------------------------------------------------------ scene timeline
const MAP = [S1.citySound, S1.callDecline, S1.crowdUmbrellas, S1.moonLeaves, S1.eqCity, S1.missedStack, S1.plaza, S1.bookChapter,
  S1.coffeeCold, S1.timeMelts, S1.navMap, S1.threadSnap, S1.release, S1.breathe, S1.heartMonitor, S1.emptyCup,
  S2.hookType, S2.hookVoid, S2.hookSeen,
  S2.tunnel, S2.lifeLine, S2.windows, S2.projector,
  S1.coffeeCold, S1.timeMelts, S1.navMap, S1.threadSnap, S1.release, S1.breathe, S1.heartMonitor, S1.emptyCup,
  S2.finalPhone, S2.screenOff, S2.finale];
const CHAPTER = { v1: 'I · GECƏ', v1b: 'I · GECƏ', ch: 'II · QƏHVƏ', hook: 'III · MESAJ', bridge: 'IV · EKRAN', v2: 'V · XUMAR', ch2: 'VI · SOYUQ', hook2: 'VII · SÜKUT' };
const SCENES = [{ fn: S1.intro, t0: 0, sec: 'intro' }];
LINES.forEach((l, i) => {
  const prevEnd = i ? LINES[i - 1].end : 0;
  let t0 = clamp(prevEnd - 0.1, l.t - 0.6, l.t - 0.25);
  if (i === 0) t0 = l.t - 0.6;
  if (i === 19) { SCENES.push({ fn: S2.bridge, t0: LINES[18].end + 0.9, sec: 'bridge' }); t0 = l.t - 0.6; }
  SCENES.push({ fn: MAP[i], t0, line: l, alt: l.sec === 'ch2', sec: l.sec });
});
SCENES.forEach((s, k) => { s.t1 = k + 1 < SCENES.length ? SCENES[k + 1].t0 : DURATION + 1; s.idx = k; });
const TR = 0.35; // half-length of the cross-dissolve

// ------------------------------------------------------------------ lyric typography
const mc = canvas().getContext('2d');
const meas = (font, s) => { mc.font = font; return mc.measureText(s).width; };
const clean = (s) => s.replace(/[.,!?;…]+$/u, '');
function splitBig(line) {
  const ws = line.words; const ci = ws.findIndex((w) => w.text.endsWith(':'));
  if (ci >= 0) return ci + 1;
  const last = clean(ws[ws.length - 1].text);
  return ws.length - (last.length <= 4 && ws.length > 1 ? 2 : 1);
}
const SMALL = { font: 'InterL', size: 34, track: 12 };
function layout(line, spec) {
  const key = line.i + '|' + JSON.stringify(spec); if (layout.c[key]) return layout.c[key];
  const ws = line.words.map((w) => ({ ...w, txt: clean(w.text) }));
  const k = spec.allBig ? 0 : splitBig(line);
  const rows = [];
  const small = ws.slice(0, k), big = ws.slice(k);
  const maxW = spec.w || 900;
  if (small.length) {
    // tracked caps row(s)
    const font = `${SMALL.size}px ${SMALL.font}`, sp = meas(font, ' ') + SMALL.track * 2;
    let row = [], wsum = 0;
    const flush = () => { if (row.length) rows.push({ kind: 'small', items: row, font, size: SMALL.size, w: wsum - sp }); row = []; wsum = 0; };
    small.forEach((w) => {
      const t = up(w.txt), chars = [...t], ww = chars.reduce((a, ch) => a + meas(font, ch) + SMALL.track, 0);
      if (wsum + ww > maxW && row.length) flush();
      row.push({ w, chars, font, track: SMALL.track, ww }); wsum += ww + sp;
    });
    flush();
  }
  if (big.length) {
    let size = spec.allBig ? 200 : 168;
    const txt = big.map((w) => w.txt).join(' ');
    const tw = meas(`${size}px CorLI`, txt); if (tw > maxW) size = Math.floor((size * maxW) / tw);
    const font = `${size}px CorLI`, sp = meas(font, ' ');
    const items = big.map((w) => ({ w, chars: [...w.txt], font, track: 0, ww: meas(font, w.txt) }));
    rows.push({ kind: 'big', items, font, size, w: items.reduce((a, it) => a + it.ww, 0) + sp * (items.length - 1) });
  }
  // vertical stacking
  let y = 0;
  rows.forEach((r, i) => { y += r.kind === 'small' ? (i ? 56 : 0) : (i ? r.size * 0.98 : r.size * 0.72); r.base = y; });
  // per-char x positions
  rows.forEach((r) => {
    const sp = r.kind === 'small' ? meas(r.font, ' ') + SMALL.track * 2 : meas(r.font, ' ');
    let x = spec.align === 'center' ? -r.w / 2 : 0;
    r.items.forEach((it) => {
      it.cx = []; let acc = x;
      it.chars.forEach((ch) => { it.cx.push(acc); acc += meas(it.font, ch) + it.track; });
      it.x = x; x += it.ww + sp;
    });
  });
  const out = { rows, height: y };
  layout.c[key] = out; return out;
}
layout.c = {};

const TXT = canvas(), tx = TXT.getContext('2d');
const GLW = canvas(W / 2, H / 2), gx = GLW.getContext('2d');
function drawLyric(ctx, sc, spec, t) {
  if (!spec || !sc.line) return;
  const line = sc.line, L = layout(line, spec);
  let outP = smooth(sc.t1 - 0.45, sc.t1 + 0.05, t);
  if (spec.until) outP = Math.max(outP, smooth(spec.until - 0.6, spec.until, t));
  if (t < line.t || outP >= 1) return;
  tx.clearRect(0, 0, W, H);
  tx.save();
  tx.translate(spec.x, spec.y - L.height / 2 + 40 - outP * 24);
  if (spec.wobble) tx.rotate(Math.sin(t * 1.3) * 0.02);
  // dark plate for busy backgrounds
  let any = false;
  L.rows.forEach((r) => {
    r.items.forEach((it) => {
      const w = it.w, n = it.chars.length;
      const dur = clamp((w.e - w.t) * 0.85, 0.14, 0.9);
      it.chars.forEach((ch, j) => {
        const tj = w.t + (j / n) * dur, a = eOut((t - tj) / 0.24);
        if (a <= 0) return; any = true;
        const al = a * (1 - outP);
        const yo = (1 - a) * (r.kind === 'big' ? 26 : 14);
        const sp = outP * 10 * (j - n / 2);
        tx.font = it.font; tx.fillStyle = r.kind === 'big' ? rgba(P.white, al) : rgba(P.ice, al * 0.88);
        if (spec.ghost && r.kind === 'big') {
          const off = 8 + 6 * Math.sin(t * 2.1);
          tx.fillStyle = rgba(P.azure, al * 0.35); tx.fillText(ch, it.cx[j] - off + sp, r.base + yo);
          tx.fillStyle = rgba(P.cyan, al * 0.35); tx.fillText(ch, it.cx[j] + off + sp, r.base + yo);
          tx.fillStyle = rgba(P.white, al);
        }
        tx.fillText(ch, it.cx[j] + sp, r.base + yo);
      });
    });
  });
  tx.restore();
  if (!any) return;
  if (spec.plate) {
    const yy = spec.y - L.height / 2 + 40 + L.height / 2 - 30;
    const g = ctx.createLinearGradient(0, yy - 220, 0, yy + 200); g.addColorStop(0, 'rgba(1,3,8,0)'); g.addColorStop(0.5, `rgba(1,3,8,${spec.plate * (1 - outP)})`); g.addColorStop(1, 'rgba(1,3,8,0)');
    ctx.fillStyle = g; ctx.fillRect(0, yy - 220, W, 420);
  }
  // cyan glow (half-res)
  gx.clearRect(0, 0, W / 2, H / 2); gx.globalCompositeOperation = 'source-over'; gx.drawImage(TXT, 0, 0, W / 2, H / 2);
  gx.globalCompositeOperation = 'source-in'; gx.fillStyle = P.azure; gx.fillRect(0, 0, W / 2, H / 2); gx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.filter = 'blur(10px)'; ctx.globalAlpha = 0.9; ctx.drawImage(GLW, 0, 0, W, H);
  ctx.filter = 'blur(28px)'; ctx.globalAlpha = 0.5; ctx.drawImage(GLW, 0, 0, W, H); ctx.restore();
  ctx.drawImage(TXT, 0, 0);
}

// ------------------------------------------------------------------ finishing: vignette, grain, letterbox HUD
const BARS = 128;
const VIG = (() => { const c = canvas(), x = c.getContext('2d'); const g = x.createRadialGradient(W / 2, H / 2, H * 0.28, W / 2, H / 2, H * 1.02); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.78)'); x.fillStyle = g; x.fillRect(0, 0, W, H); return c; })();
const GRAIN = [0, 1, 2, 3, 4, 5].map((s) => { const c = canvas(960, 540), x = c.getContext('2d'), d = x.createImageData(960, 540), r = rng(100 + s); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() + r() - 1) * 110; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; });
function hud(ctx, t, sec) {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, BARS); ctx.fillRect(0, H - BARS, W, BARS);
  const a = smooth(19.5, 21.5, t) * (1 - smooth(197.5, 198.5, t));
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = 0.55 * a; ctx.fillStyle = '#a9c9ee'; ctx.font = '15px InterL'; ctx.letterSpacing = '6px';
  ctx.textAlign = 'left'; ctx.fillText('İLGARA KAZIMOVA', 120, 72); ctx.textAlign = 'right'; ctx.fillText('İNDİ BİLİRSƏN', W - 120, 72);
  // story clock 03:14 → 03:17
  const m = 14 + Math.floor((t / DURATION) * 3.99), sNow = Math.floor((t * 17) % 60);
  ctx.textAlign = 'left'; ctx.fillText(`03:${String(m).padStart(2, '0')}:${String(sNow).padStart(2, '0')}`, 120, H - 56);
  ctx.textAlign = 'right'; ctx.fillText(CHAPTER[sec] || '', W - 120, H - 56);
  ctx.globalAlpha = 0.25 * a; ctx.fillRect(W / 2 - 200, H - 62, 400, 1); ctx.globalAlpha = 0.8 * a; ctx.fillStyle = P.cyan; ctx.fillRect(W / 2 - 200, H - 63, 400 * (t / DURATION), 3);
  ctx.restore();
}

// ------------------------------------------------------------------ frame
const main = canvas(), M = main.getContext('2d');
const BUF = [canvas(), canvas()];
function sceneAt(t) { for (let k = SCENES.length - 1; k >= 0; k--) if (t >= SCENES[k].t0) return k; return 0; }
function ctxOf(sc, t) {
  const l = sc.line; const s = { t, t0: sc.t0, t1: sc.t1, lt: t - sc.t0, d: sc.t1 - sc.t0, alt: sc.alt, line: l, w: l ? l.words : [] };
  s.u = clamp(s.lt / s.d); s.lp = l ? clamp((t - l.t) / Math.max(0.5, l.end - l.t)) : s.u;
  return s;
}
let BARE = false; const SPECS = [];
function drawScene(ctx, sc, t) {
  const s = ctxOf(sc, t);
  ctx.save();
  const push = 1 + 0.035 * eIO(s.u); ctx.translate(W / 2, H / 2); ctx.scale(push, push); ctx.translate(-W / 2, -H / 2);
  const spec = sc.fn(ctx, s);
  ctx.restore();
  SPECS.push({ sc, spec });
  if (BARE) return;
  ctx.save(); ctx.globalAlpha = 1; drawLyric(ctx, sc, spec, t); ctx.restore();
}
function renderFrame(t, bare = false) {
  BARE = bare; SPECS.length = 0;
  const k = sceneAt(t), sc = SCENES[k];
  const nxt = SCENES[k + 1], prv = SCENES[k - 1];
  M.globalAlpha = 1; M.globalCompositeOperation = 'source-over'; M.filter = 'none';
  let from = null, to = sc, p = 1;
  if (nxt && t > nxt.t0 - TR) { from = sc; to = nxt; p = (t - (nxt.t0 - TR)) / (2 * TR); }
  else if (prv && t < sc.t0 + TR) { from = prv; to = sc; p = (t - (sc.t0 - TR)) / (2 * TR); }
  if (!from) { drawScene(M, sc, t); }
  else {
    const a = BUF[0].getContext('2d'), b = BUF[1].getContext('2d');
    a.save(); drawScene(a, from, t); a.restore();
    b.save(); drawScene(b, to, t); b.restore();
    const e = eIO(clamp(p));
    M.drawImage(BUF[0], 0, 0);
    M.save(); M.globalAlpha = e; const z = lerp(1.05, 1, e); M.translate(W / 2, H / 2); M.scale(z, z); M.translate(-W / 2, -H / 2); M.drawImage(BUF[1], 0, 0); M.restore();
    // light sweep across the cut
    const f = Math.sin(clamp(p) * Math.PI);
    if (f > 0.01) {
      M.save(); M.globalCompositeOperation = 'lighter';
      const x = lerp(-400, W + 400, clamp(p));
      const g = M.createLinearGradient(x - 500, 0, x + 500, 0); g.addColorStop(0, 'rgba(59,140,255,0)'); g.addColorStop(0.5, `rgba(120,200,255,${0.16 * f})`); g.addColorStop(1, 'rgba(59,140,255,0)');
      M.fillStyle = g; M.fillRect(0, 0, W, H); M.restore();
    }
  }
  if (bare) return;
  // finishing
  M.save(); M.globalCompositeOperation = 'overlay'; M.globalAlpha = 0.2; M.drawImage(GRAIN[Math.floor(t * FPS) % GRAIN.length], 0, 0, W, H); M.restore();
  M.drawImage(VIG, 0, 0);
  const fin = smooth(DURATION - 1.6, DURATION - 0.2, t), fi = 1 - smooth(0, 1.2, t);
  if (fin > 0 || fi > 0) { M.fillStyle = `rgba(0,0,0,${Math.max(fin, fi)})`; M.fillRect(0, 0, W, H); }
  hud(M, t, (to || sc).sec);
}

// ------------------------------------------------------------------ main
const [, , mode, ...args] = require.main === module ? process.argv : [];
if (mode === 'still') {
  const out = args[0]; fs.mkdirSync(out, { recursive: true });
  for (const ts of args.slice(1)) { const t = parseFloat(ts); renderFrame(t); fs.writeFileSync(path.join(out, `f_${t.toFixed(2).padStart(7, '0')}.jpg`), main.toBuffer('image/jpeg', 92)); }
} else if (mode === 'video') {
  const f0 = parseInt(args[0]), f1 = parseInt(args[1]), outp = args[2];
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-tune', 'grain', outp], { stdio: ['pipe', 'inherit', 'inherit'] });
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
  SCENES.forEach((s) => console.log(s.idx, s.sec, s.fn.name, s.t0.toFixed(2), s.t1.toFixed(2), s.line ? s.line.text : ''));
}
module.exports = { renderFrame, SCENES, SPECS, layout, main };
