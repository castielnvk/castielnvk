// Minimal lyric overlay for the AI Reel (9:16): node ai_overlay.js IN.mp4 OUT.mp4 SONG_T0
const { spawn } = require('child_process');
const C = require('./core');
const { P, TAU, clamp, lerp, smooth, eOut, eIn, eIO, rgba, canvas, glow, dust, beatPulse, bass, loud, hash } = C;
const R = require('./render');
const LINES = require('./timing.json');

const [, , IN, OUT, T0s] = process.argv;
const T0 = parseFloat(T0s), RW = 1080, RH = 1920, FPS = 30;
const cv = canvas(RW, RH), X = cv.getContext('2d');
const FR = canvas(RW, RH), FX = FR.getContext('2d');
const img = FX.createImageData(RW, RH);
const GRAIN = (() => { const c = canvas(540, 960), x = c.getContext('2d'), d = x.createImageData(540, 960); let a = 11; for (let i = 0; i < d.data.length; i += 4) { a = (a * 1103515245 + 12345) & 0x7fffffff; const v = 128 + ((a % 200) - 100); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; })();
const SHADE = (() => { const c = canvas(RW, RH), x = c.getContext('2d'); let g = x.createLinearGradient(0, RH * 0.66, 0, RH); g.addColorStop(0, 'rgba(0,2,8,0)'); g.addColorStop(1, 'rgba(0,2,8,0.75)'); x.fillStyle = g; x.fillRect(0, 0, RW, RH);
  g = x.createLinearGradient(0, 0, 0, 320); g.addColorStop(0, 'rgba(0,2,8,0.6)'); g.addColorStop(1, 'rgba(0,2,8,0)'); x.fillStyle = g; x.fillRect(0, 0, RW, 320); return c; })();
const DUR = 25.0, END = 22.2;

function lyric(t) {
  const li = LINES.findIndex((l, i) => t >= l.t && (i + 1 >= LINES.length || t < LINES[i + 1].t - 0.05));
  if (li < 0) return;
  const line = LINES[li], nxt = LINES[li + 1];
  const endAt = Math.min(nxt ? nxt.t - 0.05 : 1e9, T0 + END - 0.1);
  const outP = smooth(endAt - 0.45, endAt, t);
  const L = R.layout(line, { align: 'center', w: 900 });
  X.save(); X.translate(RW / 2, 1640 - L.height / 2 - outP * 16);
  L.rows.forEach((r) => r.items.forEach((it) => {
    const w = it.w, n = it.chars.length, dur = clamp((w.e - w.t) * 0.85, 0.14, 0.9);
    it.chars.forEach((ch, j) => {
      const a = eOut((t - (w.t + (j / n) * dur)) / 0.28); if (a <= 0) return;
      const al = a * (1 - outP), big = r.kind === 'big';
      X.font = big ? it.font.replace(/^\d+px/, (m) => Math.round(parseInt(m) * 0.82) + 'px') : it.font;
      const sx = big ? 0.82 : 1;
      X.shadowColor = rgba(P.azure, 0.75 * al); X.shadowBlur = big ? 26 : 12;
      X.fillStyle = big ? rgba(P.white, al) : rgba(P.ice, al * 0.88);
      X.fillText(ch, it.cx[j] * sx, (big ? r.base * 0.9 : r.base) + (1 - a) * (big ? 18 : 10));
    });
  }));
  X.restore();
}


// ---------------------------------------------------------------- graphic layer
const tr2t = (tr) => T0 + tr;
const W8 = (li, k) => LINES[li].words[k];
const SNAP = W8(11, 0).t; // «Qırıldı»
function frame(tr) {
  const t = tr2t(tr), ds = t - SNAP;
  const kick = 1 + 0.012 * beatPulse(t, 6) + (ds > 0 && ds < 0.6 ? 0.03 * Math.exp(-ds * 7) : 0);
  const sh = ds > 0 && ds < 0.5 ? Math.exp(-ds * 9) * 14 : 0;
  X.save(); X.translate(RW / 2 + Math.sin(t * 90) * sh, RH / 2 + Math.cos(t * 77) * sh); X.scale(kick, kick); X.translate(-RW / 2, -RH / 2);
  X.drawImage(FR, 0, 0); X.restore();
}
function ring(cx, cy, r, a0, a1, col, a, lw) { X.strokeStyle = rgba(col, a); X.lineWidth = lw; X.beginPath(); X.arc(cx, cy, r, a0, a1); X.stroke(); }
function hudThermo(t) {
  const l = LINES[8], p = clamp((t - l.t) / (l.end - l.t)), a = smooth(l.t - 0.2, l.t + 0.4, t) * (1 - smooth(l.end + 1.2, l.end + 1.8, t));
  if (a <= 0) return;
  const cx = 860, cy = 360, temp = Math.round(lerp(78, 31, eIO(p)));
  X.save(); X.globalAlpha = a;
  ring(cx, cy, 74, Math.PI * 0.75, Math.PI * 2.25, P.ice, 0.18, 3);
  X.shadowColor = P.cyan; X.shadowBlur = 16; ring(cx, cy, 74, Math.PI * 0.75, Math.PI * 0.75 + (temp / 90) * Math.PI * 1.5, P.cyan, 0.95, 4); X.shadowBlur = 0;
  X.fillStyle = P.white; X.font = '46px InterXL'; X.textAlign = 'center'; X.fillText(temp + '°', cx + 4, cy + 14);
  X.font = '13px InterL'; X.letterSpacing = '6px'; X.fillStyle = P.ice; X.globalAlpha = a * 0.7; X.fillText('QƏHVƏ', cx + 3, cy + 46); X.restore();
}
function meltingClock(t) {
  const l = LINES[9], a = smooth(l.t - 0.6, l.t + 0.2, t) * (1 - smooth(l.end + 0.2, l.end + 0.7, t));
  if (a <= 0) return;
  const p = clamp((t - l.t) / (l.end - l.t)), cx = 540, cy = 640, R0 = 470;
  X.save(); X.globalCompositeOperation = 'screen'; X.globalAlpha = a * 0.75; X.lineCap = 'round';
  for (let k = 0; k < 60; k++) {
    const an = (k / 60) * TAU - Math.PI / 2, lower = Math.sin(an) > 0 ? Math.sin(an) : 0;
    const drip = lower * eIO(p) * (60 + 220 * hash(k)), L = k % 5 ? 14 : 30;
    const x0 = cx + Math.cos(an) * R0, y0 = cy + Math.sin(an) * R0;
    X.strokeStyle = rgba(P.ice, k % 5 ? 0.45 : 0.9); X.lineWidth = k % 5 ? 2 : 4;
    X.beginPath(); X.moveTo(x0, y0); X.lineTo(x0 - Math.cos(an) * L, y0 - Math.sin(an) * L + drip); X.stroke();
    if (drip > 40) { X.fillStyle = rgba(P.cyan, 0.8); X.beginPath(); X.arc(x0 - Math.cos(an) * L, y0 - Math.sin(an) * L + drip + 6, 4, 0, TAU); X.fill(); }
  }
  // hands spinning: time running away
  const sp = t * 2.4;
  X.strokeStyle = rgba(P.white, 0.55); X.lineWidth = 3; X.beginPath(); X.moveTo(cx, cy); X.lineTo(cx + Math.cos(sp) * 380, cy + Math.sin(sp) * 380); X.stroke();
  X.lineWidth = 5; X.beginPath(); X.moveTo(cx, cy); X.lineTo(cx + Math.cos(sp / 12) * 250, cy + Math.sin(sp / 12) * 250); X.stroke();
  X.restore();
}
function navRoute(t) {
  const l = LINES[10], a = smooth(l.t - 0.4, l.t + 0.3, t) * (1 - smooth(l.end + 0.6, l.end + 1.1, t));
  if (a <= 0) return;
  const tw = l.words[3].t, wrong = t >= tw - 0.3;
  const home = [[90, 470], [420, 470], [420, 300], [760, 300], [760, 240], [1000, 240]];
  const bad = [[90, 470], [420, 470], [420, 560], [640, 560], [640, 700]];
  const path = (pts, prog) => { let L = 0; const seg = []; for (let k = 1; k < pts.length; k++) { const d = Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]); seg.push(d); L += d; } let rem = prog * L, end = pts[0]; X.beginPath(); X.moveTo(...pts[0]); for (let k = 1; k < pts.length && rem > 0; k++) { const f = Math.min(1, rem / seg[k - 1]); end = [lerp(pts[k - 1][0], pts[k][0], f), lerp(pts[k - 1][1], pts[k][1], f)]; X.lineTo(...end); rem -= seg[k - 1]; } return end; };
  X.save(); X.globalAlpha = a; X.lineJoin = 'round'; X.lineCap = 'round';
  X.setLineDash(wrong ? [10, 12] : []); X.strokeStyle = rgba(P.cyan, wrong ? 0.35 : 0.55); X.lineWidth = 5; path(home, 1); X.stroke(); X.setLineDash([]);
  const prog = clamp((t - l.t + 0.3) / (tw - l.t + 0.3));
  let dot;
  if (!wrong) { X.strokeStyle = P.white; X.shadowColor = P.cyan; X.shadowBlur = 18; X.lineWidth = 5; dot = path(home, prog * 0.45); X.stroke(); }
  else { X.strokeStyle = P.red; X.shadowColor = P.red; X.shadowBlur = 18; X.lineWidth = 5; dot = path(bad, clamp(0.35 + (t - tw + 0.3) * 0.4)); X.stroke(); }
  X.shadowBlur = 0; X.fillStyle = P.white; X.beginPath(); X.arc(dot[0], dot[1], 9, 0, TAU); X.fill();
  if (wrong) {
    const pa = smooth(tw, tw + 0.35, t);
    X.globalAlpha = a * pa; X.fillStyle = 'rgba(6,16,34,0.85)'; X.beginPath(); X.roundRect(560, 600, 460, 70, 35); X.fill(); X.strokeStyle = rgba(P.red, 0.7); X.lineWidth = 1.5; X.stroke();
    X.fillStyle = P.red; X.beginPath(); X.arc(598, 635, 9, 0, TAU); X.fill();
    X.fillStyle = P.ice; X.font = '20px InterL'; X.textAlign = 'left'; X.fillText('Marşrut yenidən hesablanır' + '...'.slice(0, 1 + Math.floor(t * 3) % 3), 620, 642);
  }
  X.restore();
}
function threadSnap(t) {
  const l = LINES[11], ds = t - SNAP, a = smooth(SNAP - 1.4, SNAP - 0.8, t) * (1 - smooth(l.end + 0.2, l.end + 0.8, t));
  if (a <= 0) return;
  const y0 = 1270, xL = -20, xR = RW + 20;
  X.save(); X.globalAlpha = a; X.globalCompositeOperation = 'lighter'; X.lineCap = 'round';
  const strand = (pts) => { for (const [lw, al, col] of [[14, 0.08, P.azure], [5, 0.3, P.cyan], [2, 1, P.white]]) { X.strokeStyle = rgba(col, al); X.lineWidth = lw; X.beginPath(); pts.forEach(([x, y], k) => (k ? X.lineTo(x, y) : X.moveTo(x, y))); X.stroke(); } };
  if (ds < 0) {
    const amp = 4 + bass(t) * 14 + smooth(-0.6, 0, ds) * 10, pts = [];
    for (let k = 0; k <= 60; k++) { const u = k / 60; pts.push([lerp(xL, xR, u), y0 + Math.sin(u * Math.PI) * (30 + amp * Math.sin(t * 40))]); }
    strand(pts);
  } else {
    for (const side of [-1, 1]) {
      const ax = side < 0 ? xL : xR, pts = [], fall = eOut(ds * 1.3);
      for (let k = 0; k <= 40; k++) { const u = k / 40, len = u * 560 * (1 - 0.3 * Math.exp(-ds * 5)), ang = lerp(side < 0 ? 0 : Math.PI, Math.PI / 2, fall * u) + side * Math.exp(-ds * 1.5) * Math.sin(ds * 8) * 0.3 * u;
        pts.push([ax + Math.cos(ang) * len, y0 + Math.sin(ang) * len]); }
      strand(pts);
    }
    for (let k = 0; k < 60; k++) {
      const an = hash(k) * TAU, sp = 200 + hash(k + 9) * 900, al = Math.max(0, 1 - ds * (0.8 + hash(k + 3)));
      if (al <= 0) continue;
      const x = 540 + Math.cos(an) * sp * ds, y = y0 + 30 + Math.sin(an) * sp * ds + 1100 * ds * ds;
      X.strokeStyle = rgba(P.ice, al); X.lineWidth = 2.5; X.beginPath(); X.moveTo(x, y); X.lineTo(x - Math.cos(an) * 18, y - Math.sin(an) * 18); X.stroke();
    }
    glow(X, 540, y0 + 30, 900, P.ice, 0.8 * Math.exp(-ds * 5));
  }
  X.restore();
  if (ds > 0.5) { X.save(); X.globalAlpha = a * smooth(0.5, 0.9, ds) * 0.85; X.fillStyle = P.red; X.font = '16px InterL'; X.letterSpacing = '8px'; X.textAlign = 'center'; X.fillText('BAĞLANTI KƏSİLDİ', RW / 2 + 4, y0 - 70);
    for (let k = 0; k < 4; k++) { X.fillStyle = k < Math.max(0, 4 - Math.floor(ds * 4)) ? P.ice : 'rgba(220,235,255,0.15)'; X.fillRect(RW / 2 - 30 + k * 16, y0 - 110 - k * 8, 10, 10 + k * 8); } X.restore(); }
}
function doorLight(tr, t) {
  const a = smooth(16.6, 17.6, tr);
  if (a <= 0) return;
  // the doorway drifts as the camera moves; approximate its centre over the shot
  const u = clamp((tr - 16.8) / 8.2), cx = lerp(540, 495, u), cy = lerp(960, 900, u), w = lerp(110, 230, eIn(u));
  X.save(); X.globalCompositeOperation = 'screen'; X.globalAlpha = a;
  for (let k = 0; k < 9; k++) { const an = Math.PI / 2 + (k - 4) * 0.16 + Math.sin(t * 0.4 + k) * 0.03; const g = X.createLinearGradient(cx, cy, cx + Math.cos(an) * 1300, cy + Math.sin(an) * 1300); g.addColorStop(0, rgba(P.ice, 0.06)); g.addColorStop(0.6, rgba(P.ice, 0.015)); g.addColorStop(1, rgba(P.ice, 0)); X.fillStyle = g; X.beginPath(); X.moveTo(cx - w * 0.4, cy); X.lineTo(cx + Math.cos(an - 0.05) * 1300, cy + Math.sin(an - 0.05) * 1300); X.lineTo(cx + Math.cos(an + 0.05) * 1300, cy + Math.sin(an + 0.05) * 1300); X.lineTo(cx + w * 0.4, cy); X.fill(); }
  X.restore();
  dust(X, t, 31, 140, cx - 360, cy - 500, cx + 360, cy + 700, P.ice, 0.4 * a, 2.0);
  // «burax»: a small light leaves and drifts into the doorway
  const ib = LINES[12].words[2].t, rb = t - ib;
  if (rb > 0 && rb < 3.5) {
    const p = eIO(rb / 3.2), x = lerp(cx + 30, cx, p) + Math.sin(rb * 3) * 10, y = lerp(cy + 420, cy - 40, p);
    glow(X, x, y, 90 * (1 - p * 0.6), P.cyan, 0.9 * (1 - smooth(0.75, 1, p)));
    X.fillStyle = rgba(P.white, 1 - smooth(0.75, 1, p)); X.beginPath(); X.arc(x, y, 6, 0, TAU); X.fill();
  }
}
function cutFlash(tr) {
  for (const c of [8.4, 16.8]) {
    const d = tr - c, f = Math.exp(-(d * d) / 0.03);
    if (f < 0.01) continue;
    X.save(); X.globalCompositeOperation = 'screen';
    const x = lerp(-300, RW + 300, clamp((d + 0.4) / 0.8));
    const g = X.createLinearGradient(x - 500, 0, x + 500, 0); g.addColorStop(0, 'rgba(59,140,255,0)'); g.addColorStop(0.5, `rgba(150,215,255,${0.5 * f})`); g.addColorStop(1, 'rgba(59,140,255,0)');
    X.fillStyle = g; X.fillRect(0, 0, RW, RH); X.restore();
  }
}

function overlay(tr) {
  const t = T0 + tr;
  X.drawImage(SHADE, 0, 0);
  if (tr < 8.8) { hudThermo(t); meltingClock(t); }
  if (tr > 8.0 && tr < 17.2) { navRoute(t); threadSnap(t); }
  doorLight(tr, t);
  cutFlash(tr);
  dust(X, t, 7, 50, 0, 0, RW, RH, P.ice, 0.25, 1.6);
  // header
  X.save(); X.globalAlpha = smooth(0.2, 1.2, tr) * (1 - smooth(END - 0.6, END, tr)) * 0.85; X.textAlign = 'center'; X.fillStyle = P.ice;
  X.font = '24px InterL'; X.letterSpacing = '12px'; X.shadowColor = 'rgba(0,0,0,0.8)'; X.shadowBlur = 12; X.fillText('İLGARA KAZIMOVA', RW / 2 + 6, 170); X.restore();
  lyric(t);
  // end card over the corridor light
  const e = tr - END;
  if (e > 0) {
    const a1 = smooth(0, 0.7, e), a2 = smooth(0.5, 1.2, e);
    X.save(); X.textAlign = 'center';
    X.globalAlpha = a1; X.font = '112px CorLI'; X.fillStyle = P.white; X.shadowColor = rgba(P.azure, 0.9); X.shadowBlur = 34; X.fillText('İndi bilirsən', RW / 2, 1610 + (1 - a1) * 16);
    X.globalAlpha = a2; X.shadowBlur = 10; X.shadowColor = 'rgba(0,0,0,0.8)'; X.font = '26px InterL'; X.letterSpacing = '12px'; X.fillStyle = P.ice; X.fillText('TAM VERSİYA YOUTUBE-DA', RW / 2 + 6, 1700);
    X.restore();
  }
  X.save(); X.globalCompositeOperation = 'overlay'; X.globalAlpha = 0.12; X.drawImage(GRAIN, (tr * 37 % 2) * -2, 0, RW + 4, RH); X.restore();
  const fi = 1 - smooth(0, 0.35, tr), fo = smooth(DUR - 0.7, DUR, tr);
  if (fi > 0 || fo > 0) { X.fillStyle = `rgba(0,0,0,${Math.max(fi, fo)})`; X.fillRect(0, 0, RW, RH); }
}

if (process.env.STILL) { for (const v of process.env.STILL.split(',')) { const tr = parseFloat(v); FX.fillStyle = '#123'; FX.fillRect(0, 0, RW, RH); frame(tr); overlay(tr); require('fs').writeFileSync(`/tmp/claude-0/st_${v}.png`, cv.toBuffer('image/png')); } process.exit(0); }
const dec = spawn('ffmpeg', ['-loglevel', 'error', '-i', IN, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-']);
const enc = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${RW}x${RH}`, '-r', String(FPS), '-i', '-',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
const FS = RW * RH * 4; let acc = Buffer.alloc(0), f = 0;
dec.stdout.on('data', (chunk) => {
  acc = Buffer.concat([acc, chunk]);
  while (acc.length >= FS) {
    const fr = acc.subarray(0, FS); acc = acc.subarray(FS);
    img.data.set(fr); FX.putImageData(img, 0, 0);
    frame(f / FPS); overlay(f / FPS); f++;
    if (!enc.stdin.write(Buffer.from(X.getImageData(0, 0, RW, RH).data.buffer))) { dec.stdout.pause(); enc.stdin.once('drain', () => dec.stdout.resume()); }
  }
});
dec.stdout.on('end', () => { enc.stdin.end(); process.stderr.write(`frames ${f}\n`); });
