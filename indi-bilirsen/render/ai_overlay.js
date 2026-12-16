// Minimal lyric overlay for the AI Reel (9:16): node ai_overlay.js IN.mp4 OUT.mp4 SONG_T0
const { spawn } = require('child_process');
const C = require('./core');
const { P, clamp, smooth, eOut, rgba, canvas } = C;
const R = require('./render');
const LINES = require('./timing.json');

const [, , IN, OUT, T0s] = process.argv;
const T0 = parseFloat(T0s), RW = 1080, RH = 1920, FPS = 30;
const cv = canvas(RW, RH), X = cv.getContext('2d');
const img = X.createImageData(RW, RH);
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

function overlay(tr) {
  const t = T0 + tr;
  X.drawImage(SHADE, 0, 0);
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

const dec = spawn('ffmpeg', ['-loglevel', 'error', '-i', IN, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-']);
const enc = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${RW}x${RH}`, '-r', String(FPS), '-i', '-',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
const FS = RW * RH * 4; let acc = Buffer.alloc(0), f = 0;
dec.stdout.on('data', (chunk) => {
  acc = Buffer.concat([acc, chunk]);
  while (acc.length >= FS) {
    const fr = acc.subarray(0, FS); acc = acc.subarray(FS);
    img.data.set(fr); X.putImageData(img, 0, 0);
    overlay(f / FPS); f++;
    if (!enc.stdin.write(Buffer.from(X.getImageData(0, 0, RW, RH).data.buffer))) { dec.stdout.pause(); enc.stdin.once('drain', () => dec.stdout.resume()); }
  }
});
dec.stdout.on('end', () => { enc.stdin.end(); process.stderr.write(`frames ${f}\n`); });
