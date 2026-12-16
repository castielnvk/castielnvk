// Shared helpers for «İndi bilirsən» renderer: math, colour, audio envelopes, light painting, props.
const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
const path = require('path');
const AUDIO = require('./audio.json');

const W = 1920, H = 1080, FPS = 30, TAU = Math.PI * 2;
// guard against negative radii (scenes are also drawn slightly before their start during dissolves)
{ const proto = Object.getPrototypeOf(createCanvas(2, 2).getContext('2d'));
  const arc = proto.arc, ell = proto.ellipse;
  proto.arc = function (x, y, r, a0, a1, ccw) { return arc.call(this, x, y, Math.max(0, r), a0, a1, ccw); };
  proto.ellipse = function (x, y, rx, ry, rot, a0, a1, ccw) { return ell.call(this, x, y, Math.max(0, rx), Math.max(0, ry), rot, a0, a1, ccw); }; }
const F = (n) => path.join(__dirname, 'fonts', n + '.ttf');
[['CormorantGaramond_300Light', 'CorL'], ['CormorantGaramond_300Light_Italic', 'CorLI'], ['CormorantGaramond_400Regular_Italic', 'CorI'],
 ['CormorantGaramond_500Medium_Italic', 'CorMI'], ['CormorantGaramond_600SemiBold', 'CorSB'], ['Inter_200ExtraLight', 'InterXL'],
 ['Inter_300Light', 'InterL'], ['Inter_400Regular', 'Inter'], ['Oswald_200ExtraLight', 'OswXL'], ['Oswald_500Medium', 'OswM'],
 ['PlayfairDisplay_400Regular_Italic', 'PFI']].forEach(([f, n]) => GlobalFonts.registerFromPath(F(f), n));

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, p) => a + (b - a) * p;
const smooth = (a, b, x) => { const p = clamp((x - a) / (b - a)); return p * p * (3 - 2 * p); };
const eOut = (p) => 1 - Math.pow(1 - clamp(p), 3);
const eIn = (p) => Math.pow(clamp(p), 3);
const eIO = (p) => { p = clamp(p); return p < 0.5 ? 4 * p ** 3 : 1 - Math.pow(-2 * p + 2, 3) / 2; };
const eBack = (p, s = 1.7) => { p = clamp(p) - 1; return 1 + (s + 1) * p ** 3 + s * p ** 2; };
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const hash = (n) => { const r = rng(n * 7919 + 13); r(); return r(); };
const noise1 = (x, s = 0) => { const i = Math.floor(x), f = x - i, a = hash(i + s * 101), b = hash(i + 1 + s * 101); const u = f * f * (3 - 2 * f); return a + (b - a) * u; };
const up = (s) => s.toLocaleUpperCase('tr-TR');
function rgba(hex, a) { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; }

// palette — cold blue/cyan monochrome; red only for phone UI alerts; warm only for the candle flame.
const P = { black: '#010207', night: '#030a16', deep: '#06162c', navy: '#0b2a52', blue: '#1d63d6', azure: '#3b8cff', cyan: '#62d6ff', ice: '#d6efff', white: '#f4fbff', red: '#ff4d6a', warm: '#ffb36b' };

const BEATS = AUDIO.beats;
function beatPulse(t, k = 7) {
  let lo = 0, hi = BEATS.length - 1, best = -1;
  while (lo <= hi) { const m = (lo + hi) >> 1; if (BEATS[m] <= t) { best = m; lo = m + 1; } else hi = m - 1; }
  return best < 0 ? 0 : Math.exp(-(t - BEATS[best]) * k);
}
const envAt = (arr, t) => { const x = t * FPS, i = clamp(Math.floor(x), 0, arr.length - 2), f = clamp(x - i); return (arr[i] || 0) * (1 - f) + (arr[i + 1] || 0) * f; };
const bass = (t) => envAt(AUDIO.low, t), treble = (t) => envAt(AUDIO.hi, t), loud = (t) => envAt(AUDIO.rms, t);

function canvas(w = W, h = H) { const c = createCanvas(w, h); return c; }

// ---------------------------------------------------------------- light painting
function glow(ctx, x, y, r, col, a) {
  if (a <= 0 || r <= 0) return;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(0.25, rgba(col, a * 0.45)); g.addColorStop(1, rgba(col, 0));
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
}
// volumetric cone from (x,y) towards angle ang
function beam(ctx, x, y, ang, spread, len, col, a) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(x, y); ctx.rotate(ang);
  const g = ctx.createLinearGradient(0, 0, len, 0); g.addColorStop(0, rgba(col, a)); g.addColorStop(0.5, rgba(col, a * 0.35)); g.addColorStop(1, rgba(col, 0));
  ctx.fillStyle = g; ctx.filter = 'blur(30px)';
  ctx.beginPath(); ctx.moveTo(0, -12); ctx.lineTo(len, -len * Math.tan(spread)); ctx.lineTo(len, len * Math.tan(spread)); ctx.lineTo(0, 12); ctx.closePath(); ctx.fill();
  ctx.restore();
}
function dust(ctx, t, seed, n, x0, y0, x1, y1, col, a, size = 2.2) {
  const r = rng(seed);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) {
    const bx = r(), by = r(), sp = 0.004 + r() * 0.012, ph = r() * TAU, s = 0.5 + r() * size, tw = 0.5 + 0.5 * Math.sin(t * (0.6 + r() * 1.6) + ph);
    const x = x0 + (((bx + t * sp * 0.6 + Math.sin(t * 0.3 + ph) * 0.02) % 1) + 1) % 1 * (x1 - x0);
    const y = y0 + (((by - t * sp * 0.35) % 1) + 1) % 1 * (y1 - y0);
    ctx.fillStyle = rgba(col, a * tw); ctx.beginPath(); ctx.arc(x, y, s, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
function bokeh(ctx, t, seed, n, cols, y0, y1, r0, r1, a, drift = 6) {
  const r = rng(seed);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) {
    const x = ((r() * (W + 400) + t * drift * (0.5 + r())) % (W + 400)) - 200, y = y0 + r() * (y1 - y0), rad = r0 + Math.pow(r(), 2) * (r1 - r0), col = cols[Math.floor(r() * cols.length)];
    const aa = a * (0.3 + 0.7 * r()) * (0.75 + 0.25 * Math.sin(t * (0.5 + r()) + k));
    const g = ctx.createRadialGradient(x, y, 0, x, y, rad);
    g.addColorStop(0, rgba(col, aa * 0.5)); g.addColorStop(0.8, rgba(col, aa * 0.75)); g.addColorStop(1, rgba(col, 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, rad, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
function rainFall(ctx, t, seed, n, a, len = 60, ang = 0.12, speed = 1800) {
  const r = rng(seed);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  for (let k = 0; k < n; k++) {
    const z = 0.3 + r() * 0.7, x0 = r() * (W + 300), ph = r();
    const y = ((ph + t * speed * z / H) % 1) * (H + len * 2) - len;
    const x = x0 - y * ang;
    ctx.strokeStyle = rgba(P.ice, a * z); ctx.lineWidth = 0.6 + z * 1.2;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - len * z * ang, y + len * z); ctx.stroke();
  }
  ctx.restore();
}

// rain-on-glass layer, pre-rendered once (droplets) + animated running streaks
const GLASS = (() => {
  const c = canvas(), x = c.getContext('2d'), r = rng(77);
  for (let k = 0; k < 900; k++) {
    const px = r() * W, py = r() * H, s = 1 + Math.pow(r(), 4) * 9;
    x.fillStyle = 'rgba(0,4,12,0.35)'; x.beginPath(); x.ellipse(px, py, s, s * 1.12, 0, 0, TAU); x.fill();
    x.fillStyle = 'rgba(200,230,255,0.30)'; x.beginPath(); x.arc(px - s * 0.3, py - s * 0.35, s * 0.38, 0, TAU); x.fill();
    x.strokeStyle = 'rgba(160,210,255,0.10)'; x.lineWidth = 1; x.beginPath(); x.ellipse(px, py, s, s * 1.12, 0, 0, TAU); x.stroke();
  }
  return c;
})();
function glass(ctx, t, a = 1, seed = 5) {
  ctx.save(); ctx.globalAlpha = a; ctx.drawImage(GLASS, 0, 0);
  const r = rng(seed); ctx.lineCap = 'round';
  for (let k = 0; k < 26; k++) {
    const x = r() * W, sp = 40 + r() * 120, ph = r() * 30, L = 80 + r() * 260;
    const y = ((t + ph) * sp) % (H + L * 2) - L;
    const g = ctx.createLinearGradient(x, y - L, x, y);
    g.addColorStop(0, 'rgba(190,225,255,0)'); g.addColorStop(1, 'rgba(190,225,255,0.22)');
    ctx.strokeStyle = g; ctx.lineWidth = 2 + r() * 2.5; ctx.beginPath(); ctx.moveTo(x + Math.sin(y * 0.02) * 3, y - L); ctx.lineTo(x, y); ctx.stroke();
    ctx.fillStyle = 'rgba(220,240,255,0.5)'; ctx.beginPath(); ctx.arc(x, y, 3.2, 0, TAU); ctx.fill();
  }
  ctx.restore();
}

// skyline panorama (wide), pre-rendered: blue-black towers with cold windows
function makeSkyline(seed, w, baseY, col, winCols, density = 0.2, hMin = 120, hMax = 520) {
  const c = canvas(w, H), x = c.getContext('2d'), r = rng(seed);
  let px = -20; const towers = [];
  while (px < w + 20) {
    const tw = 40 + r() * 140, th = hMin + Math.pow(r(), 1.4) * (hMax - hMin);
    towers.push([px, tw, th]);
    x.fillStyle = col; x.fillRect(px, baseY - th, tw, th + 600);
    if (r() < 0.25) { x.fillRect(px + tw / 2 - 2, baseY - th - 40 - r() * 60, 3, 100); }
    for (let yy = baseY - th + 14; yy < baseY; yy += 22) for (let xx = px + 7; xx < px + tw - 9; xx += 15) if (r() < density) {
      x.fillStyle = rgba(winCols[Math.floor(r() * winCols.length)], 0.25 + r() * 0.6); x.fillRect(xx, yy, 7, 10);
    }
    px += tw + 2 + r() * 6;
  }
  c.towers = towers;
  return c;
}

// generic phone with screen callback (screen coords: origin top-left, sw x sh)
function phone(ctx, x, y, s, rot, screen, opts = {}) {
  const sw = 400, sh = 830;
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  // emission onto surroundings
  if (opts.emit !== 0) glow(ctx, 0, 0, 900, P.blue, 0.22 * (opts.emit ?? 1));
  ctx.fillStyle = '#04060a'; ctx.beginPath(); ctx.roundRect(-sw / 2 - 16, -sh / 2 - 16, sw + 32, sh + 32, 62); ctx.fill();
  ctx.strokeStyle = 'rgba(140,190,255,0.25)'; ctx.lineWidth = 2; ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.roundRect(-sw / 2, -sh / 2, sw, sh, 48); ctx.clip();
  ctx.translate(-sw / 2, -sh / 2);
  screen(ctx, sw, sh);
  ctx.restore();
  // glass sheen
  const g = ctx.createLinearGradient(-sw / 2, -sh / 2, sw / 2, sh / 2);
  g.addColorStop(0, 'rgba(255,255,255,0.08)'); g.addColorStop(0.4, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(255,255,255,0.03)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-sw / 2, -sh / 2, sw, sh, 48); ctx.fill();
  ctx.fillStyle = '#000'; ctx.beginPath(); ctx.roundRect(-46, -sh / 2 + 16, 92, 26, 13); ctx.fill();
  ctx.restore();
}
function screenBg(ctx, sw, sh, a = 1, top = '#0f4fa8', bot = '#041228') {
  const g = ctx.createLinearGradient(0, 0, 0, sh); g.addColorStop(0, top); g.addColorStop(1, bot);
  ctx.globalAlpha = a; ctx.fillStyle = g; ctx.fillRect(0, 0, sw, sh); ctx.globalAlpha = 1;
}
function statusBar(ctx, sw, time = '03:14', a = 1) {
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = '#eaf4ff'; ctx.font = '20px Inter'; ctx.textAlign = 'left'; ctx.fillText(time, 34, 40);
  for (let k = 0; k < 4; k++) { ctx.globalAlpha = a * (k < 2 ? 1 : 0.35); ctx.fillRect(sw - 110 + k * 8, 34 - k * 4, 5, 6 + k * 4); }
  ctx.globalAlpha = a; ctx.strokeStyle = '#eaf4ff'; ctx.lineWidth = 1.5; ctx.strokeRect(sw - 66, 25, 30, 14); ctx.fillRect(sw - 64, 27, 8, 10); ctx.fillRect(sw - 35, 29, 2, 6);
  ctx.restore();
}

// human profile silhouette path (faces right), ~ 900x1100 box
function headPath(ctx) {
  ctx.beginPath(); ctx.moveTo(330, 1100);
  ctx.bezierCurveTo(330, 1000, 300, 930, 260, 880); ctx.bezierCurveTo(150, 800, 115, 640, 135, 500);
  ctx.bezierCurveTo(160, 250, 330, 70, 560, 60); ctx.bezierCurveTo(760, 50, 880, 170, 900, 330);
  ctx.bezierCurveTo(905, 380, 900, 410, 915, 440); ctx.bezierCurveTo(940, 480, 975, 540, 985, 580);
  ctx.bezierCurveTo(990, 600, 975, 615, 950, 618); ctx.bezierCurveTo(930, 620, 915, 625, 915, 640);
  ctx.bezierCurveTo(935, 655, 935, 675, 920, 688); ctx.bezierCurveTo(935, 700, 935, 720, 915, 735);
  ctx.bezierCurveTo(905, 745, 905, 760, 915, 775); ctx.bezierCurveTo(925, 820, 890, 860, 830, 870);
  ctx.bezierCurveTo(770, 880, 700, 880, 680, 900); ctx.bezierCurveTo(660, 950, 660, 1030, 670, 1100); ctx.closePath();
}
// long hair silhouette behind the head (same coords)
function hairPath(ctx, t = 0) {
  const sw = Math.sin(t * 0.8) * 10;
  ctx.beginPath(); ctx.moveTo(560, 40);
  ctx.bezierCurveTo(300, 30, 120, 200, 110, 480); ctx.bezierCurveTo(100, 700, 60 + sw, 900, 20 + sw, 1100);
  ctx.lineTo(420, 1100); ctx.bezierCurveTo(380, 950, 330, 860, 300, 760); ctx.bezierCurveTo(400, 600, 520, 330, 760, 200);
  ctx.bezierCurveTo(820, 150, 760, 60, 560, 40); ctx.closePath();
}
// rim-lit profile: light comes from the right (dx>0)
function litProfile(ctx, x, y, s, t, inten = 1, flip = false) {
  ctx.save(); ctx.translate(x, y); if (flip) ctx.scale(-s, s); else ctx.scale(s, s);
  hairPath(ctx, t); ctx.fillStyle = '#010205'; ctx.fill();
  headPath(ctx); ctx.fillStyle = '#02040a'; ctx.fill();
  ctx.save(); headPath(ctx); ctx.clip();
  ctx.filter = 'blur(28px)'; ctx.lineWidth = 120; ctx.strokeStyle = rgba(P.azure, 0.42 * inten); ctx.translate(-70, 0); headPath(ctx); ctx.stroke();
  ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(600, 0, 700, 1200); ctx.clip(); ctx.filter = 'blur(2.5px)';
  headPath(ctx); ctx.lineWidth = 5; ctx.strokeStyle = rgba(P.ice, 0.85 * inten); ctx.stroke(); ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- props
function leafPath(ctx, s) {
  ctx.beginPath(); ctx.moveTo(0, -s); ctx.bezierCurveTo(s * 0.7, -s * 0.6, s * 0.75, s * 0.4, 0, s); ctx.bezierCurveTo(-s * 0.75, s * 0.4, -s * 0.7, -s * 0.6, 0, -s); ctx.closePath();
}
function leaves(ctx, t, seed, n, x0, x1, a, speed = 1, size = 22) {
  const r = rng(seed);
  for (let k = 0; k < n; k++) {
    const bx = x0 + r() * (x1 - x0), ph = r(), z = 0.4 + r() * 0.8, s = size * z, sp = (70 + r() * 60) * speed * z;
    const y = ((ph * (H + 200) + t * sp) % (H + 200)) - 100;
    const x = bx + Math.sin(t * 0.9 + k) * 60 * z + Math.sin(y * 0.01 + k) * 30;
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * (0.6 + r()) + k); ctx.scale(1, 0.4 + 0.6 * Math.abs(Math.sin(t * 1.3 + k)));
    leafPath(ctx, s);
    const g = ctx.createLinearGradient(-s, -s, s, s); g.addColorStop(0, rgba(P.ice, a * 0.85 * z)); g.addColorStop(1, rgba(P.blue, a * 0.5 * z));
    ctx.fillStyle = g; ctx.fill();
    ctx.strokeStyle = rgba(P.white, a * 0.35 * z); ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(0, -s); ctx.lineTo(0, s); ctx.stroke();
    ctx.restore();
  }
}
function heartPath(ctx, x, y, s) {
  ctx.beginPath(); ctx.moveTo(x, y + s * 0.35);
  ctx.bezierCurveTo(x - s * 1.1, y - s * 0.35, x - s * 0.55, y - s * 1.15, x, y - s * 0.55);
  ctx.bezierCurveTo(x + s * 0.55, y - s * 1.15, x + s * 1.1, y - s * 0.35, x, y + s * 0.35); ctx.closePath();
}

module.exports = { W, H, FPS, TAU, P, clamp, lerp, smooth, eOut, eIn, eIO, eBack, rng, hash, noise1, up, rgba, beatPulse, bass, treble, loud, canvas,
  glow, beam, dust, bokeh, rainFall, glass, makeSkyline, phone, screenBg, statusBar, headPath, hairPath, litProfile, leafPath, leaves, heartPath };
