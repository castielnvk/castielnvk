// VELIZAR — «Vay Vay Vay» — v2 scenes (typography-first, no people). Each scene draws its world + its lyric.
// Fonts (all verified for ə ı İ ş ç ğ ö ü): OswB/OswL Oswald, PFBI/PFI Playfair italic, Anton, Unb (Unbounded Black), Mono/MonoB (Space Mono), FrTI (Fraunces thin italic).
const C = require('./core');
const { W, H, TAU, P, clamp, lerp, smooth, eOut, eIn, eIO, eBack, rng, noise1, up, rgba, canvas, Path2D,
  beatPulse, bass, hit, glow, streak, rain, bokeh, city, meas, font, tracked, goldFill } = C;

// ============================================================ word drawing with entrance modes
const clean = (s) => s.replace(/[.,!?;…]+$/u, '');
function charsOf(str, f, size, track) { const fs = font(f, size); const cs = [...str]; const ws = cs.map((c) => meas(fs, c)); return { cs, ws, total: ws.reduce((a, b) => a + b, 0) + track * (cs.length - 1) }; }

function layoutLine(words, o) {
  const size = o.size || 120, kscale = o.kscale || 1.12, maxW = o.maxW || 940, keys = new Set(o.keys || []);
  const items = words.map((w, i) => {
    const isKey = keys.has(i), txt = clean(w.text);
    const f = isKey ? (o.kf || 'PFBI') : (o.f || 'OswB'), sz = isKey ? size * kscale : size;
    const str = isKey ? (o.kup ? up(txt) : txt) : (o.lower ? txt.toLocaleLowerCase('tr-TR') : up(txt)), track = isKey ? 0 : sz * (o.track ?? 0.03);
    const { total } = charsOf(str, f, sz, track);
    return { w, i, isKey, str, f, sz, track, wd: total };
  });
  items.forEach((it) => { if (it.wd > maxW) { const k = maxW / it.wd; it.sz *= k; it.track *= k; it.wd = maxW; } });
  const rows = []; let row = [], rw = 0; const sp = size * 0.28, brk = new Set(o.breaks || []);
  items.forEach((it) => {
    if (row.length && (rw + sp + it.wd > maxW || brk.has(it.i))) { rows.push({ items: row, w: rw }); row = []; rw = 0; }
    rw += (row.length ? sp : 0) + it.wd; row.push(it);
  });
  if (row.length) rows.push({ items: row, w: rw });
  const lhK = o.lh || 1.0;
  const hTot = rows.reduce((a, r) => a + Math.max(...r.items.map((i) => i.sz)) * lhK, 0);
  let y = (o.y ?? H / 2) - hTot / 2;
  rows.forEach((r, ri) => {
    const rh = Math.max(...r.items.map((i) => i.sz)) * lhK; y += rh; r.y = y - rh * 0.16;
    const al = Array.isArray(o.align) ? o.align[ri % o.align.length] : o.align;
    let x = al === 'left' ? (o.x ?? 80) : al === 'right' ? W - (o.x ?? 80) - r.w : W / 2 - r.w / 2;
    r.items.forEach((it) => { it.x = x; it.y = r.y; x += it.wd + sp; });
  });
  return { items, rows };
}

function paintWord(ctx, it, t, o) {
  const ws = it.w.s; if (t < ws - 0.03) return;
  const mode = it.isKey ? (o.kfx || o.fx || 'rise') : (o.fx || 'rise');
  const { cs, ws: cw } = charsOf(it.str, it.f, it.sz, it.track);
  const n = cs.length, dur = clamp((it.w.e - ws) * 0.85, 0.12, 0.34), lt = t - ws + 0.03;
  const fill = it.isKey ? (o.kfill === 'solid' ? (o.kcol || P.amber) : goldFill(ctx, it.y - it.sz * 0.8, it.y + it.sz * 0.1, o.kfill || 'gold')) : (o.col || P.cream);
  const cx = it.x + it.wd / 2, cy = it.y - it.sz * 0.36, sl = hit(t, ws, 9);
  ctx.save(); ctx.font = font(it.f, it.sz); ctx.textAlign = 'left';
  if (o.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,0.8)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 8; }
  if (it.isKey && o.kglow !== false) glow(ctx, cx, cy, it.wd * 0.75, o.kcol || P.amber, 0.18 + 0.3 * sl);
  if (mode === 'stamp') {
    const q = clamp(lt / 0.13), sc = lerp(2.3, 1, eIn(q)); ctx.globalAlpha *= q; ctx.translate(cx, cy); ctx.scale(sc, sc); ctx.translate(-cx, -cy);
    if (q >= 1) { const sh = hit(t, ws + 0.13, 14) * 10; ctx.translate(Math.sin(t * 90) * sh, Math.cos(t * 77) * sh); }
  } else { const sc = 1 + sl * (it.isKey ? 0.14 : 0.06); ctx.translate(cx, cy); ctx.scale(sc, sc); ctx.translate(-cx, -cy); }
  if (o.extrude && (it.isKey ? o.kextrude !== false : true)) {
    const dep = o.extrude, rev = mode === 'stamp' ? 1 : clamp(lt / dur);
    ctx.save(); ctx.shadowBlur = 0; ctx.shadowColor = 'transparent';
    for (let d = dep; d > 0; d -= 1) { ctx.fillStyle = d === dep ? '#000' : rgba(o.extCol || '#3a1a05', 0.9); let x = it.x; cs.forEach((c, i) => { if (rev * n - i > 0) ctx.fillText(c, x + d * 1.4, it.y + d * 1.6); x += cw[i] + it.track; }); }
    ctx.restore();
  }
  let x = it.x; const r = rng(it.i * 31 + Math.floor(ws * 10));
  cs.forEach((c, i) => {
    const rx = r(), ry = r(), rr = r();
    let q, dx = 0, dy = 0, rot = 0, a = 1;
    if (mode === 'stamp') { q = 1; }
    else if (mode === 'scatter') { q = clamp((lt - i * 0.022) / 0.32); const e = eOut(q); dx = (rx - 0.5) * 700 * (1 - e); dy = (ry - 0.5) * 500 * (1 - e); rot = (rr - 0.5) * 2 * (1 - e); a = q; }
    else if (mode === 'drop') { q = clamp((lt - i * 0.03) / 0.22); dy = -260 * (1 - eBack(q, 1.4)); a = clamp(q * 3); }
    else if (mode === 'type') { q = clamp(lt / dur * n - i) > 0 ? 1 : 0; a = q; }
    else if (mode === 'blur') { q = clamp((lt - i * 0.015) / 0.3); a = q; }
    else { q = clamp(lt / dur * n - i); dy = (1 - eOut(q)) * it.sz * 0.4; a = q; }
    if (a > 0) {
      ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = fill;
      const lx = x + dx, ly = it.y + dy;
      if (rot) { ctx.translate(lx + cw[i] / 2, ly - it.sz * 0.35); ctx.rotate(rot); ctx.translate(-(lx + cw[i] / 2), -(ly - it.sz * 0.35)); }
      if (mode === 'blur' && q < 1) { ctx.save(); ctx.globalAlpha *= 0.35; for (let k = 1; k <= 3; k++) ctx.fillText(c, lx - (1 - q) * 60 * k, ly); ctx.restore(); }
      if (mode === 'scatter' && q < 1) { ctx.save(); ctx.globalAlpha *= 0.25; ctx.fillText(c, lx + (rx - 0.5) * 80 * (1 - q), ly + (ry - 0.5) * 60 * (1 - q)); ctx.restore(); }
      if (o.stroke && !it.isKey) { ctx.strokeStyle = fill; ctx.lineWidth = o.stroke; ctx.strokeText(c, lx, ly); } else ctx.fillText(c, lx, ly);
      ctx.restore();
    }
    x += cw[i] + it.track;
  });
  if (mode === 'type' && lt < dur + 0.1) { const p = clamp(lt / dur); const tw = cw.slice(0, Math.ceil(p * n)).reduce((a, b) => a + b + it.track, 0); ctx.shadowBlur = 0; ctx.fillStyle = o.cursor || P.amber; ctx.fillRect(it.x + tw + 4, it.y - it.sz * 0.75, it.sz * 0.08, it.sz * 0.8); }
  ctx.restore();
}
const LCACHE = new Map();
function lyric(ctx, s, o) {
  const key = s.idx + '|' + JSON.stringify(o, (k, v) => (k === 'words' ? undefined : v)); let lay = LCACHE.get(key);
  if (!lay) { lay = layoutLine(o.words || s.words, o); LCACHE.set(key, lay); }
  for (const it of lay.items) paintWord(ctx, it, s.t, o);
  return lay;
}

// ============================================================ editorial helpers
function mono(ctx, str, x, y, a, o = {}) { if (a <= 0) return; ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = o.col || rgba(P.cream, 0.75); tracked(ctx, str, x, y, o.f || 'Mono', o.size || 22, o.track ?? 3, o.align || 'left'); ctx.restore(); }
function fitSize(str, f, maxW, trackK = 0) { const s0 = 100; const w = [...str].reduce((a, c) => a + meas(font(f, s0), c), 0) + trackK * s0 * ([...str].length - 1); return (s0 * maxW) / w; }
function bigWord(ctx, str, x, y, size, o = {}) {
  const f = o.f || 'Anton', tr = size * (o.track ?? 0.02);
  ctx.save(); if (o.alpha != null) ctx.globalAlpha *= o.alpha;
  if (o.stroke) { ctx.strokeStyle = o.col || P.cream; ctx.lineWidth = o.stroke; tracked(ctx, str, x, y, f, size, tr, o.align || 'center', o.reveal ?? 1, { stroke: -1, rise: 0 }); }
  else { ctx.fillStyle = o.col || P.cream; tracked(ctx, str, x, y, f, size, tr, o.align || 'center', o.reveal ?? 1, { rise: o.rise ?? 0 }); }
  ctx.restore();
}
function marquee(ctx, str, y, size, speed, t, a, o = {}) {
  if (a <= 0.005) return;
  const f = o.f || 'Anton', unit = (o.f === 'PFI' ? str : up(str)) + '  ·  ', w = charsOf(unit, f, size, size * 0.02).total;
  ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = o.col || P.cream; ctx.fillStyle = o.col || P.cream; ctx.lineWidth = o.lw || 2;
  const x0 = -((((t * speed) % w) + w) % w) - w;
  for (let x = x0; x < W + w; x += w) tracked(ctx, unit, x, y, f, size, size * 0.02, 'left', 1, o.fill ? { rise: 0 } : { stroke: -1, rise: 0 });
  ctx.restore();
}
const TXT = canvas(), TX = TXT.getContext('2d');
function textFill(ctx, draws, bg) {
  TX.setTransform(1, 0, 0, 1, 0, 0); TX.globalCompositeOperation = 'source-over'; TX.globalAlpha = 1; TX.clearRect(0, 0, W, H);
  TX.fillStyle = '#fff'; draws(TX); TX.globalCompositeOperation = 'source-in'; bg(TX); TX.globalCompositeOperation = 'source-over';
  ctx.drawImage(TXT, 0, 0);
}
const vayIdx = (s, t) => { let k = -1; s.words.forEach((w, i) => { if (t >= w.s - 0.02) k = i; }); return k; };
function ring(ctx, x, y, r, col, a, lw = 3) { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = rgba(col, a); ctx.lineWidth = lw; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.stroke(); ctx.restore(); }
function sparks(ctx, t, t0, x, y, n, col, seed, spread = 500) {
  const q = t - t0; if (q < 0 || q > 1.2) return; const r = rng(seed);
  for (let k = 0; k < n; k++) { const a = r() * TAU, v = 200 + r() * spread, px = x + Math.cos(a) * v * q, py = y + Math.sin(a) * v * q + 500 * q * q;
    streak(ctx, px, py, px - Math.cos(a) * 30, py - Math.sin(a) * 30 - 20 * q, 2, col, (1 - q / 1.2) * 0.9); }
}
function brackets(ctx, x, y, w, h, col, a, L = 40) {
  ctx.save(); ctx.strokeStyle = rgba(col, a); ctx.lineWidth = 2;
  for (const [sx, sy] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const px = x + sx * w, py = y + sy * h; ctx.beginPath(); ctx.moveTo(px + (sx ? -L : L), py); ctx.lineTo(px, py); ctx.lineTo(px, py + (sy ? -L : L)); ctx.stroke(); }
  ctx.restore();
}

// ============================================================ shared pre-renders
const BRICK = (() => {
  const c = canvas(), x = c.getContext('2d'), r = rng(5);
  x.fillStyle = '#0a0b0c'; x.fillRect(0, 0, W, H);
  for (let y = 0, row = 0; y < H; y += 62, row++) for (let bx = (row % 2) * -70; bx < W; bx += 140) { const v = 14 + Math.floor(r() * 12); x.fillStyle = `rgb(${v + 6},${v},${v})`; x.fillRect(bx + 3, y + 3, 134, 56); }
  const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(0,0,0,0.6)'); g.addColorStop(0.5, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.7)'); x.fillStyle = g; x.fillRect(0, 0, W, H); return c;
})();
const GRID = (() => {
  const S = 3000, c = canvas(S, S), x = c.getContext('2d'), r = rng(9);
  x.fillStyle = '#020506'; x.fillRect(0, 0, S, S);
  for (let i = 0; i < S; i += 150) for (let j = 0; j < S; j += 150) {
    x.fillStyle = `rgb(${8 + r() * 10},${16 + r() * 14},${18 + r() * 14})`; x.fillRect(i + 22, j + 22, 106, 106);
    for (let k = 0; k < 6; k++) if (r() < 0.5) { x.fillStyle = r() < 0.7 ? 'rgba(255,170,70,0.6)' : 'rgba(140,220,210,0.5)'; x.fillRect(i + 28 + r() * 90, j + 28 + r() * 90, 4, 4); }
  }
  x.strokeStyle = 'rgba(255,150,40,0.25)'; x.lineWidth = 3;
  for (let i = 11; i < S; i += 150) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, S); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(S, i); x.stroke(); }
  return c;
})();
const BOKEH_BG = (() => { const c = canvas(), x = c.getContext('2d'); x.fillStyle = '#020607'; x.fillRect(0, 0, W, H); bokeh(x, 0, 3, 80, [P.amber, P.sodium, P.mint, P.red, P.gold], 0, H, 30, 170, 1.1, 0); return c; })();
const heartPath = (() => { const p = new Path2D(); p.moveTo(0, 120); p.bezierCurveTo(-30, 90, -200, -10, -200, -120); p.bezierCurveTo(-200, -230, -60, -260, 0, -150); p.bezierCurveTo(60, -260, 200, -230, 200, -120); p.bezierCurveTo(200, -10, 30, 90, 0, 120); p.closePath(); return p; })();
function neonStroke(ctx, drawFn, col, a, w = 6) {
  if (a <= 0.01) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  for (const [k, al] of [[5, 0.12], [2.6, 0.28], [1.3, 0.7], [0.5, 1]]) { ctx.strokeStyle = rgba(k < 1 ? '#fff4ee' : col, a * al); ctx.lineWidth = w * k; drawFn(); }
  ctx.restore();
}
function shade(ctx, a, col = '0,0,0') { ctx.fillStyle = `rgba(${col},${a})`; ctx.fillRect(0, 0, W, H); }
function vignetteRect(ctx, a) { const g = ctx.createRadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 1200); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
const CITYC = canvas(), CX = CITYC.getContext('2d'); let cityStamp = '';
function cityTex(t, o) { const k = Math.round(t * 30) + JSON.stringify(o.hz); if (k !== cityStamp) { CX.setTransform(1, 0, 0, 1, 0, 0); CX.globalCompositeOperation = 'source-over'; CX.globalAlpha = 1; city(CX, t, o); cityStamp = k; } return CITYC; }

// ============================================================ scenes
const S = {};
// 0 — Dosta güvəndim, inandım
S.street = (ctx, s) => {
  const z = 1 + 0.07 * eIO(s.u);
  ctx.save(); ctx.translate(W / 2, H * 0.6); ctx.scale(z, z); ctx.translate(-W / 2, -H * 0.6);
  city(ctx, s.t, { hz: 1180, cam: s.t * 40, roadSpeed: 0.5 }); ctx.restore();
  rain(ctx, s.t, 5, 260, 0.45);
  marquee(ctx, 'Dosta güvəndim inandım', 330, 170, 60, s.t, 0.07);
  const fl = smooth(0, 0.5, s.t) * (1 - smooth(0.6, 1.6, s.t)), fx = lerp(-200, W + 200, s.t / 1.6);
  streak(ctx, fx - 500, 1180, fx + 500, 1180, 3, P.amber, 0.9 * fl);
  const g = ctx.createLinearGradient(0, 1250, 0, H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.75)'); ctx.fillStyle = g; ctx.fillRect(0, 1250, W, H - 1250);
  mono(ctx, 'BAKI — 02:47 — 40.4093°N', W / 2, 1290, smooth(0.2, 1, s.lt) * (1 - smooth(s.d - 0.6, s.d, s.lt)), { align: 'center', col: rgba(P.amber, 0.85), size: 20 });
  lyric(ctx, s, { y: 1540, size: 150, keys: [1], kscale: 1.05, breaks: [1, 2], fx: 'blur', kfx: 'scatter', extrude: 10 });
};
// 1 — Bunlar boş yerə gəlmir başıma
S.drops = (ctx, s) => {
  ctx.drawImage(BOKEH_BG, 0, 0); shade(ctx, 0.4);
  const hz = 1250; const g = ctx.createLinearGradient(0, hz, 0, H); g.addColorStop(0, '#0b2224'); g.addColorStop(1, '#000'); ctx.fillStyle = g; ctx.fillRect(0, hz, W, H - hz);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 18; k++) { const y = hz + 20 + k * k * 2.2, ph = s.t * 2 + k; ctx.strokeStyle = rgba(P.amber, 0.06 + 0.04 * Math.sin(ph)); ctx.lineWidth = 2; ctx.beginPath(); for (let x = 0; x <= W; x += 40) ctx.lineTo(x, y + Math.sin(x * 0.02 + ph) * (3 + k)); ctx.stroke(); }
  ctx.restore();
  streak(ctx, 0, hz, W, hz, 1.5, P.amber, 0.3);
  const r = rng(12);
  for (let k = 0; k < 30; k++) {
    const x = r() * W, ph = r() * 1.6, per = 0.9 + r() * 0.8, tt = ((s.t + ph) % per) / per, d = 0.3 + r() * 0.7;
    const yF = lerp(-100, hz + 40 + d * 500, eIn(clamp(tt / 0.55)));
    if (tt < 0.55) { ctx.fillStyle = rgba('#d9f2ee', 0.55 * d); ctx.beginPath(); ctx.ellipse(x, yF, 3 * d, 26 * d, 0, 0, TAU); ctx.fill(); }
    else { const q = (tt - 0.55) / 0.45; ctx.strokeStyle = rgba(P.amber, 0.45 * (1 - q) * d); ctx.lineWidth = 2 * d; ctx.beginPath(); ctx.ellipse(x, hz + 40 + d * 500, 200 * q * d, 30 * q * d, 0, 0, TAU); ctx.stroke(); }
  }
  const kw = s.words[4]; const hb = s.t - kw.s;
  if (hb > -0.3) {
    const yy = lerp(-60, 700, eIn(clamp((hb + 0.3) / 0.3)));
    if (hb < 0) { ctx.fillStyle = rgba('#e9fffb', 0.9); ctx.beginPath(); ctx.ellipse(W / 2, yy, 16, 64, 0, 0, TAU); ctx.fill(); }
    else for (let k = 0; k < 4; k++) { const q = clamp((hb - k * 0.1) / 1.1); if (q > 0) { ctx.strokeStyle = rgba(k % 2 ? P.mint : P.amber, 0.75 * (1 - q)); ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(W / 2, 700, 560 * eOut(q), 160 * eOut(q), 0, 0, TAU); ctx.stroke(); } }
    sparks(ctx, s.t, kw.s, W / 2, 700, 24, '#dff7f3', 41, 700);
  }
  rain(ctx, s.t, 21, 160, 0.3, 80);
  mono(ctx, '[ 02 ] DAMLA', 80, 250, 0.7, { size: 18 });
  lyric(ctx, s, { y: 520, size: 120, keys: [4], kscale: 1.55, breaks: [2, 4], fx: 'drop', kfx: 'stamp' });
};
// 2 — Yazdın hər şeyi yaddaşıma — fogged glass
const FOG = canvas(), FX = FOG.getContext('2d');
S.glass = (ctx, s) => {
  const dx = Math.sin(s.t * 0.4) * 30;
  ctx.drawImage(BOKEH_BG, dx - 40, -40, W + 80, H + 80);
  glow(ctx, W / 2, 900, 1000, P.amber, 0.75); glow(ctx, W * 0.2, 700, 600, P.red, 0.5); glow(ctx, W * 0.8, 1100, 600, P.mint, 0.35);
  FX.globalCompositeOperation = 'source-over'; FX.clearRect(0, 0, W, H);
  const fg = FX.createLinearGradient(0, 0, 0, H); fg.addColorStop(0, 'rgba(34,52,54,0.94)'); fg.addColorStop(1, 'rgba(14,24,26,0.96)'); FX.fillStyle = fg; FX.fillRect(0, 0, W, H);
  const r = rng(77); FX.fillStyle = 'rgba(200,225,222,0.2)'; for (let k = 0; k < 320; k++) { FX.beginPath(); FX.arc(r() * W, r() * H, 1 + r() * 4, 0, TAU); FX.fill(); }
  FX.globalCompositeOperation = 'destination-out';
  const r2 = rng(8); FX.lineCap = 'round';
  for (let k = 0; k < 9; k++) { const x = r2() * W, sp = 120 + r2() * 260, len = ((s.t * sp + r2() * 2000) % 2400); FX.strokeStyle = 'rgba(0,0,0,0.85)'; FX.lineWidth = 6 + r2() * 6; FX.beginPath(); FX.moveTo(x, len - 500); for (let y = len - 500; y < len; y += 40) FX.lineTo(x + Math.sin(y * 0.02 + k) * 10, y); FX.stroke(); }
  lyric(FX, s, { y: 880, size: 150, f: 'PFI', kf: 'PFBI', keys: [3], kscale: 1.15, track: 0, lower: true, col: '#000', kfill: 'solid', kcol: '#000', shadow: false, kglow: false, breaks: [1, 3], fx: 'type', kfx: 'rise', cursor: '#000' });
  ctx.drawImage(FOG, 0, 0);
  mono(ctx, 'yaddaş.txt — yazılır…', 80, 1500, smooth(0, 0.5, s.lt), { col: rgba(P.cream, 0.55), size: 20 });
};
// 3 — Ona görə hər kəsə yadlaşıram — film strips
S.film = (ctx, s) => {
  ctx.fillStyle = '#030505'; ctx.fillRect(0, 0, W, H);
  for (let k = 0; k < 4; k++) {
    const y = 160 + k * 440, dir = k % 2 ? 1 : -1, off = (s.t * 160 * dir) % 360;
    ctx.save(); ctx.translate(0, y); ctx.rotate(dir * 0.05);
    ctx.fillStyle = '#0b0d0d'; ctx.fillRect(-100, 0, W + 200, 300);
    for (let i = -2; i < 6; i++) {
      const fx = i * 360 + off; ctx.fillStyle = '#000'; ctx.fillRect(fx + 20, 40, 320, 220);
      const rr = rng(k * 50 + ((i + 100) % 7));
      for (let q = 0; q < 6; q++) glow(ctx, fx + 40 + rr() * 280, 60 + rr() * 180, 20 + rr() * 60, [P.amber, P.red, P.mint][Math.floor(rr() * 3)], 0.4);
      ctx.fillStyle = 'rgba(0,0,0,0.3)'; ctx.fillRect(fx + 20, 40, 320, 220);
      ctx.fillStyle = '#1e2222'; for (let h = 0; h < 9; h++) { ctx.fillRect(fx + 10 + h * 40, 12, 20, 14); ctx.fillRect(fx + 10 + h * 40, 274, 20, 14); }
      mono(ctx, String(12 + i + k * 7).padStart(2, '0') + 'A', fx + 30, 296, 0.6, { size: 14, col: P.amber });
    }
    ctx.restore();
  }
  shade(ctx, 0.5);
  ctx.save(); ctx.fillStyle = P.red; ctx.globalAlpha = Math.sin(s.t * 6) > 0 ? 1 : 0.2; ctx.beginPath(); ctx.arc(96, 238, 9, 0, TAU); ctx.fill(); ctx.restore();
  mono(ctx, 'REC  00:0' + Math.floor(s.t) + ':' + String(Math.floor((s.t % 1) * 24)).padStart(2, '0'), 116, 246, 0.85, { size: 20 });
  const lay = lyric(ctx, s, { y: 960, size: 132, keys: [4], kscale: 1.2, breaks: [2, 4], fx: 'rise', kfx: 'scatter' });
  const kw = lay.items[4]; const dd = s.t - kw.w.e;
  if (dd > 0) for (const [k, col] of [[1, P.red], [-1, P.mint]]) { ctx.save(); ctx.globalAlpha = 0.35 * clamp(dd * 3); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = col; ctx.font = font(kw.f, kw.sz); ctx.fillText(kw.str, kw.x + k * dd * 40, kw.y + k * dd * 10); ctx.restore(); }
};
// 4 — Bir anda dayandım, ayıldım
S.freeze = (ctx, s) => {
  const fr = s.words[2].s, aw = s.words[3].s, frozen = s.t >= fr && s.t < aw;
  city(ctx, frozen ? fr : s.t, { hz: 1300, cam: (frozen ? fr : s.t) * 40, roadSpeed: frozen ? 0 : 0.5, cars: 1 });
  rain(ctx, s.t, 8, 340, frozen ? 0.85 : 0.4, 60, 0.12, 2400, '#cfe9e6', frozen ? fr : 0);
  if (frozen) { shade(ctx, 0.3, '10,30,30'); mono(ctx, '❚❚ PAUSE', 80, 260, Math.sin(s.t * 8) > 0 ? 0.9 : 0.3, { size: 28, col: P.cream }); brackets(ctx, 60, 200, W - 120, H - 420, P.cream, 0.5); }
  const tx = 900, ty = 330;
  ctx.fillStyle = '#060808'; ctx.fillRect(tx - 55, ty - 60, 110, 330); ctx.fillRect(tx - 6, ty + 270, 12, 700);
  const red = s.t >= fr - 0.05;
  [[P.red, red], [P.amber, false], ['#3cff9a', !red]].forEach(([c, on], i) => { ctx.fillStyle = on ? c : '#151a1a'; ctx.beginPath(); ctx.arc(tx, ty + 10 + i * 100, 36, 0, TAU); ctx.fill(); if (on) glow(ctx, tx, ty + 10 + i * 100, 300, c, 0.5); });
  lyric(ctx, s, { y: 1080, size: 150, keys: [3], kscale: 1.25, breaks: [2, 3], fx: 'rise', kfx: 'stamp', kfill: 'chrome', kcol: P.white, extrude: 8, kextrude: false });
  const fl = hit(s.t, aw, 6); if (fl > 0.01) { ctx.fillStyle = `rgba(255,250,240,${0.75 * fl})`; ctx.fillRect(0, 0, W, H); }
  if (s.t > aw) s.fx.ca = Math.max(s.fx.ca, 14 * hit(s.t, aw, 5));
};
// 5 — Deyəsən nəsə gəlmir xoşuva — neon sign + floor reflection
S.neon = (ctx, s) => {
  ctx.drawImage(BRICK, 0, 0);
  const lay = layoutLine(s.words, { y: 820, size: 150, f: 'OswL', kf: 'PFI', keys: [3], kscale: 1.4, breaks: [1, 2, 3] });
  const fy = 1420;
  const drawNeon = (alpha) => {
    for (const it of lay.items) {
      const on = s.t - it.w.s;
      if (on < -0.02) { ctx.save(); ctx.globalAlpha = 0.5 * alpha; ctx.strokeStyle = 'rgba(70,50,50,0.5)'; ctx.lineWidth = 2; tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', 1, { stroke: -1, rise: 0 }); ctx.restore(); continue; }
      const flick = on < 0.35 ? (noise1(s.t * 40, it.i) > 0.45 ? 1 : 0.15) : 0.92 + 0.08 * Math.sin(s.t * 50 + it.i);
      const col = it.isKey ? P.neon : P.amber;
      glow(ctx, it.x + it.wd / 2, it.y - it.sz * 0.35, it.wd * 0.9, col, 0.2 * flick * alpha);
      neonStroke(ctx, () => tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', 1, { stroke: -1, rise: 0 }), col, flick * alpha, 5);
      ctx.save(); ctx.globalAlpha = 0.35 * flick * alpha; ctx.fillStyle = col; tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', 1, { rise: 0 }); ctx.restore();
    }
  };
  const g = ctx.createLinearGradient(0, fy, 0, H); g.addColorStop(0, '#0d0a0a'); g.addColorStop(1, '#000'); ctx.fillStyle = g; ctx.fillRect(0, fy, W, H - fy);
  drawNeon(1);
  ctx.save(); ctx.beginPath(); ctx.rect(0, fy, W, H - fy); ctx.clip(); ctx.translate(0, 2 * fy); ctx.scale(1, -1); drawNeon(0.2); ctx.restore();
  neonStroke(ctx, () => { ctx.beginPath(); ctx.roundRect(140, 430, W - 280, 960, 40); ctx.stroke(); }, P.mint, 0.45 * (s.t > s.words[0].s ? 1 : 0.2), 3);
  glow(ctx, W / 2, 900, 900, P.neon, 0.05 + 0.05 * beatPulse(s.t));
  mono(ctx, 'OPEN 24/7', W / 2, 395, 0.8 * (noise1(s.t * 10, 2) > 0.3 ? 1 : 0.3), { align: 'center', col: P.mint, size: 24 });
  vignetteRect(ctx, 0.55);
};
// 6 — Hər səfərində savaşdım özümlə — text vs its glitching reflection
const REF = canvas(W, 900), RX = REF.getContext('2d');
S.mirror = (ctx, s) => {
  const hz = 1080;
  city(ctx, s.t, { hz, cam: s.t * 30, lamps: false, cars: 0.6, roadSpeed: 0.2 }); shade(ctx, 0.35);
  const o = { y: 740, size: 130, keys: [3], kscale: 1.4, breaks: [1, 3], fx: 'rise', kfx: 'stamp' };
  RX.clearRect(0, 0, W, 900); RX.save(); RX.translate(0, -260); lyric(RX, s, { ...o, shadow: false, kglow: false, col: P.neon, kfill: 'red' }); RX.restore();
  lyric(ctx, s, o);
  const gl = noise1(s.t * 6, 9) > 0.7 ? 1 : 0;
  ctx.save(); ctx.globalAlpha = 0.5;
  for (let y = 0; y < 900; y += 6) { const off = Math.sin(y * 0.05 + s.t * 5) * (4 + y * 0.03) + (gl && ((y / 6) % 7 < 2) ? 40 : 0); ctx.drawImage(REF, 0, 900 - y - 6, W, 6, off, hz + y * 0.9, W, 6); }
  ctx.restore();
  streak(ctx, 0, hz, W, hz, 1.2, P.amber, 0.35);
  mono(ctx, 'MƏN', 80, hz - 20, 0.6, { col: P.amber, size: 18 }); mono(ctx, 'MƏN ↺', 80, hz + 40, 0.6, { col: P.neon, size: 18 });
};
// 7 — Daha həyatla mırtdaşıram — sodium tunnel at speed
S.tunnel = (ctx, s) => {
  ctx.fillStyle = '#020303'; ctx.fillRect(0, 0, W, H);
  const cx = W / 2 + Math.sin(s.t * 0.7) * 40, cy = 800;
  for (let i = 0; i < 18; i++) {
    const z = ((i / 18 + s.t * 0.38) % 1), sc = 0.05 + Math.pow(z, 2.4) * 3.2, w = 700 * sc, h = 1100 * sc, a = clamp(z * 1.5) * (1 - smooth(0.85, 1, z));
    ctx.strokeStyle = rgba(P.sodium, 0.22 * a); ctx.lineWidth = 2 + 10 * sc; ctx.strokeRect(cx - w / 2, cy - h / 2, w, h);
    for (const sd of [-1, 1]) glow(ctx, cx + sd * w * 0.42, cy - h * 0.5, 60 * sc + 4, P.gold, 0.8 * a);
  }
  const r = rng(2); for (let k = 0; k < 40; k++) { const a = r() * TAU, z = ((r() + s.t * 0.8) % 1), d = 100 + z * z * 1400; streak(ctx, cx + Math.cos(a) * d, cy + Math.sin(a) * d, cx + Math.cos(a) * (d + 80 * z), cy + Math.sin(a) * (d + 80 * z), 1.5, P.gold, 0.5 * z); }
  glow(ctx, cx, cy, 300, P.sodium, 0.12);
  mono(ctx, `${Math.floor(120 + s.lt * 30)} KM/S`, W - 80, 250, 0.7, { align: 'right', col: P.amber, size: 22 });
  lyric(ctx, s, { y: 1460, size: 150, keys: [2], kscale: 1.0, breaks: [2], fx: 'blur', kfx: 'rise', extrude: 12 });
};
// 8 — Bir günüm əvəzdi min aya — split-flap board
function flap(ctx, x, y, w, h, ch, prog, col) {
  ctx.fillStyle = '#101213'; ctx.fillRect(x, y, w, h);
  ctx.fillStyle = col; ctx.font = font('OswB', h * 0.86); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); const sq = 1 - Math.abs(Math.sin(prog * Math.PI)) * 0.85; ctx.translate(x + w / 2, y + h / 2); ctx.scale(1, sq); ctx.fillText(ch, 0, 4); ctx.restore();
  ctx.textBaseline = 'alphabetic'; ctx.fillStyle = '#000'; ctx.fillRect(x, y + h / 2 - 2, w, 4);
}
const ABC = 'ABCÇDEƏFGĞHXIİJKQLMNOÖPRSŞTUÜVYZ';
S.counter = (ctx, s) => {
  ctx.fillStyle = '#040606'; ctx.fillRect(0, 0, W, H); glow(ctx, W / 2, 620, 800, P.amber, 0.08);
  for (let row = 0; row < 3; row++) for (let i = 0; i < 12; i++) {
    const ch = [...ABC][Math.floor(noise1(s.t * 6 + i * 0.7, row + 3) * 33) % 33];
    flap(ctx, 74 + i * 78, 180 + row * 70, 70, 60, ch, (s.t * 6 + i * 0.3) % 1, rgba(P.cream, 0.5));
  }
  const kw = s.words[3], sp = s.words[1].s;
  let n = 1; if (s.t > sp) n = Math.max(1, Math.floor(lerp(1, 999, eIn(clamp((s.t - sp) / (kw.s - sp + 0.01)))))); if (s.t >= kw.s) n = 1000;
  const str = String(n).padStart(4, '0'), fw = 200, fh = 300, x0 = W / 2 - (fw * 4 + 30) / 2;
  [...str].forEach((c, i) => flap(ctx, x0 + i * (fw + 10), 470, fw, fh, c, s.t >= kw.s ? hit(s.t, kw.s, 6) : (s.t > sp ? (s.t * 9 + i * 0.3) % 1 : 0), s.t >= kw.s ? P.amber : P.cream));
  mono(ctx, 'GÜN', x0, 820, 0.7, { size: 20 }); mono(ctx, s.t >= kw.s ? 'STATUS: ƏVƏZ OLUNDU' : 'STATUS: SAYILIR…', x0 + fw * 4 + 30, 820, 0.8, { align: 'right', size: 20, col: s.t >= kw.s ? P.amber : P.cream });
  if (s.t >= kw.s) { glow(ctx, W / 2, 620, 650, P.amber, 0.28 * hit(s.t, kw.s, 3)); s.fx.ca = Math.max(s.fx.ca, 8 * hit(s.t, kw.s, 6)); }
  lyric(ctx, s, { y: 1300, size: 132, keys: [3, 4], kscale: 1.25, breaks: [2, 3], fx: 'drop', kfx: 'stamp' });
};
// 9 — Bu boyda dünyada tənhayam — top-down city, radar, 1 / 8 000 000 000
S.map = (ctx, s) => {
  const z = lerp(1.7, 0.55, eIO(s.u)), rot = 0.3 + s.u * 0.12;
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 760); ctx.rotate(rot); ctx.scale(z, z); ctx.drawImage(GRID, -1500, -1500);
  const r = rng(3);
  for (let k = 0; k < 140; k++) { const lane = Math.floor(r() * 20) * 150 - 1500 + 11, sp = 80 + r() * 140, ph = r() * 3000, vert = r() < 0.5, p = ((ph + s.t * sp) % 3000) - 1500; const [x, y] = vert ? [lane, p] : [p, lane]; ctx.fillStyle = r() < 0.5 ? 'rgba(255,60,70,0.9)' : 'rgba(255,240,210,0.9)'; ctx.fillRect(x - 3, y - 3, 6, 6); }
  ctx.restore();
  ctx.save(); ctx.translate(W / 2, 760); ctx.rotate(s.t * 2); const sg = ctx.createLinearGradient(0, 0, 600, 0); sg.addColorStop(0, rgba(P.mint, 0.25)); sg.addColorStop(1, rgba(P.mint, 0)); ctx.fillStyle = sg; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 700, -0.25, 0); ctx.closePath(); ctx.fill(); ctx.restore();
  for (const rr of [150, 300, 450]) ring(ctx, W / 2, 760, rr, P.mint, 0.12, 1.5);
  const tw = s.words[3].s;
  glow(ctx, W / 2, 760, 120, P.amber, 0.8); glow(ctx, W / 2, 760, 18, P.white, 1);
  if (s.t > tw) { const q = ((s.t - tw) % 1.2) / 1.2; ring(ctx, W / 2, 760, 30 + q * 220, P.amber, 0.8 * (1 - q)); }
  brackets(ctx, W / 2 - 60, 700, 120, 120, P.amber, 0.8, 24);
  vignetteRect(ctx, 0.7);
  mono(ctx, s.t > tw ? '1 / 8 000 000 000' : '— / 8 000 000 000', W / 2, 1010, smooth(0.2, 0.8, s.lt), { align: 'center', col: s.t > tw ? P.amber : rgba(P.mint, 0.7), size: 28 });
  lyric(ctx, s, { y: 1400, size: 130, keys: [3], kscale: 1.4, breaks: [2, 3], fx: 'rise', kfx: 'scatter' });
};
// 10 — Sevdim, düşdüm bəlaya — neon heart falls, ECG flatlines
S.heart = (ctx, s) => {
  ctx.drawImage(BRICK, 0, 0); shade(ctx, 0.45);
  const dw = s.words[1].s, bw = s.words[2].s, fall = s.t > dw ? eIn(clamp((s.t - dw) / 0.7)) : 0;
  const hy = 620 + fall * 280, rot = fall * 0.35;
  let on = s.t > s.words[0].s - 0.1 ? 1 : 0.15; if (s.t > bw) on = noise1(s.t * 30, 3) > 0.55 ? 0.9 : 0.06;
  ctx.save(); ctx.translate(W / 2, hy); ctx.rotate(rot); ctx.scale(1.6, 1.6);
  glow(ctx, 0, -60, 420, P.neon, 0.25 * on); neonStroke(ctx, () => ctx.stroke(heartPath), P.neon, on, 5); ctx.restore();
  sparks(ctx, s.t, bw, W / 2, hy, 30, P.gold, 17, 600);
  ctx.strokeStyle = '#151515'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(W / 2 - 200, 0); ctx.lineTo(W / 2 - 160 + fall * 80, hy - 300); ctx.stroke();
  ctx.save(); ctx.strokeStyle = rgba(P.neon, 0.8); ctx.lineWidth = 3; ctx.beginPath();
  for (let x = 0; x <= W; x += 6) { const ph = (x / W) * 4 - s.t * 2, k = ph - Math.floor(ph); const beat = s.t < bw ? (k > 0.45 && k < 0.5 ? -120 : k >= 0.5 && k < 0.55 ? 60 : 0) : 0; ctx.lineTo(x, 1130 + beat); }
  ctx.stroke(); ctx.restore();
  mono(ctx, s.t < bw ? '♥ 103 BPM' : '♥ --- BPM', 80, 1080, 0.8, { col: P.neon, size: 22 });
  lyric(ctx, s, { y: 1460, size: 140, keys: [2], kscale: 1.45, breaks: [1, 2], fx: 'rise', kfx: 'stamp', kfill: 'red', kcol: P.neon });
};
// 11 — Başıma gələnlər — riser
S.riser = (ctx, s) => {
  ctx.fillStyle = '#050102'; ctx.fillRect(0, 0, W, H);
  const pr = clamp(s.lt / s.d);
  glow(ctx, W / 2, H / 2, 1100, P.red, 0.1 + 0.28 * pr * (0.6 + 0.4 * Math.sin(s.t * 20)));
  for (let k = 0; k < 14; k++) { const y = (k / 14) * H + (s.t * 1100) % (H / 14); ctx.fillStyle = rgba(P.red, 0.05 + 0.1 * pr); ctx.fillRect(0, y, W, 2); }
  const left = C.BEATS.filter((b) => b > s.t && b < 27.75).length;
  mono(ctx, `DROP  T-${String(left).padStart(2, '0')}`, W / 2, 560, 0.9, { align: 'center', col: P.red, size: 30, f: 'MonoB' });
  const sh = pr * 12; ctx.save(); ctx.translate(Math.sin(s.t * 70) * sh, Math.cos(s.t * 63) * sh);
  lyric(ctx, s, { y: H / 2 + 40, size: 200, f: 'Anton', track: 0.01, breaks: [1], fx: 'scatter', extrude: 14, extCol: '#3b0008' });
  ctx.restore();
  s.fx.ca = Math.max(s.fx.ca, pr * 8);
};
// 12 — DROP: vay ×5
function vaySlam(ctx, s, k, sty, cityO) {
  const w = s.words[k], h = hit(s.t, w.s, 7), txt = sty.f === 'PFBI' ? 'Vay' : 'VAY', f = sty.f || 'Anton';
  const size = fitSize(txt, f, 1000, 0.02) * (1 + 0.16 * h), y = H / 2 + size * 0.36;
  if (sty.inside) { textFill(ctx, (x) => bigWord(x, txt, W / 2, y, size, { f, col: '#fff' }), (x) => { x.drawImage(cityTex(s.t, cityO), 0, 0); x.fillStyle = 'rgba(255,40,60,0.25)'; x.fillRect(0, 0, W, H); }); bigWord(ctx, txt, W / 2, y, size, { f, stroke: 3, col: P.cream }); }
  else if (sty.fill === 'gold') { ctx.save(); ctx.fillStyle = goldFill(ctx, y - size * 0.75, y); tracked(ctx, txt, W / 2, y, f, size, size * 0.02, 'center'); ctx.restore(); }
  else bigWord(ctx, txt, W / 2, y, size, { f, ...sty });
  ring(ctx, W / 2, H / 2, 200 + 900 * (1 - h), P.cream, 0.5 * h, 6);
  if (h > 0.5) { ctx.fillStyle = `rgba(255,255,255,${0.35 * (h - 0.5)})`; ctx.fillRect(0, 0, W, H); }
  s.fx.ca = Math.max(s.fx.ca, 16 * h);
}
const VAYSTY = [{ inside: true }, { col: P.red }, { stroke: 7, col: P.cream }, { inside: true }, { f: 'PFBI', fill: 'gold' }];
S.drop = (ctx, s) => {
  const b = beatPulse(s.t, 6), z = 1.05 + 0.05 * b, co = { hz: 1350, cam: s.t * 260, roadSpeed: 2.2, cars: 3, red: 1.6, towerBeat: 1 };
  ctx.save(); ctx.translate(W / 2, H * 0.6); ctx.scale(z, z); ctx.translate(-W / 2, -H * 0.6); city(ctx, s.t, co); ctx.restore();
  shade(ctx, 0.5, '30,0,4');
  marquee(ctx, 'vay vay vay', 300, 200, -600, s.t, 0.12, { col: P.red }); marquee(ctx, 'vay vay vay', 1800, 200, 600, s.t, 0.12, { col: P.amber });
  const k = vayIdx(s, s.t);
  if (k >= 0) vaySlam(ctx, s, k, VAYSTY[k % VAYSTY.length], { hz: 1250, cam: s.t * 260, roadSpeed: 2.2, cars: 3, red: 2, towerBeat: 1 });
};
// 13 — VAY poster rows
S.grid = (ctx, s) => {
  city(ctx, s.t, { hz: 1500, cam: s.t * 200, roadSpeed: 1.6, cars: 2.5, red: 1.3, towerBeat: 1 }); shade(ctx, 0.6);
  const k = vayIdx(s, s.t), rowH = 300;
  const sty = [{ f: 'Anton', col: P.cream }, { f: 'Unb', stroke: 3, col: P.red }, { f: 'PFBI', col: P.amber }, { f: 'Anton', stroke: 3, col: P.cream }, { f: 'Unb', col: P.red }];
  for (let j = 0; j <= k; j++) {
    const w = s.words[j], h = hit(s.t, w.s, 8), y = 330 + j * rowH, st = sty[j], txt = st.f === 'PFBI' ? 'Vay' : 'VAY';
    const size = fitSize(txt, st.f, st.f === 'Unb' ? 560 : 520, 0.02);
    const slide = (j % 2 ? 1 : -1) * ((1 - eOut(clamp((s.t - w.s) / 0.15))) * 700 + (s.t - w.s) * 60);
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(1 + 0.2 * h, 1 + 0.2 * h); ctx.translate(-W / 2, -y);
    for (const dx of [-1, 0, 1]) bigWord(ctx, txt, W / 2 + slide + dx * (size * 2.6), y + rowH * 0.36, size, { ...st, alpha: dx ? 0.25 : 1 });
    ctx.restore();
  }
  mono(ctx, `VAY × ${Math.max(0, k + 1)}`, W - 80, 1760, 0.8, { align: 'right', col: P.amber });
};
// 14 — side slams + light swipes
S.slam = (ctx, s) => {
  city(ctx, s.t, { hz: 1250, cam: s.t * 300, roadSpeed: 2.4, cars: 3, red: 1.2, towerBeat: 1, towerCol: P.amber }); shade(ctx, 0.5);
  const k = vayIdx(s, s.t);
  for (let j = 0; j <= k; j++) {
    const w = s.words[j], q = eOut(clamp((s.t - w.s) / 0.18)), side = j % 2 ? 1 : -1, y = 360 + j * 318, x = W / 2 + side * (1 - q) * 900;
    streak(ctx, x - side * 1200, y - 60, x + side * 200, y - 60, 6, j % 2 ? P.red : P.amber, 0.6 * hit(s.t, w.s, 5));
    const sty = j === 4 ? { f: 'PFBI', col: P.amber } : j % 2 ? { f: 'Unb', col: P.red } : { col: P.cream };
    const txt = j === 4 ? 'Vay' : 'VAY', size = j % 2 && j !== 4 ? 230 : 290;
    ctx.save(); ctx.translate(x, y); ctx.rotate(side * -0.08);
    if (q < 1) for (let g = 1; g <= 3; g++) bigWord(ctx, txt, side * g * 70 * (1 - q), 90, size, { ...sty, alpha: 0.2 });
    bigWord(ctx, txt, 0, 90, size, sty);
    ctx.restore();
  }
  const gap = smooth(s.words[4].e + 0.3, s.words[4].e + 0.9, s.t);
  if (gap > 0) shade(ctx, 0.55 * gap);
};
// 15 — Başıma gələnlər — magazine cover
S.page = (ctx, s) => {
  ctx.fillStyle = P.cream; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.beginPath(); ctx.rect(80, 1180, W - 160, 470); ctx.clip(); ctx.translate(0, -100); ctx.drawImage(cityTex(s.t, { hz: 1500, cam: s.t * 120, red: 1.6, cars: 2 }), 0, 0); ctx.restore();
  ctx.save(); ctx.fillStyle = 'rgba(255,40,60,0.18)'; ctx.fillRect(80, 1180, W - 160, 470); ctx.restore();
  ctx.fillStyle = P.red; ctx.fillRect(80, 200, W - 160, 14);
  bigWord(ctx, 'VELIZAR', 80, 400, 170, { f: 'Anton', col: '#0b0b0b', align: 'left' });
  mono(ctx, 'NO. 01  ·  VAY VAY VAY  ·  2026', 84, 460, 1, { col: '#0b0b0b', size: 20 });
  lyric(ctx, s, { y: 860, size: 200, f: 'PFBI', kf: 'PFBI', track: 0, keys: [1], kscale: 1, kfill: 'red', col: '#0b0b0b', shadow: false, kglow: false, breaks: [1], align: ['left', 'right'], fx: 'stamp', kfx: 'stamp' });
  for (let i = 0; i < 34; i++) { const r = rng(i); ctx.fillStyle = '#0b0b0b'; ctx.fillRect(W - 360 + i * 8, 1700, 1 + Math.floor(r() * 4), 70); }
  mono(ctx, 'NƏQƏRAT — II', 80, 1760, 1, { col: '#0b0b0b', size: 20 });
};
// 16 — VAY tunnel
S.vtunnel = (ctx, s) => {
  ctx.fillStyle = '#030001'; ctx.fillRect(0, 0, W, H);
  const k = vayIdx(s, s.t);
  for (let j = 0; j < 16; j++) {
    const z = ((j / 16 + s.t * 0.55) % 1), sc = 0.06 + Math.pow(z, 2.5) * 2.4, a = clamp(z * 2) * (1 - smooth(0.8, 1, z));
    ctx.save(); ctx.translate(W / 2, 900); ctx.scale(sc, sc); ctx.rotate((1 - z) * 0.5 * Math.sin(s.t));
    bigWord(ctx, 'VAY', 0, 120, 340, { f: j % 2 ? 'Unb' : 'Anton', stroke: 3 / sc, col: j % 3 === 0 ? P.red : j % 3 === 1 ? P.amber : P.mint, alpha: a * (k >= 0 ? 0.85 : 0.3) });
    ctx.restore();
  }
  if (k >= 0) {
    const w = s.words[k], h = hit(s.t, w.s, 8), size = 460 * (1 + 0.2 * h);
    glow(ctx, W / 2, 900, 650, P.red, 0.3 * h + 0.1);
    textFill(ctx, (x) => bigWord(x, 'VAY', W / 2, 900 + size * 0.36, size, { col: '#fff' }), (x) => { x.fillStyle = goldFill(x, 900 - size * 0.4, 900 + size * 0.36, k % 2 ? 'red' : 'gold'); x.fillRect(0, 0, W, H); });
    for (let j = 0; j < 5; j++) { ctx.fillStyle = j <= k ? P.red : rgba(P.cream, 0.25); ctx.fillRect(W / 2 - 170 + j * 70, 1270, 50, 8); }
    s.fx.ca = Math.max(s.fx.ca, 10 * h);
  }
};
// 17 — skyline equaliser: V · A · Y
S.eq = (ctx, s) => {
  ctx.fillStyle = '#020505'; ctx.fillRect(0, 0, W, H);
  const r = rng(44), n = 18, bw = W / n;
  for (let i = 0; i < n; i++) {
    const base = 300 + r() * 500, hh = base * (0.5 + 0.9 * bass(s.t - i * 0.01)) + 60 * beatPulse(s.t + i * 0.02, 8), x = i * bw;
    ctx.fillStyle = '#071416'; ctx.fillRect(x + 3, H - hh, bw - 6, hh);
    for (let y = H - hh + 16; y < H - 10; y += 22) { ctx.fillStyle = r() < 0.4 ? rgba(P.amber, 0.5) : 'rgba(0,0,0,0)'; ctx.fillRect(x + 12, y, bw - 24, 6); }
    ctx.fillStyle = rgba(i % 4 === 0 ? P.red : P.amber, 0.9); ctx.fillRect(x + 3, H - hh - 6, bw - 6, 6);
  }
  marquee(ctx, 'vay vay vay', 300, 160, 300, s.t, 0.1, { col: P.amber });
  const k = vayIdx(s, s.t);
  if (k >= 0) {
    const w = s.words[k], h = hit(s.t, w.s, 9);
    ['V', 'A', 'Y'].forEach((c, i) => { const d = clamp((s.t - w.s - i * 0.06) / 0.16), y = lerp(-200, 920, eBack(d, 1.2));
      bigWord(ctx, c, W / 2 + (i - 1) * 300, y, 460 * (1 + 0.1 * h), { f: 'Anton', col: k % 2 ? (i === 1 ? P.red : P.cream) : (i === 1 ? P.cream : P.red) }); });
    mono(ctx, `vay  ×  ${k + 1}`, W / 2, 1050, 0.8, { align: 'center', col: P.amber, size: 26 });
  }
};
// 18 — kaleidoscope
const Q = canvas(W / 2, H / 2), QX = Q.getContext('2d');
S.kaleido = (ctx, s) => {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  QX.setTransform(1, 0, 0, 1, 0, 0); QX.fillStyle = '#060102'; QX.fillRect(0, 0, W / 2, H / 2);
  const k = vayIdx(s, s.t), hh = k >= 0 ? hit(s.t, s.words[k].s, 7) : 0;
  QX.save(); QX.translate(W / 2, H / 2); QX.rotate(s.t * 0.6 + hh * 0.3);
  for (let j = 0; j < 8; j++) { QX.rotate(TAU / 8); QX.save(); QX.translate(240 + 50 * hh, 0); bigWord(QX, 'VAY', 0, 40, 120, { f: j % 2 ? 'Unb' : 'Anton', stroke: 3, col: j % 2 ? P.red : P.amber }); QX.restore(); }
  QX.restore(); glow(QX, W / 2, H / 2, 500, P.red, 0.2 + 0.4 * hh);
  for (const [sx, sy] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) { ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(sx, sy); ctx.drawImage(Q, -W / 2, -H / 2); ctx.restore(); }
  if (k >= 0) { const size = 340 * (1 + 0.2 * hh); ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 50; bigWord(ctx, k === 4 ? 'Vay' : 'VAY', W / 2, H / 2 + size * 0.36, size, k === 4 ? { f: 'PFBI', col: P.amber } : { col: P.cream }); ctx.restore(); s.fx.ca = Math.max(s.fx.ca, 8 * hh); }
  const gap = smooth(s.words[4].e + 0.3, s.words[4].e + 1, s.t); if (gap > 0) shade(ctx, 0.55 * gap);
};
// 19 — Başıma gələnlər — street, calm before the last wave
S.street2 = (ctx, s) => {
  city(ctx, s.t, { hz: 1100, cam: s.t * 60, roadSpeed: 0.8, red: 1, cars: 1.2 }); rain(ctx, s.t, 15, 200, 0.4); shade(ctx, 0.3);
  marquee(ctx, 'başıma gələnlər', 420, 160, -120, s.t, 0.08);
  lyric(ctx, s, { y: 1480, size: 160, keys: [1], kscale: 1.15, breaks: [1], fx: 'blur', kfx: 'scatter', kfill: 'red', kcol: P.neon, extrude: 10 });
};
// 20 — final barrage
S.barrage = (ctx, s) => {
  const k = vayIdx(s, s.t), co = { hz: 1400, cam: s.t * 320, roadSpeed: 2.5, cars: 3, red: 1.6, towerBeat: 1 };
  city(ctx, s.t, co); shade(ctx, 0.5, '10,0,2');
  marquee(ctx, 'vay vay vay', 260, 220, 700, s.t, 0.12, { col: P.cream }); marquee(ctx, 'vay vay vay', 1820, 220, -700, s.t, 0.12, { col: P.red });
  if (k >= 0) {
    const sty = [{ inside: true }, { stroke: 7, col: P.red }, { f: 'PFBI', fill: 'gold' }, { f: 'Unb', col: P.red }, { inside: true }][k];
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate([0, -0.06, 0.05, 0, -0.03][k]); ctx.translate(-W / 2, -H / 2);
    if (k === 4) { const sz = fitSize('VAY', 'Anton', 1000, 0.02); for (let j = 0; j < 4; j++) bigWord(ctx, 'VAY', W / 2 + (j - 1.5) * 22, H / 2 + sz * 0.36 + (j - 1.5) * 22, sz, { stroke: 2, col: [P.red, P.amber, P.mint, P.red][j], alpha: 0.6 }); }
    vaySlam(ctx, s, k, sty, { ...co, hz: 1250, red: 2 });
    ctx.restore();
  }
};
// 21 — outro
S.outro = (ctx, s) => {
  const drop = 50.63, dp = s.t >= drop, co = { hz: 1450, cam: s.t * (dp ? 260 : 60), roadSpeed: dp ? 2.2 : 0.6, cars: dp ? 3 : 1, red: dp ? 1.6 : 0.7, towerBeat: dp ? 1 : 0 };
  city(ctx, s.t, co); shade(ctx, 0.6);
  const b = beatPulse(s.t, 6) * (dp ? 1 : 0.3), bi = C.BEATS.filter((x) => x <= s.t && x >= drop);
  if (dp) {
    bi.slice(-6).forEach((bt, j, arr) => { const q = clamp((s.t - bt) / 1.6), r = rng(Math.floor(bt * 100)); bigWord(ctx, 'VAY', 140 + r() * 800, 300 + r() * 1300, 160 + 260 * eOut(q), { f: r() < 0.5 ? 'Anton' : 'Unb', stroke: 3, col: arr.length - 1 === j ? P.red : P.amber, alpha: 0.8 * (1 - q) }); });
    const lb = bi[bi.length - 1]; if (lb != null) { const q = clamp((s.t - lb) / 0.35), r = rng(Math.floor(lb * 10)), y = 200 + r() * 1500; streak(ctx, lerp(-300, W + 300, q) - 400, y, lerp(-300, W + 300, q), y, 5, r() < 0.5 ? P.red : P.amber, 0.7 * (1 - q)); }
    s.fx.ca = Math.max(s.fx.ca, 6 * beatPulse(s.t, 8));
  }
  const band = smooth(s.t0 + 0.5, s.t0 + 1.5, s.t);
  ctx.save(); ctx.globalAlpha = band; ctx.fillStyle = P.red; ctx.fillRect(0, 330, W, 110); ctx.fillStyle = P.cream; ctx.fillRect(0, 1560, W, 110); ctx.restore();
  marquee(ctx, 'vay vay vay', 418, 90, 260, s.t, band, { fill: true, col: '#0b0b0b' });
  marquee(ctx, 'velizar', 1648, 90, -260, s.t, band, { fill: true, col: '#0b0b0b' });
  const tin = eOut(clamp((s.t - s.t0) / 1.4)), tr = lerp(0.4, 0.02, tin), size = fitSize('VELIZAR', 'Anton', 960, tr) * (1 + 0.07 * b), odd = dp && bi.length % 4 === 2;
  ctx.save(); ctx.globalAlpha = tin;
  if (odd) { ctx.strokeStyle = P.cream; ctx.lineWidth = 4; tracked(ctx, 'VELIZAR', W / 2, 1000, 'Anton', size, size * tr, 'center', 1, { stroke: -1, rise: 0 }); }
  else textFill(ctx, (x) => tracked(x, 'VELIZAR', W / 2, 1000, 'Anton', size, size * tr, 'center'), (x) => { x.drawImage(cityTex(s.t, { ...co, hz: 1000, red: 2 }), 0, 0); x.fillStyle = 'rgba(244,236,220,0.35)'; x.fillRect(0, 0, W, H); });
  ctx.restore();
  const vin = smooth(s.t0 + 0.8, s.t0 + 1.8, s.t);
  ctx.save(); ctx.globalAlpha = vin; if (dp) glow(ctx, W / 2, 1120, 500, P.red, 0.2 + 0.3 * b);
  ctx.fillStyle = goldFill(ctx, 1060, 1180, 'red'); ctx.font = font('PFBI', 150); ctx.textAlign = 'center'; ctx.fillText('Vay Vay Vay', W / 2, 1180); ctx.restore();
  mono(ctx, 'LYRIC VIDEO', W / 2, 1270, vin * 0.8, { align: 'center', size: 22 });
};
module.exports = { S, lyric, mono, bigWord, fitSize };
