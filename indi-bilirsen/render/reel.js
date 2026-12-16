// «İndi bilirsən» — 9:16 Instagram teaser that points to the full lyric video on YouTube.
// node reel.js still OUTDIR tr1 tr2 ...   (tr = reel time)
// node reel.js video OUT.mp4
const fs = require('fs'), path = require('path');
const { spawn } = require('child_process');
const C = require('./core');
const { TAU, P, clamp, lerp, smooth, eOut, eIO, eBack, rgba, up, canvas, glow, dust, leaves } = C;
const R = require('./render');
const LINES = require('./timing.json');
const { MOON } = require('./scenes1').helpers;

const RW = 1080, RH = 1920, FPS = 30;
const R_T0 = 56.3, R_CUT = 73.8, END = 4.6, R_DUR = R_CUT - R_T0 + END;
const FOCUS = { coffeeCold: [760, 1.0], timeMelts: [930, 1.0], navMap: [900, 1.0], threadSnap: [960, 0.75] };

const out = canvas(RW, RH), O = out.getContext('2d');
const BG = canvas(RW / 4, RH / 4), bg = BG.getContext('2d');
const GRAIN = (() => { const c = canvas(540, 960), x = c.getContext('2d'), d = x.createImageData(540, 960); let a = 7; for (let i = 0; i < d.data.length; i += 4) { a = (a * 1103515245 + 12345) & 0x7fffffff; const v = 128 + ((a % 220) - 110); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; })();

function lyric(ctx, t) {
  const li = LINES.findIndex((l, i) => t >= l.t && (i + 1 >= LINES.length || t < LINES[i + 1].t - 0.05));
  if (li < 0) return;
  const line = LINES[li], nxt = LINES[li + 1];
  const outP = nxt ? smooth(nxt.t - 0.45, nxt.t - 0.05, t) : 0;
  const L = R.layout(line, { align: 'center', w: 960 });
  ctx.save(); ctx.translate(RW / 2, 1560 - L.height / 2 - outP * 20);
  L.rows.forEach((r) => r.items.forEach((it) => {
    const w = it.w, n = it.chars.length, dur = clamp((w.e - w.t) * 0.85, 0.14, 0.9);
    it.chars.forEach((ch, j) => {
      const a = eOut((t - (w.t + (j / n) * dur)) / 0.24); if (a <= 0) return;
      const al = a * (1 - outP), yo = (1 - a) * (r.kind === 'big' ? 26 : 14);
      ctx.font = it.font; ctx.shadowColor = rgba(P.azure, 0.9 * al); ctx.shadowBlur = r.kind === 'big' ? 34 : 16;
      ctx.fillStyle = r.kind === 'big' ? rgba(P.white, al) : rgba(P.ice, al * 0.9);
      ctx.fillText(ch, it.cx[j], r.base + yo);
    });
  }));
  ctx.restore();
}

function header(ctx, a) {
  ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center';
  ctx.fillStyle = P.ice; ctx.font = '26px InterL'; ctx.letterSpacing = '14px'; ctx.fillText('İLGARA KAZIMOVA', RW / 2 + 7, 190);
  ctx.letterSpacing = '0px'; ctx.font = '78px CorLI'; ctx.shadowColor = rgba(P.azure, 0.8); ctx.shadowBlur = 30; ctx.fillStyle = P.white; ctx.fillText('İndi bilirsən', RW / 2, 280);
  ctx.restore();
}
function ctaPill(ctx, a, t) {
  if (a <= 0) return;
  const p = eBack(a), y = 1800;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(RW / 2, y); ctx.scale(p, p);
  ctx.fillStyle = 'rgba(6,22,48,0.82)'; ctx.beginPath(); ctx.roundRect(-300, -44, 600, 88, 44); ctx.fill();
  ctx.strokeStyle = rgba(P.cyan, 0.5 + 0.3 * Math.sin(t * 4)); ctx.lineWidth = 2; ctx.stroke();
  ctx.fillStyle = P.white; ctx.beginPath(); ctx.moveTo(-246, -16); ctx.lineTo(-218, 0); ctx.lineTo(-246, 16); ctx.closePath(); ctx.fill();
  ctx.font = '30px InterL'; ctx.textAlign = 'left'; ctx.fillStyle = P.white; ctx.fillText('Tam versiya YouTube-da', -196, 11);
  ctx.restore();
}
function endCard(ctx, te, t) {
  const g = ctx.createLinearGradient(0, 0, 0, RH); g.addColorStop(0, '#010309'); g.addColorStop(1, '#061833'); ctx.fillStyle = g; ctx.fillRect(0, 0, RW, RH);
  ctx.save(); ctx.globalAlpha = 0.95; ctx.drawImage(MOON, RW / 2 - 300, 330 + te * 8, 600, 600); ctx.restore();
  glow(ctx, RW / 2, 630, 700, P.ice, 0.18);
  leaves(ctx, t, 5, 12, 0, RW, 0.6, 0.6, 18);
  dust(ctx, t, 9, 140, 0, 0, RW, RH, P.ice, 0.4);
  const a1 = smooth(0.2, 0.9, te), a2 = smooth(0.7, 1.4, te), a3 = smooth(1.2, 1.9, te);
  ctx.save(); ctx.textAlign = 'center';
  ctx.globalAlpha = a1; ctx.font = '132px CorLI'; ctx.fillStyle = P.white; ctx.shadowColor = rgba(P.azure, 0.9); ctx.shadowBlur = 40; ctx.fillText('İndi bilirsən', RW / 2, 1110 + (1 - a1) * 30);
  ctx.shadowBlur = 0; ctx.globalAlpha = a2; ctx.font = '30px InterL'; ctx.letterSpacing = '16px'; ctx.fillStyle = P.ice; ctx.fillText('İLGARA KAZIMOVA', RW / 2 + 8, 1190);
  ctx.globalAlpha = a3; ctx.letterSpacing = '12px'; ctx.font = '40px Inter'; ctx.fillStyle = P.cyan; ctx.fillText('İNDİ YOUTUBE-DA', RW / 2 + 6, 1390);
  ctx.letterSpacing = '6px'; ctx.font = '28px InterL'; ctx.fillStyle = P.ice; ctx.globalAlpha = a3 * 0.8; ctx.fillText('LİNK BİO-DA', RW / 2 + 3, 1450);
  ctx.restore();
  // play button
  const pb = eBack(smooth(1.4, 2.0, te));
  if (pb > 0) { ctx.save(); ctx.translate(RW / 2, 1600); ctx.scale(pb, pb); ctx.fillStyle = 'rgba(98,214,255,0.15)'; ctx.beginPath(); ctx.roundRect(-90, -60, 180, 120, 34); ctx.fill(); ctx.strokeStyle = P.cyan; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = P.white; ctx.beginPath(); ctx.moveTo(-24, -32); ctx.lineTo(36, 0); ctx.lineTo(-24, 32); ctx.closePath(); ctx.fill(); ctx.restore(); }
}

function renderReel(tr) {
  const t = R_T0 + tr;
  O.globalAlpha = 1; O.filter = 'none'; O.globalCompositeOperation = 'source-over';
  if (tr < R_CUT - R_T0 + 0.4) {
    R.renderFrame(Math.min(t, R_CUT + 0.4), true);
    const src = R.main;
    const sp = R.SPECS[R.SPECS.length - 1], [fx, s] = (sp && FOCUS[sp.sc.fn.name]) || [960, 1];
    // blurred fill behind
    bg.filter = 'blur(6px)'; bg.drawImage(src, (1920 - 607) / 2, 0, 607, 1080, 0, 0, RW / 4, RH / 4); bg.filter = 'none';
    O.drawImage(BG, 0, 0, RW, RH); O.fillStyle = 'rgba(1,3,9,0.55)'; O.fillRect(0, 0, RW, RH);
    // main frame, cropped around the scene's focus
    const vw = RW / s, sx = clamp(fx - vw / 2, 0, 1920 - vw), hh = 1080 * s, yTop = 900 - hh / 2;
    O.drawImage(src, sx, 0, vw, 1080, 0, yTop, RW, hh);
    const fade = (y0, y1, a0, a1) => { const g = O.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(1,3,9,${a0})`); g.addColorStop(1, `rgba(1,3,9,${a1})`); O.fillStyle = g; O.fillRect(0, y0, RW, y1 - y0); };
    fade(yTop - 10, yTop + 220, 1, 0); fade(yTop + hh - 360, yTop + hh + 10, 0, 1);
    const vg = O.createRadialGradient(RW / 2, RH / 2, RH * 0.25, RW / 2, RH / 2, RH * 0.75); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.6)'); O.fillStyle = vg; O.fillRect(0, 0, RW, RH);
    header(O, smooth(0, 0.6, tr));
    lyric(O, t);
    ctaPill(O, smooth(4.0, 4.6, tr), t);
  }
  const te = tr - (R_CUT - R_T0);
  if (te > -0.3) {
    O.save(); O.globalAlpha = smooth(-0.3, 0.4, te); endCard(O, Math.max(0, te), t); O.restore();
    if (te < 0.5) { O.save(); O.globalCompositeOperation = 'lighter'; O.fillStyle = `rgba(120,200,255,${0.35 * Math.sin(clamp((te + 0.3) / 0.8) * Math.PI)})`; O.fillRect(0, 0, RW, RH); O.restore(); }
  }
  O.save(); O.globalCompositeOperation = 'overlay'; O.globalAlpha = 0.18; O.drawImage(GRAIN, 0, 0, RW, RH); O.restore();
  const fi = 1 - smooth(0, 0.25, tr), fo = smooth(R_DUR - 0.5, R_DUR, tr);
  if (fi > 0 || fo > 0) { O.fillStyle = `rgba(0,0,0,${Math.max(fi, fo)})`; O.fillRect(0, 0, RW, RH); }
}

const [, , mode, ...args] = process.argv;
if (mode === 'still') {
  const d = args[0]; fs.mkdirSync(d, { recursive: true });
  for (const a of args.slice(1)) { const tr = parseFloat(a); renderReel(tr); fs.writeFileSync(path.join(d, `r_${tr.toFixed(2).padStart(5, '0')}.jpg`), out.toBuffer('image/jpeg', 92)); }
} else if (mode === 'video') {
  const N = Math.round(R_DUR * FPS);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${RW}x${RH}`, '-r', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', args[0]], { stdio: ['pipe', 'inherit', 'inherit'] });
  let f = 0;
  (function next() {
    while (f < N) { renderReel(f / FPS); const buf = Buffer.from(O.getImageData(0, 0, RW, RH).data.buffer); f++; if (f % 150 === 0) process.stderr.write(`${f}/${N}\n`); if (!ff.stdin.write(buf)) { ff.stdin.once('drain', next); return; } }
    ff.stdin.end();
  })();
} else if (mode === 'info') console.log({ R_T0, R_CUT, R_DUR });
