// VELIZAR — «Vay Vay Vay» — shared helpers: math, palette, audio, night-city world, type.
const { createCanvas, GlobalFonts, Path2D } = require('@napi-rs/canvas');
const path = require('path');
const AUDIO = require('./audio.json');

const W = 1080, H = 1920, FPS = 30, TAU = Math.PI * 2, DUR = 59.7;
{ const proto = Object.getPrototypeOf(createCanvas(2, 2).getContext('2d'));
  const arc = proto.arc, ell = proto.ellipse;
  proto.arc = function (x, y, r, a0, a1, ccw) { return arc.call(this, x, y, Math.max(0, r), a0, a1, ccw); };
  proto.ellipse = function (x, y, rx, ry, rot, a0, a1, ccw) { return ell.call(this, x, y, Math.max(0, rx), Math.max(0, ry), rot, a0, a1, ccw); }; }
[['Oswald_700Bold', 'OswB'], ['Oswald_300Light', 'OswL'], ['Oswald_200ExtraLight', 'OswXL'], ['PlayfairDisplay_900Black_Italic', 'PFBI'],
 ['PlayfairDisplay_400Regular_Italic', 'PFI'], ['Anton_400Regular', 'Anton'], ['Unbounded_900Black', 'Unb'], ['SpaceMono_400Regular', 'Mono'],
 ['SpaceMono_700Bold', 'MonoB'], ['Fraunces_100Thin_Italic', 'FrTI'], ['Inter_300Light', 'InterL'], ['Inter_500Medium', 'InterM']]
  .forEach(([f, n]) => GlobalFonts.registerFromPath(path.join(__dirname, 'fonts', f + '.ttf'), n));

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
const canvas = (w = W, h = H) => createCanvas(w, h);

// palette — night Baku: deep teal shadows, sodium amber streetlight, red neon; cream for type.
const P = { ink: '#030607', night: '#061214', teal: '#0c3337', tealL: '#2c7f80', mint: '#7fd8cf', amber: '#ffae45', sodium: '#ff8a1f', gold: '#ffd28a',
  red: '#ff2d3f', neon: '#ff4757', blood: '#8c0b18', cream: '#f4ecdc', white: '#ffffff' };

// ---------------------------------------------------------------- audio
const BEATS = AUDIO.beats;
function lastBeat(t) { let lo = 0, hi = BEATS.length - 1, b = -1; while (lo <= hi) { const m = (lo + hi) >> 1; if (BEATS[m] <= t) { b = m; lo = m + 1; } else hi = m - 1; } return b; }
const beatPulse = (t, k = 7) => { const b = lastBeat(t); return b < 0 ? 0 : Math.exp(-(t - BEATS[b]) * k); };
const envAt = (arr, t) => { const x = t * FPS, i = clamp(Math.floor(x), 0, arr.length - 2), f = clamp(x - i); return (arr[i] || 0) * (1 - f) + (arr[i + 1] || 0) * f; };
const bass = (t) => envAt(AUDIO.low, t), treble = (t) => envAt(AUDIO.hi, t), loud = (t) => envAt(AUDIO.rms, t);
const hit = (t, t0, k = 8) => (t < t0 ? 0 : Math.exp(-(t - t0) * k));

// ---------------------------------------------------------------- light
function glow(ctx, x, y, r, col, a) {
  if (a <= 0.002 || r <= 0) return;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(0.22, rgba(col, a * 0.42)); g.addColorStop(1, rgba(col, 0));
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
}
function streak(ctx, x0, y0, x1, y1, w, col, a) { // soft line of light
  if (a <= 0.002) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  for (const [k, al] of [[6, 0.12], [2.5, 0.3], [1, 1]]) { ctx.strokeStyle = rgba(col, a * al); ctx.lineWidth = w * k; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); }
  ctx.restore();
}
function rain(ctx, t, seed, n, a, len = 60, slant = 0.12, speed = 2400, col = '#cfe9e6', freeze = 0) {
  const r = rng(seed); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  const tt = freeze ? freeze : t;
  for (let k = 0; k < n; k++) {
    const x0 = r() * (W + 300) - 150, ph = r(), sp = speed * (0.7 + r() * 0.6), z = 0.4 + r() * 0.9;
    const y = ((ph * (H + 400) + tt * sp) % (H + 400)) - 200, x = x0 + y * slant;
    const L = freeze ? 3 : len * z;
    ctx.strokeStyle = rgba(col, a * (0.25 + 0.6 * r()) * z); ctx.lineWidth = 1.2 * z + (freeze ? 2.5 : 0);
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - L * slant, y - L); ctx.stroke();
  }
  ctx.restore();
}
function dust(ctx, t, seed, n, col, a, size = 2.4) {
  const r = rng(seed); ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) {
    const bx = r(), by = r(), sp = 0.004 + r() * 0.012, ph = r() * TAU, s = 0.6 + r() * size, tw = 0.5 + 0.5 * Math.sin(t * (0.6 + r() * 1.6) + ph);
    const x = ((((bx + t * sp * 0.5 + Math.sin(t * 0.3 + ph) * 0.02) % 1) + 1) % 1) * W, y = ((((by - t * sp * 0.4) % 1) + 1) % 1) * H;
    ctx.fillStyle = rgba(col, a * tw); ctx.beginPath(); ctx.arc(x, y, s, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
function bokeh(ctx, t, seed, n, cols, y0, y1, r0, r1, a, drift = 10) {
  const r = rng(seed); ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) {
    const x = ((r() * (W + 400) + t * drift * (0.5 + r())) % (W + 400)) - 200, y = y0 + r() * (y1 - y0), rad = r0 + Math.pow(r(), 2) * (r1 - r0), col = cols[Math.floor(r() * cols.length)];
    const al = a * (0.4 + 0.6 * r()) * (0.75 + 0.25 * Math.sin(t * (0.5 + r()) + k));
    const g = ctx.createRadialGradient(x, y, 0, x, y, rad); g.addColorStop(0, rgba(col, al * 0.5)); g.addColorStop(0.8, rgba(col, al * 0.35)); g.addColorStop(1, rgba(col, 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, rad, 0, TAU); ctx.fill();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- night-city assets (pre-rendered once)
const SKY_W = 1800;
function flameTowerPath(cx, base, w, h, lean) { // tall flame-shaped tower silhouette
  const p = new Path2D();
  p.moveTo(cx - w / 2, base);
  p.bezierCurveTo(cx - w * 0.62, base - h * 0.45, cx - w * 0.2 + lean * 0.3, base - h * 0.8, cx + lean, base - h);
  p.bezierCurveTo(cx + w * 0.3 + lean * 0.4, base - h * 0.72, cx + w * 0.62, base - h * 0.42, cx + w / 2, base);
  p.closePath(); return p;
}
const TOWERS = [{ cx: 980, w: 150, h: 640, lean: -26 }, { cx: 1130, w: 170, h: 760, lean: 10 }, { cx: 1290, w: 150, h: 600, lean: 30 }];
function makeSkyline(seed, n, hMin, hMax, col, winA, withTowers) {
  const c = canvas(SKY_W, 1000), x = c.getContext('2d'), r = rng(seed), base = 1000;
  let px = -20;
  while (px < SKY_W) {
    const bw = 50 + r() * 120, bh = hMin + Math.pow(r(), 1.6) * (hMax - hMin);
    x.fillStyle = col; x.fillRect(px, base - bh, bw, bh);
    if (r() < 0.3) { x.fillRect(px + bw * 0.4, base - bh - 40 - r() * 60, 3, 80); } // antenna
    // windows
    for (let wy = base - bh + 14; wy < base - 8; wy += 16) for (let wx = px + 8; wx < px + bw - 10; wx += 13) {
      const q = r(); if (q < winA) { x.fillStyle = q < winA * 0.18 ? 'rgba(160,230,220,0.55)' : `rgba(255,${150 + Math.floor(r() * 60)},70,${0.35 + r() * 0.5})`; x.fillRect(wx, wy, 6, 8); }
    }
    px += bw + r() * 8;
  }
  if (withTowers) for (const T of TOWERS) { x.fillStyle = col; x.fill(flameTowerPath(T.cx, base, T.w, T.h, T.lean)); }
  return c;
}
const SKY_FAR = makeSkyline(11, 0, 120, 360, '#081c1f', 0.05, false);
const SKY_MID = makeSkyline(23, 0, 160, 520, '#050f11', 0.09, true);
const SKY_NEAR = makeSkyline(37, 0, 260, 760, '#020506', 0.13, false);
// reflection: skyline flipped, squashed & smeared (wet asphalt)
function makeReflection() {
  const c = canvas(SKY_W, 700), x = c.getContext('2d');
  x.filter = 'blur(6px)'; x.save(); x.translate(0, 0); x.scale(1, -0.7); x.drawImage(SKY_MID, 0, -1000); x.restore();
  x.filter = 'none'; x.globalCompositeOperation = 'destination-in';
  const g = x.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, 'rgba(0,0,0,0.9)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, SKY_W, 700);
  return c;
}
const REFL = makeReflection();
function makeGrain(seed) { const c = canvas(540, 960), x = c.getContext('2d'), d = x.createImageData(540, 960), r = rng(seed); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() - 0.5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; }
const GRAIN = [1, 2, 3, 4].map(makeGrain);
const VIG = (() => { const c = canvas(), x = c.getContext('2d'); const g = x.createRadialGradient(W / 2, H * 0.5, H * 0.22, W / 2, H * 0.5, H * 0.72); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.78)'); x.fillStyle = g; x.fillRect(0, 0, W, H); return c; })();

// draw the city: sky, skylines (parallax), neon towers, horizon haze, wet street + reflections, sodium lamps, cars
function city(ctx, t, o = {}) {
  const hz = o.hz ?? 1150, cam = o.cam ?? 0, zoom = o.zoom ?? 1, red = o.red ?? 0.6, amber = o.amber ?? 1, cars = o.cars ?? 1, lamps = o.lamps ?? true;
  ctx.save();
  const sky = ctx.createLinearGradient(0, 0, 0, hz);
  sky.addColorStop(0, '#010304'); sky.addColorStop(0.55, o.skyMid || '#06191b'); sky.addColorStop(1, o.skyLow || '#123c3c');
  ctx.fillStyle = sky; ctx.fillRect(0, 0, W, hz + 2);
  glow(ctx, W * 0.62, hz - 80, 900, '#1d6a66', 0.22);
  glow(ctx, W * 0.5, hz, 700, P.sodium, 0.10 * amber);
  ctx.translate(W / 2, hz); ctx.scale(zoom, zoom); ctx.translate(-W / 2, -hz);
  const lay = (img, par, sc, yo) => { const x0 = -((cam * par) % SKY_W) - 360; ctx.save(); ctx.translate(0, hz + yo); ctx.scale(1, sc); ctx.drawImage(img, x0, -1000); ctx.drawImage(img, x0 + SKY_W, -1000); ctx.restore(); return x0; };
  lay(SKY_FAR, 0.15, 0.9, -6);
  const mx = lay(SKY_MID, 0.35, 1, 0);
  // neon edges on the flame towers
  if (red > 0) {
    const pul = 0.75 + 0.25 * Math.sin(t * 3) + 0.4 * beatPulse(t, 6) * (o.towerBeat ?? 0);
    for (const k of [0, 1]) for (const T of TOWERS) {
      const p = flameTowerPath(T.cx + mx + k * SKY_W, 0, T.w, T.h, T.lean);
      ctx.save(); ctx.translate(0, hz); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round';
      for (const [lw, al] of [[18, 0.08], [7, 0.22], [2.2, 0.9]]) { ctx.strokeStyle = rgba(o.towerCol || P.neon, al * red * pul); ctx.lineWidth = lw; ctx.stroke(p); }
      // horizontal LED bands
      ctx.clip(p); ctx.fillStyle = rgba(o.towerCol || P.neon, 0.07 * red * pul);
      for (let y = -T.h; y < 0; y += 22) ctx.fillRect(T.cx + mx + k * SKY_W - T.w, y, T.w * 2, 2);
      ctx.restore();
    }
  }
  lay(SKY_NEAR, 0.7, 0.8, 4);
  // haze band at the horizon
  const hg = ctx.createLinearGradient(0, hz - 220, 0, hz + 30); hg.addColorStop(0, 'rgba(20,70,70,0)'); hg.addColorStop(1, `rgba(40,110,105,${0.35})`);
  ctx.fillStyle = hg; ctx.fillRect(-200, hz - 220, W + 400, 250);
  ctx.restore();
  // street (wet asphalt)
  ctx.save();
  const st = ctx.createLinearGradient(0, hz, 0, H); st.addColorStop(0, '#0a1d1e'); st.addColorStop(0.3, '#040a0b'); st.addColorStop(1, '#010202');
  ctx.fillStyle = st; ctx.fillRect(0, hz, W, H - hz);
  ctx.globalAlpha = 0.55; ctx.globalCompositeOperation = 'lighter';
  const rx0 = -((cam * 0.35) % SKY_W) - 360; ctx.drawImage(REFL, rx0, hz, SKY_W, H - hz); ctx.drawImage(REFL, rx0 + SKY_W, hz, SKY_W, H - hz);
  ctx.restore();
  // perspective road lines
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const vx = W / 2 + (o.vpx ?? 0);
  for (let k = -3; k <= 3; k++) { if (k === 0) continue; ctx.strokeStyle = 'rgba(120,170,160,0.06)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(vx, hz); ctx.lineTo(vx + k * 900, H + 200); ctx.stroke(); }
  // dashed centre line rushing toward camera
  const spd = o.roadSpeed ?? 0.6;
  for (let i = 0; i < 14; i++) {
    const z = ((i / 14 + t * spd * 0.25) % 1), zz = z * z;
    const y0 = hz + zz * (H - hz) * 1.3, y1 = hz + Math.pow(Math.min(1.2, z + 0.03), 2) * (H - hz) * 1.3;
    ctx.strokeStyle = rgba(P.gold, 0.22 * z); ctx.lineWidth = 2 + 16 * zz; ctx.beginPath(); ctx.moveTo(vx, y0); ctx.lineTo(vx, y1); ctx.stroke();
  }
  ctx.restore();
  // sodium lamps along both sides + reflections
  if (lamps) {
    for (let i = 0; i < 9; i++) {
      const z = ((i / 9 + t * spd * 0.12) % 1), zz = Math.pow(z, 2.2);
      for (const side of [-1, 1]) {
        const x = vx + side * (60 + zz * 1300), y = hz - 40 - zz * 1250, s = 0.2 + zz * 2.6;
        if (y < -300) continue;
        ctx.save(); ctx.strokeStyle = 'rgba(0,0,0,0.9)'; ctx.lineWidth = 3 * s; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + side * 10 * s, hz + zz * 500); ctx.stroke(); ctx.restore();
        glow(ctx, x, y, 90 * s, P.sodium, 0.5 * amber * z);
        glow(ctx, x, y, 22 * s, P.gold, 0.9 * amber * z);
        if (z > 0.35) streak(ctx, x - 160 * s, y, x + 160 * s, y, 0.8 * s, P.amber, 0.35 * amber * z); // anamorphic flare
        // reflection streak on wet street
        const ry = hz + (hz - y) * 0.35;
        streak(ctx, x, ry, x + side * 6, ry + 260 * s, 3 * s, P.sodium, 0.10 * amber * z);
      }
    }
  }
  // car light trails
  if (cars > 0) {
    const r = rng(7);
    for (let i = 0; i < 10; i++) {
      const lane = r() < 0.5 ? -1 : 1, sp = (0.35 + r() * 0.5) * cars, ph = r();
      const z = ((ph + t * sp * (lane > 0 ? 0.5 : -0.5)) % 1 + 1) % 1, zz = Math.pow(z, 2);
      const x = vx + lane * (90 + zz * 900), y = hz + 10 + zz * (H - hz) * 0.9, s = 0.2 + zz * 3;
      const col = lane > 0 ? P.red : '#fff3d6';
      const len = 140 * s * (0.6 + sp);
      streak(ctx, x - 14 * s, y, x - 14 * s - lane * len * 0.25, y - len * 0.6 * (lane > 0 ? 1 : -0.2), 3 * s, col, 0.5 * z);
      streak(ctx, x + 14 * s, y, x + 14 * s - lane * len * 0.25, y - len * 0.6 * (lane > 0 ? 1 : -0.2), 3 * s, col, 0.5 * z);
      glow(ctx, x, y + 40 * s, 120 * s, col, 0.08 * z); // reflection pool
    }
  }
}

// ---------------------------------------------------------------- type helpers
const mc = canvas(4, 4).getContext('2d');
const meas = (font, s) => { mc.font = font; return mc.measureText(s).width; };
const font = (f, size) => `${size}px ${f}`;
// draw string with tracking, per-char reveal p∈[0,1] (letters appear left→right), returns width
function tracked(ctx, str, x, y, f, size, track, align = 'left', reveal = 1, o = {}) {
  const fs = font(f, size), chars = [...str];
  const ws = chars.map((c) => meas(fs, c));
  const total = ws.reduce((a, b) => a + b, 0) + track * (chars.length - 1);
  let cx = align === 'center' ? x - total / 2 : align === 'right' ? x - total : x;
  ctx.font = fs; ctx.textAlign = 'left';
  chars.forEach((c, i) => {
    const q = clamp(reveal * chars.length - i);
    if (q > 0) {
      ctx.save(); ctx.globalAlpha *= q;
      const dy = (1 - eOut(q)) * (o.rise ?? size * 0.35);
      if (o.stroke) { if (o.stroke > 0) ctx.lineWidth = o.stroke; ctx.strokeText(c, cx, y + dy); } else ctx.fillText(c, cx, y + dy);
      ctx.restore();
    }
    cx += ws[i] + track;
  });
  return total;
}

function goldFill(ctx, y0, y1, k = 'gold') {
  const g = ctx.createLinearGradient(0, y0, 0, y1);
  const st = { gold: ['#fff6dc', '#ffc760', '#d9780f', '#ffd27a'], red: ['#ffd0d4', '#ff4757', '#a3001a', '#ff6b78'], chrome: ['#ffffff', '#cfe9e6', '#5d7f80', '#f4ecdc'] }[k];
  st.forEach((c, i) => g.addColorStop(i / (st.length - 1), c)); return g;
}
module.exports = { goldFill, W, H, FPS, TAU, DUR, P, clamp, lerp, smooth, eOut, eIn, eIO, eBack, rng, hash, noise1, up, rgba, canvas, Path2D,
  BEATS, beatPulse, bass, treble, loud, hit, glow, streak, rain, dust, bokeh, city, flameTowerPath, GRAIN, VIG, meas, font, tracked };
