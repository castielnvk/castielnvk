// VELIZAR — «Vay Vay Vay» — scenes (typography-first; no people). Each scene draws its world + its lyric.
const C = require('./core');
const { W, H, TAU, P, clamp, lerp, smooth, eOut, eIn, eIO, eBack, rng, noise1, up, rgba, canvas, Path2D,
  beatPulse, bass, hit, glow, streak, rain, dust, bokeh, city, meas, font, tracked } = C;
const L = require('./timing.json');

// ============================================================ lyric engine
const clean = (s) => s.replace(/[.,!?;…]+$/u, '');
function layoutLine(words, o) {
  const size = o.size || 120, kscale = o.kscale || 1.12, maxW = o.maxW || 940, keys = new Set(o.keys || []);
  const items = words.map((w, i) => {
    const isKey = keys.has(i), txt = clean(w.text);
    const f = isKey ? (o.kf || 'BodBI') : (o.f || 'OswB'), sz = isKey ? size * kscale : size;
    const str = isKey ? (o.kup ? up(txt) : txt) : up(txt), track = isKey ? 0 : sz * (o.track ?? 0.03);
    const wd = [...str].reduce((a, c) => a + meas(font(f, sz), c), 0) + track * ([...str].length - 1);
    return { w, i, isKey, str, f, sz, track, wd };
  });
  const rows = []; let row = [], rw = 0; const sp = size * 0.28;
  const brk = new Set(o.breaks || []);
  items.forEach((it) => {
    if (row.length && (rw + sp + it.wd > maxW || brk.has(it.i))) { rows.push({ items: row, w: rw }); row = []; rw = 0; }
    rw += (row.length ? sp : 0) + it.wd; row.push(it);
  });
  if (row.length) rows.push({ items: row, w: rw });
  const lh = size * (o.lh || 1.02);
  const hTot = rows.reduce((a, r) => a + Math.max(...r.items.map((i) => i.sz)) * (o.lh || 1.02), 0);
  let y = (o.y ?? H / 2) - hTot / 2;
  rows.forEach((r) => {
    const rh = Math.max(...r.items.map((i) => i.sz)) * (o.lh || 1.02); y += rh; r.y = y - rh * 0.18;
    let x = o.align === 'left' ? (o.x ?? 90) : o.align === 'right' ? (o.x ?? W - 90) - r.w : (o.x ?? W / 2) - r.w / 2;
    r.items.forEach((it) => { it.x = x; it.y = r.y; x += it.wd + sp; });
  });
  return { items, rows, lh };
}
const LCACHE = new Map();
function lyric(ctx, s, o) {
  const key = s.idx + JSON.stringify(o); let lay = LCACHE.get(key);
  if (!lay) { lay = layoutLine(o.words || s.words, o); LCACHE.set(key, lay); }
  const t = s.t;
  for (const it of lay.items) {
    const ws = it.w.s; if (t < ws - 0.03) continue;
    const dur = clamp((it.w.e - ws) * 0.8, 0.1, 0.32), p = clamp((t - ws + 0.03) / dur), sl = hit(t, ws, 9);
    const col = it.isKey ? (o.kcol || P.amber) : (o.col || P.cream);
    ctx.save();
    const cx = it.x + it.wd / 2, cy = it.y - it.sz * 0.35, sc = 1 + sl * (it.isKey ? 0.22 : 0.1);
    ctx.translate(cx, cy); ctx.scale(sc, sc); ctx.translate(-cx, -cy);
    if (o.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = 30; }
    if (it.isKey && o.kglow !== false) { glow(ctx, cx, cy, it.wd * 0.7, o.kcol || P.amber, 0.22 * p + 0.25 * sl); }
    if (o.stroke && !it.isKey) { ctx.strokeStyle = col; tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', p, { stroke: o.stroke }); }
    else { ctx.fillStyle = col; tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', p); }
    ctx.restore();
  }
  return lay;
}
// small editorial caption (tracked caps)
function caption(ctx, str, x, y, a, o = {}) {
  ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = o.col || rgba(P.cream, 0.7);
  tracked(ctx, up(str), x, y, o.f || 'InterM', o.size || 22, o.track ?? 7, o.align || 'center'); ctx.restore();
}
function fitSize(str, f, maxW, trackK = 0) { const s0 = 100; const w = [...str].reduce((a, c) => a + meas(font(f, s0), c), 0) + trackK * s0 * ([...str].length - 1); return (s0 * maxW) / w; }
function bigWord(ctx, str, x, y, size, o = {}) {
  const f = o.f || 'OswB', tr = size * (o.track ?? 0.02);
  ctx.save(); if (o.alpha != null) ctx.globalAlpha *= o.alpha;
  if (o.stroke) { ctx.strokeStyle = o.col || P.cream; tracked(ctx, str, x, y, f, size, tr, o.align || 'center', o.reveal ?? 1, { stroke: o.stroke, rise: 0 }); }
  else { ctx.fillStyle = o.col || P.cream; tracked(ctx, str, x, y, f, size, tr, o.align || 'center', o.reveal ?? 1, { rise: o.rise ?? 0 }); }
  ctx.restore();
}
const vayIdx = (s, t) => { let k = -1; s.words.forEach((w, i) => { if (t >= w.s - 0.02) k = i; }); return k; };

// ============================================================ shared pre-renders
const BRICK = (() => {
  const c = canvas(), x = c.getContext('2d'), r = rng(5);
  x.fillStyle = '#0a0b0c'; x.fillRect(0, 0, W, H);
  for (let y = 0, row = 0; y < H; y += 62, row++) for (let bx = (row % 2) * -70; bx < W; bx += 140) {
    const v = 14 + Math.floor(r() * 12); x.fillStyle = `rgb(${v + 6},${v},${v})`; x.fillRect(bx + 3, y + 3, 134, 56);
  }
  const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(0,0,0,0.6)'); g.addColorStop(0.5, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.7)');
  x.fillStyle = g; x.fillRect(0, 0, W, H); return c;
})();
const GRID = (() => { // top-down city: blocks, streets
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
const BOKEH_BG = (() => { const c = canvas(), x = c.getContext('2d'); x.fillStyle = '#020607'; x.fillRect(0, 0, W, H);
  bokeh(x, 0, 3, 70, [P.amber, P.sodium, P.mint, P.red, P.gold], 0, H, 30, 150, 0.9, 0); return c; })();
const heartPath = (() => { const p = new Path2D(); p.moveTo(0, 120); p.bezierCurveTo(-30, 90, -200, -10, -200, -120); p.bezierCurveTo(-200, -230, -60, -260, 0, -150); p.bezierCurveTo(60, -260, 200, -230, 200, -120); p.bezierCurveTo(200, -10, 30, 90, 0, 120); p.closePath(); return p; })();
function neonStroke(ctx, drawFn, col, a, w = 6) {
  if (a <= 0.01) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  for (const [k, al] of [[5, 0.12], [2.6, 0.28], [1.3, 0.7], [0.5, 1]]) { ctx.strokeStyle = rgba(k < 1 ? '#fff4ee' : col, a * al); ctx.lineWidth = w * k; drawFn(); }
  ctx.restore();
}
function vignetteRect(ctx, a) { const g = ctx.createRadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 1200); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }

// ============================================================ scenes
const S = {};
// 0 — Dosta güvəndim, inandım — wide night street, slow push in
S.street = (ctx, s) => {
  const z = 1 + 0.06 * eIO(s.u);
  ctx.save(); ctx.translate(W / 2, H * 0.6); ctx.scale(z, z); ctx.translate(-W / 2, -H * 0.6);
  city(ctx, s.t, { hz: 1180, cam: s.t * 40, roadSpeed: 0.5 }); ctx.restore();
  rain(ctx, s.t, 5, 260, 0.45);
  const g = ctx.createLinearGradient(0, 1250, 0, H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.7)'); ctx.fillStyle = g; ctx.fillRect(0, 1250, W, H - 1250);
  caption(ctx, 'Bakı · gecə · 02:47', W / 2, 1310, smooth(0.2, 1, s.lt) * (1 - smooth(s.d - 0.6, s.d, s.lt)), { col: rgba(P.amber, 0.8) });
  lyric(ctx, s, { y: 1530, size: 132, keys: [1], kcol: P.amber, breaks: [1, 2] });
};
// 1 — Bunlar boş yerə gəlmir başıma — rain on black glassy surface, drops hit + ripples
S.drops = (ctx, s) => {
  ctx.drawImage(BOKEH_BG, 0, 0); ctx.fillStyle = 'rgba(0,0,0,0.45)'; ctx.fillRect(0, 0, W, H);
  // horizon of a wet table surface
  const hz = 1250; const g = ctx.createLinearGradient(0, hz, 0, H); g.addColorStop(0, '#081a1b'); g.addColorStop(1, '#000'); ctx.fillStyle = g; ctx.fillRect(0, hz, W, H - hz);
  streak(ctx, 0, hz, W, hz, 1.5, P.amber, 0.3);
  const r = rng(12);
  for (let k = 0; k < 26; k++) {
    const x = r() * W, ph = r() * 1.6, per = 0.9 + r() * 0.8, tt = ((s.t + ph) % per) / per, d = 0.3 + r() * 0.7;
    const yF = lerp(-100, hz + 40 + d * 500, eIn(clamp(tt / 0.55)));
    if (tt < 0.55) { ctx.fillStyle = rgba('#d9f2ee', 0.55 * d); ctx.beginPath(); ctx.ellipse(x, yF, 3 * d, 26 * d, 0, 0, TAU); ctx.fill(); }
    else { const q = (tt - 0.55) / 0.45; ctx.strokeStyle = rgba(P.amber, 0.45 * (1 - q) * d); ctx.lineWidth = 2 * d; ctx.beginPath(); ctx.ellipse(x, hz + 40 + d * 500, 200 * q * d, 30 * q * d, 0, 0, TAU); ctx.stroke(); }
  }
  // big drop hitting on «başıma»
  const kw = s.words[4]; const hb = s.t - kw.s;
  if (hb > -0.35) {
    const yy = lerp(-60, 820, eIn(clamp((hb + 0.35) / 0.35)));
    if (hb < 0) { ctx.fillStyle = rgba('#e9fffb', 0.9); ctx.beginPath(); ctx.ellipse(W / 2, yy, 14, 60, 0, 0, TAU); ctx.fill(); }
    else for (let k = 0; k < 3; k++) { const q = clamp((hb - k * 0.12) / 1.1); if (q > 0) { ctx.strokeStyle = rgba(P.amber, 0.7 * (1 - q)); ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(W / 2, 820, 520 * eOut(q), 120 * eOut(q), 0, 0, TAU); ctx.stroke(); } }
  }
  rain(ctx, s.t, 21, 160, 0.3, 80);
  lyric(ctx, s, { y: 520, size: 118, keys: [4], kscale: 1.5, kcol: P.amber, breaks: [2, 4] });
};
// 2 — Yazdığım hər şey yaddaşıma — words wiped into a fogged window
const FOG = canvas(), FX = FOG.getContext('2d');
S.glass = (ctx, s) => {
  const dx = Math.sin(s.t * 0.4) * 30;
  ctx.drawImage(BOKEH_BG, dx - 40, -40, W + 80, H + 80);
  FX.globalCompositeOperation = 'source-over'; FX.clearRect(0, 0, W, H);
  const fg = FX.createLinearGradient(0, 0, 0, H); fg.addColorStop(0, 'rgba(90,120,122,0.86)'); fg.addColorStop(1, 'rgba(40,62,64,0.9)');
  FX.fillStyle = fg; FX.fillRect(0, 0, W, H);
  // droplets on glass
  const r = rng(77); FX.fillStyle = 'rgba(200,225,222,0.22)'; for (let k = 0; k < 260; k++) { FX.beginPath(); FX.arc(r() * W, r() * H, 1 + r() * 4, 0, TAU); FX.fill(); }
  FX.globalCompositeOperation = 'destination-out';
  lyric(FX, s, { y: 880, size: 126, f: 'BodI', kf: 'BodBI', keys: [3], kscale: 1.25, track: 0.0, kup: false, col: '#000', kcol: '#000', shadow: false, kglow: false, breaks: [1, 3],
    words: s.words.map((w) => ({ ...w, text: w.text.toLocaleLowerCase('tr-TR') })) });
  ctx.drawImage(FOG, 0, 0);
  // drips under letters already written
  const k3 = s.words[3]; const dd = s.t - k3.e;
  if (dd > 0) { const r2 = rng(4); ctx.fillStyle = 'rgba(180,210,205,0.18)'; for (let k = 0; k < 7; k++) { const x = 220 + r2() * 640, y0 = 1000; ctx.fillRect(x, y0, 4, 260 * eOut(dd * (0.5 + r2()))); } }
  caption(ctx, 'yaddaş', W / 2, 1420, 0.0);
};
// 3 — Ona görə hər kəsə yaddaşıram — film strips of memories
S.film = (ctx, s) => {
  ctx.fillStyle = '#030505'; ctx.fillRect(0, 0, W, H);
  const r = rng(31);
  for (let k = 0; k < 4; k++) {
    const y = 180 + k * 430, dir = k % 2 ? 1 : -1, off = (s.t * 160 * dir) % 360;
    ctx.save(); ctx.translate(0, y); ctx.rotate(dir * 0.04);
    ctx.fillStyle = '#0b0d0d'; ctx.fillRect(-100, 0, W + 200, 300);
    for (let i = -2; i < 6; i++) {
      const fx = i * 360 + off; ctx.fillStyle = '#000'; ctx.fillRect(fx + 20, 40, 320, 220);
      // little memory frame: lights
      const rr = rng(k * 50 + ((i + 100) % 7));
      for (let q = 0; q < 6; q++) glow(ctx, fx + 40 + rr() * 280, 60 + rr() * 180, 20 + rr() * 60, [P.amber, P.red, P.mint][Math.floor(rr() * 3)], 0.35);
      ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.fillRect(fx + 20, 40, 320, 220);
      ctx.fillStyle = '#1e2222'; for (let h = 0; h < 9; h++) { ctx.fillRect(fx + 10 + h * 40, 12, 20, 14); ctx.fillRect(fx + 10 + h * 40, 274, 20, 14); }
    }
    ctx.restore();
  }
  ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillRect(0, 0, W, H);
  lyric(ctx, s, { y: 960, size: 124, keys: [4], kscale: 1.3, kcol: P.amber, breaks: [2, 4] });
  void r;
};
// 4 — Bir anda dayandım, ayıldım — rain freezes on «dayandım», flash on «ayıldım»
S.freeze = (ctx, s) => {
  const fr = s.words[2].s, aw = s.words[3].s;
  const frozen = s.t >= fr && s.t < aw;
  city(ctx, frozen ? fr : s.t, { hz: 1300, cam: (frozen ? fr : s.t) * 40, roadSpeed: frozen ? 0 : 0.5, cars: 1 });
  rain(ctx, s.t, 8, 320, frozen ? 0.8 : 0.4, 60, 0.12, 2400, '#cfe9e6', frozen ? fr : 0);
  if (frozen) { ctx.fillStyle = 'rgba(20,40,40,0.25)'; ctx.fillRect(0, 0, W, H); }
  // traffic light
  const tx = 900, ty = 330;
  ctx.fillStyle = '#060808'; ctx.fillRect(tx - 55, ty - 60, 110, 330); ctx.fillRect(tx - 6, ty + 270, 12, 700);
  const red = s.t >= fr - 0.05;
  [[P.red, red], [P.amber, false], ['#3cff9a', !red]].forEach(([c, on], i) => {
    ctx.fillStyle = on ? c : '#151a1a'; ctx.beginPath(); ctx.arc(tx, ty + 10 + i * 100, 36, 0, TAU); ctx.fill();
    if (on) glow(ctx, tx, ty + 10 + i * 100, 260, c, 0.45);
  });
  lyric(ctx, s, { y: 1080, size: 140, keys: [3], kscale: 1.25, kcol: P.white, breaks: [2, 3] });
  const fl = hit(s.t, aw, 6); if (fl > 0.01) { ctx.fillStyle = `rgba(255,250,240,${0.7 * fl})`; ctx.fillRect(0, 0, W, H); }
};
// 5 — Deyəsən desə gəlmir, xoşu var — neon sign on a brick wall
S.neon = (ctx, s) => {
  ctx.drawImage(BRICK, 0, 0);
  const lay = layoutLine(s.words, { y: 900, size: 150, f: 'OswL', kf: 'BodI', keys: [3, 4], kscale: 1.3, breaks: [1, 2, 3] });
  for (const it of lay.items) {
    const on = s.t - it.w.s; if (on < -0.02) { // unlit tube, barely visible
      ctx.save(); ctx.strokeStyle = 'rgba(60,40,40,0.35)'; ctx.lineWidth = 2; tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', 0, {}); ctx.restore(); continue; }
    const flick = on < 0.35 ? (noise1(s.t * 40, it.i) > 0.45 ? 1 : 0.15) : 0.92 + 0.08 * Math.sin(s.t * 50 + it.i);
    const col = it.isKey ? P.neon : P.amber;
    glow(ctx, it.x + it.wd / 2, it.y - it.sz * 0.35, it.wd * 0.9, col, 0.18 * flick);
    neonStroke(ctx, () => tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', 1, { stroke: -1, rise: 0 }), col, flick, 5);
    ctx.save(); ctx.globalAlpha = 0.35 * flick; ctx.fillStyle = col; tracked(ctx, it.str, it.x, it.y, it.f, it.sz, it.track, 'left', 1, { rise: 0 }); ctx.restore();
  }
  // wall wash
  glow(ctx, W / 2, 900, 900, P.neon, 0.05 + 0.04 * beatPulse(s.t));
  vignetteRect(ctx, 0.6);
};
// 6 — Hər səfərində savaşdım özümlə — text vs its rippling reflection
const REF = canvas(W, 800), RX = REF.getContext('2d');
S.mirror = (ctx, s) => {
  const hz = 1080;
  city(ctx, s.t, { hz, cam: s.t * 30, lamps: false, cars: 0.6, roadSpeed: 0.2 });
  ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.fillRect(0, 0, W, H);
  const o = { y: 760, size: 122, keys: [3], kscale: 1.35, kcol: P.amber, breaks: [1, 3] };
  RX.clearRect(0, 0, W, 800); RX.save(); RX.translate(0, -360); lyric(RX, s, { ...o, shadow: false, kglow: false, col: P.neon, kcol: P.neon }); RX.restore();
  lyric(ctx, s, o);
  // reflection: flipped, sliced with ripple
  ctx.save(); ctx.globalAlpha = 0.35;
  for (let y = 0; y < 800; y += 6) {
    const off = Math.sin(y * 0.05 + s.t * 5) * (4 + y * 0.03);
    ctx.drawImage(REF, 0, 800 - y - 6, W, 6, off, hz + y * 0.9, W, 6);
  }
  ctx.restore();
  streak(ctx, 0, hz, W, hz, 1.2, P.amber, 0.35);
};
// 7 — Daha yadlamış daşıram — sodium tunnel (breakdown, bass out)
S.tunnel = (ctx, s) => {
  ctx.fillStyle = '#020303'; ctx.fillRect(0, 0, W, H);
  const cx = W / 2 + Math.sin(s.t * 0.7) * 40, cy = 820;
  for (let i = 0; i < 16; i++) {
    const z = ((i / 16 + s.t * 0.35) % 1), sc = 0.05 + Math.pow(z, 2.4) * 3.2;
    const w = 700 * sc, h = 1100 * sc, a = clamp(z * 1.5) * (1 - smooth(0.85, 1, z));
    ctx.strokeStyle = rgba(P.sodium, 0.22 * a); ctx.lineWidth = 2 + 10 * sc; ctx.strokeRect(cx - w / 2, cy - h / 2, w, h);
    for (const sd of [-1, 1]) { glow(ctx, cx + sd * w * 0.42, cy - h * 0.5, 60 * sc + 4, P.gold, 0.8 * a); }
    glow(ctx, cx, cy - h * 0.5, 90 * sc, P.sodium, 0.3 * a);
  }
  glow(ctx, cx, cy, 300, P.sodium, 0.1);
  lyric(ctx, s, { y: 1460, size: 138, keys: [2], kscale: 1.35, kcol: P.gold, breaks: [2] });
};
// 8 — Bir günüm əvəzdim minaya — split-flap counter 0001 → 1000
function flap(ctx, x, y, w, h, ch, prog, col) {
  ctx.fillStyle = '#101213'; ctx.fillRect(x, y, w, h);
  ctx.fillStyle = col; ctx.font = font('OswB', h * 0.86); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  const sq = 1 - Math.abs(Math.sin(prog * Math.PI)) * 0.85; ctx.translate(x + w / 2, y + h / 2); ctx.scale(1, sq); ctx.fillText(ch, 0, 4); ctx.restore();
  ctx.textBaseline = 'alphabetic'; ctx.fillStyle = '#000'; ctx.fillRect(x, y + h / 2 - 2, w, 4);
}
S.counter = (ctx, s) => {
  ctx.fillStyle = '#040606'; ctx.fillRect(0, 0, W, H);
  glow(ctx, W / 2, 620, 800, P.amber, 0.08);
  const kw = s.words[3], sp = s.words[1].s;
  let n = 1; if (s.t > sp) n = Math.max(1, Math.floor(lerp(1, 999, eIn(clamp((s.t - sp) / (kw.s - sp + 0.01)))))); if (s.t >= kw.s) n = 1000;
  const str = String(n).padStart(4, '0'), fw = 200, fh = 300, x0 = W / 2 - (fw * 4 + 30) / 2;
  [...str].forEach((c, i) => flap(ctx, x0 + i * (fw + 10), 470, fw, fh, c, s.t >= kw.s ? hit(s.t, kw.s, 6) : (s.t > sp ? (s.t * 9 + i * 0.3) % 1 : 0), s.t >= kw.s ? P.amber : P.cream));
  caption(ctx, 'gün', W / 2, 840, smooth(0, 0.4, s.lt), { col: rgba(P.cream, 0.5) });
  if (s.t >= kw.s) glow(ctx, W / 2, 620, 600, P.amber, 0.25 * hit(s.t, kw.s, 3));
  lyric(ctx, s, { y: 1300, size: 128, keys: [3], kscale: 1.45, kcol: P.amber, breaks: [2, 3] });
};
// 9 — Bu boyda dünyada tənhaya — top-down city pulling out, one lonely light
S.map = (ctx, s) => {
  const z = lerp(1.7, 0.55, eIO(s.u)), rot = 0.3 + s.u * 0.12;
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, 760); ctx.rotate(rot); ctx.scale(z, z);
  ctx.drawImage(GRID, -1500, -1500);
  const r = rng(3); // cars on the grid
  for (let k = 0; k < 120; k++) {
    const lane = Math.floor(r() * 20) * 150 - 1500 + 11, sp = 80 + r() * 140, ph = r() * 3000, vert = r() < 0.5;
    const p = ((ph + s.t * sp) % 3000) - 1500;
    const [x, y] = vert ? [lane, p] : [p, lane]; ctx.fillStyle = r() < 0.5 ? 'rgba(255,60,70,0.9)' : 'rgba(255,240,210,0.9)'; ctx.fillRect(x - 3, y - 3, 6, 6);
  }
  ctx.restore();
  // the lonely light + locator ring
  const tw = s.words[3].s;
  glow(ctx, W / 2, 760, 120, P.amber, 0.8); glow(ctx, W / 2, 760, 18, P.white, 1);
  if (s.t > tw) { const q = (s.t - tw) % 1.2 / 1.2; ctx.strokeStyle = rgba(P.amber, 0.8 * (1 - q)); ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(W / 2, 760, 30 + q * 220, 0, TAU); ctx.stroke(); }
  vignetteRect(ctx, 0.75);
  caption(ctx, '40.4093° N · 49.8671° E', W / 2, 1000, smooth(0.2, 0.8, s.lt), { col: rgba(P.mint, 0.6), size: 20 });
  lyric(ctx, s, { y: 1400, size: 126, keys: [3], kscale: 1.5, kcol: P.amber, breaks: [2, 3] });
};
// 10 — Sevdim, düşdüm bəlaya — neon heart falls & shorts out
S.heart = (ctx, s) => {
  ctx.drawImage(BRICK, 0, 0); ctx.fillStyle = 'rgba(0,0,0,0.45)'; ctx.fillRect(0, 0, W, H);
  const dw = s.words[1].s, bw = s.words[2].s;
  const fall = s.t > dw ? eIn(clamp((s.t - dw) / 0.7)) : 0;
  const hy = 640 + fall * 260, rot = fall * 0.35;
  let on = s.t > s.words[0].s - 0.1 ? 1 : 0.15;
  if (s.t > bw) on = noise1(s.t * 30, 3) > 0.55 ? 0.9 : 0.06;
  ctx.save(); ctx.translate(W / 2, hy); ctx.rotate(rot); ctx.scale(1.6, 1.6);
  glow(ctx, 0, -60, 420, P.neon, 0.25 * on);
  neonStroke(ctx, () => ctx.stroke(heartPath), P.neon, on, 5);
  ctx.restore();
  if (s.t > bw) { const r = rng(Math.floor(s.t * 15)); for (let k = 0; k < 14; k++) { const q = clamp((s.t - bw) * 1.4); const a = r() * TAU, d = 50 + r() * 400 * q; glow(ctx, W / 2 + Math.cos(a) * d, hy + Math.sin(a) * d * 0.6 + q * 200 * r(), 14, P.gold, 0.9 * (1 - q)); } }
  // cable
  ctx.strokeStyle = '#151515'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(W / 2 - 200, 0); ctx.lineTo(W / 2 - 160 + fall * 80, hy - 300); ctx.stroke();
  lyric(ctx, s, { y: 1420, size: 136, keys: [2], kscale: 1.4, kcol: P.neon, breaks: [1, 2] });
};
// 11 — Başıma gələnlər — riser: tension, red pulse, shake
S.riser = (ctx, s) => {
  ctx.fillStyle = '#050102'; ctx.fillRect(0, 0, W, H);
  const pr = clamp(s.lt / s.d);
  glow(ctx, W / 2, H / 2, 1100, P.red, 0.1 + 0.25 * pr * (0.6 + 0.4 * Math.sin(s.t * 20)));
  for (let k = 0; k < 12; k++) { const y = (k / 12) * H + (s.t * 900) % (H / 12); ctx.fillStyle = rgba(P.red, 0.05 + 0.08 * pr); ctx.fillRect(0, y, W, 2); }
  const sh = pr * 10; ctx.save(); ctx.translate((Math.random() - 0.5) * 0 + Math.sin(s.t * 70) * sh, Math.cos(s.t * 63) * sh);
  lyric(ctx, s, { y: H / 2, size: 190, track: 0.02, breaks: [1], col: P.cream });
  ctx.restore();
};
// 12 — DROP: vay vay vay vay — full-bleed slams over the red-lit city
const VAYSTY = [{ col: P.cream }, { col: P.red }, { stroke: 6, col: P.cream }, { col: P.amber }, { f: 'BodBI', col: P.cream }];
S.drop = (ctx, s) => {
  const b = beatPulse(s.t, 6), z = 1.05 + 0.05 * b;
  ctx.save(); ctx.translate(W / 2, H * 0.6); ctx.scale(z, z); ctx.translate(-W / 2, -H * 0.6);
  city(ctx, s.t, { hz: 1350, cam: s.t * 260, roadSpeed: 2.2, cars: 3, red: 1.4, towerBeat: 1 }); ctx.restore();
  ctx.fillStyle = `rgba(30,0,4,${0.35})`; ctx.fillRect(0, 0, W, H);
  const k = vayIdx(s, s.t);
  if (k >= 0) {
    const w = s.words[k], h = hit(s.t, w.s, 7), st = VAYSTY[k % VAYSTY.length];
    const size = fitSize('VAY', st.f || 'OswB', 980, 0.02) * (1 + 0.18 * h);
    // echoes of previous vays
    for (let j = 0; j < k; j++) bigWord(ctx, 'VAY', W / 2, 260 + j * 220, 200, { stroke: 2, col: P.red, alpha: 0.45 });
    bigWord(ctx, st.f ? 'Vay' : 'VAY', W / 2, H / 2 + size * 0.36, size, { ...st });
    if (h > 0.5) { ctx.fillStyle = `rgba(255,255,255,${0.35 * (h - 0.5)})`; ctx.fillRect(0, 0, W, H); }
  }
};
// 13 — VAY grid filling row by row
S.grid = (ctx, s) => {
  city(ctx, s.t, { hz: 1500, cam: s.t * 200, roadSpeed: 1.6, cars: 2.5, red: 1.3, towerBeat: 1 });
  ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillRect(0, 0, W, H);
  const k = vayIdx(s, s.t); const rowH = 300, size = fitSize('VAY', 'OswB', 900, 0.02);
  for (let j = 0; j <= k; j++) {
    const w = s.words[j], h = hit(s.t, w.s, 8), y = 380 + j * rowH;
    const sty = j % 2 ? { stroke: 4, col: P.red } : { col: j === k ? P.cream : rgba(P.cream, 0.85) };
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(1 + 0.25 * h, 1 + 0.25 * h); ctx.translate(-W / 2, -y);
    bigWord(ctx, 'VAY', W / 2 + (j % 2 ? 1 : -1) * (1 - eOut(clamp((s.t - w.s) / 0.15))) * 300, y + rowH * 0.42, size * 0.62, sty);
    ctx.restore();
  }
};
// 14 — side slams (rotated) + light swipes; then the stack hangs in the vocal gap
S.slam = (ctx, s) => {
  city(ctx, s.t, { hz: 1250, cam: s.t * 300, roadSpeed: 2.4, cars: 3, red: 1.2, towerBeat: 1, towerCol: P.amber });
  ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.fillRect(0, 0, W, H);
  const k = vayIdx(s, s.t);
  for (let j = 0; j <= k; j++) {
    const w = s.words[j], q = eOut(clamp((s.t - w.s) / 0.18)), side = j % 2 ? 1 : -1;
    const y = 360 + j * 318, x = W / 2 + side * (1 - q) * 900;
    streak(ctx, x - side * 1200, y - 60, x + side * 200, y - 60, 6, j % 2 ? P.red : P.amber, 0.5 * hit(s.t, w.s, 5));
    ctx.save(); ctx.translate(x, y); ctx.rotate(side * -0.08);
    bigWord(ctx, j === 4 ? 'Vay' : 'VAY', 0, 90, 300, j === 4 ? { f: 'BodBI', col: P.amber } : j % 2 ? { col: P.red } : { col: P.cream });
    ctx.restore();
  }
  // vocal gap: the stack dims, a single caption breathes
  const gap = smooth(s.words[4].e + 0.3, s.words[4].e + 0.9, s.t);
  if (gap > 0) { ctx.fillStyle = `rgba(0,0,0,${0.5 * gap})`; ctx.fillRect(0, 0, W, H); }
};
// 15 — Başıma gələnlər — inverted magazine page
S.page = (ctx, s) => {
  ctx.fillStyle = P.cream; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = P.red; ctx.fillRect(70, 160, 12, 300);
  caption(ctx, 'Velizar', 100, 200, 1, { align: 'left', col: '#1a1a1a', size: 24 });
  caption(ctx, 'Vay Vay Vay', 100, 240, 1, { align: 'left', col: rgba('#1a1a1a', 0.6), size: 20 });
  lyric(ctx, s, { y: 1000, size: 200, f: 'BodBI', kf: 'BodBI', track: 0, keys: [1], kscale: 1, kcol: P.red, col: '#0b0b0b', kup: false, shadow: false, kglow: false, breaks: [1],
    words: s.words.map((w) => ({ ...w, text: w.text })) });
  ctx.fillStyle = '#0b0b0b'; ctx.fillRect(100, 1500, W - 200, 2);
  caption(ctx, 'Nəqərat · II', 100, 1545, 1, { align: 'left', col: '#0b0b0b', size: 20 });
};
// 16 — VAY tunnel: each vay adds a receding layer
S.vtunnel = (ctx, s) => {
  ctx.fillStyle = '#030001'; ctx.fillRect(0, 0, W, H);
  const k = vayIdx(s, s.t);
  for (let j = 0; j < 14; j++) {
    const z = ((j / 14 + s.t * 0.5) % 1), sc = 0.06 + Math.pow(z, 2.5) * 2.4, a = clamp(z * 2) * (1 - smooth(0.8, 1, z));
    ctx.save(); ctx.translate(W / 2, 900); ctx.scale(sc, sc); ctx.rotate((1 - z) * 0.4 * Math.sin(s.t));
    bigWord(ctx, 'VAY', 0, 120, 340, { stroke: 3 / sc, col: j % 3 === 0 ? P.red : P.amber, alpha: a * (k >= 0 ? 0.8 : 0.3) });
    ctx.restore();
  }
  if (k >= 0) {
    const w = s.words[k], h = hit(s.t, w.s, 8);
    glow(ctx, W / 2, 900, 600, P.red, 0.3 * h + 0.1);
    bigWord(ctx, 'VAY', W / 2, 900 + 140, 420 * (1 + 0.2 * h), { col: k % 2 ? P.red : P.cream });
    for (let j = 0; j < 5; j++) { ctx.fillStyle = j <= k ? P.red : rgba(P.cream, 0.25); ctx.fillRect(W / 2 - 170 + j * 70, 1260, 50, 8); }
  }
};
// 17 — skyline equaliser: V · A · Y letters drop one by one per beat
S.eq = (ctx, s) => {
  ctx.fillStyle = '#020505'; ctx.fillRect(0, 0, W, H);
  const r = rng(44), n = 18, bw = W / n;
  for (let i = 0; i < n; i++) {
    const base = 300 + r() * 500, b = bass(s.t - i * 0.01), hh = base * (0.5 + 0.9 * b) + 60 * beatPulse(s.t + i * 0.02, 8);
    const x = i * bw; ctx.fillStyle = '#071416'; ctx.fillRect(x + 3, H - hh, bw - 6, hh);
    for (let y = H - hh + 16; y < H - 10; y += 22) { ctx.fillStyle = r() < 0.4 ? rgba(P.amber, 0.5) : 'rgba(0,0,0,0)'; ctx.fillRect(x + 12, y, bw - 24, 6); }
    ctx.fillStyle = rgba(i % 4 === 0 ? P.red : P.amber, 0.9); ctx.fillRect(x + 3, H - hh - 6, bw - 6, 6);
  }
  const k = vayIdx(s, s.t);
  if (k >= 0) {
    const w = s.words[k], h = hit(s.t, w.s, 9);
    const letters = ['V', 'A', 'Y'], size = 420;
    letters.forEach((c, i) => {
      const d = clamp((s.t - w.s - i * 0.06) / 0.16), y = lerp(-200, 900, eBack(d, 1.2));
      bigWord(ctx, c, W / 2 + (i - 1) * 300, y, size * (1 + 0.1 * h), { col: k % 2 ? (i === 1 ? P.red : P.cream) : (i === 1 ? P.cream : P.red) });
    });
    caption(ctx, `vay  ×  ${k + 1}`, W / 2, 1040, 0.8, { col: rgba(P.amber, 0.9), size: 26 });
  }
};
// 18 — mirrored quad kaleidoscope of VAY
const Q = canvas(W / 2, H / 2), QX = Q.getContext('2d');
S.kaleido = (ctx, s) => {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  QX.setTransform(1, 0, 0, 1, 0, 0); QX.fillStyle = '#060102'; QX.fillRect(0, 0, W / 2, H / 2);
  const k = vayIdx(s, s.t), hh = k >= 0 ? hit(s.t, s.words[k].s, 7) : 0;
  QX.save(); QX.translate(W / 2, H / 2); QX.rotate(s.t * 0.6 + hh * 0.3);
  for (let j = 0; j < 6; j++) { QX.rotate(TAU / 6); QX.save(); QX.translate(260 + 40 * hh, 0); bigWord(QX, 'VAY', 0, 40, 130, { stroke: 3, col: j % 2 ? P.red : P.amber }); QX.restore(); }
  QX.restore();
  glow(QX, W / 2, H / 2, 500, P.red, 0.2 + 0.4 * hh);
  for (const [sx, sy] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) { ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(sx, sy); ctx.drawImage(Q, -W / 2, -H / 2); ctx.restore(); }
  if (k >= 0) {
    const size = 330 * (1 + 0.2 * hh);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.8)'; ctx.shadowBlur = 40;
    bigWord(ctx, 'VAY', W / 2, H / 2 + size * 0.36, size, { col: k === 4 ? P.amber : P.cream }); ctx.restore();
  }
  const gap = smooth(s.words[4].e + 0.3, s.words[4].e + 1, s.t); if (gap > 0) { ctx.fillStyle = `rgba(0,0,0,${0.55 * gap})`; ctx.fillRect(0, 0, W, H); }
};
// 19 — Başıma gələnlər — back to the street, wide & calm before the last wave
S.street2 = (ctx, s) => {
  city(ctx, s.t, { hz: 1100, cam: s.t * 60, roadSpeed: 0.8, red: 1, cars: 1.2 });
  rain(ctx, s.t, 15, 200, 0.4);
  ctx.fillStyle = 'rgba(0,0,0,0.3)'; ctx.fillRect(0, 0, W, H);
  lyric(ctx, s, { y: 1480, size: 150, keys: [1], kscale: 1.15, kcol: P.red, breaks: [1] });
};
// 20 — final barrage; each vay a different treatment; bass drop-out → freeze/flash
S.barrage = (ctx, s) => {
  const k = vayIdx(s, s.t), b = beatPulse(s.t, 6);
  city(ctx, s.t, { hz: 1400, cam: s.t * 320, roadSpeed: 2.5, cars: 3, red: 1.5, towerBeat: 1 });
  ctx.fillStyle = 'rgba(10,0,2,0.5)'; ctx.fillRect(0, 0, W, H);
  if (k >= 0) {
    const w = s.words[k], h = hit(s.t, w.s, 7);
    const styles = [{ col: P.cream }, { stroke: 7, col: P.red }, { f: 'BodBI', col: P.amber }, { col: P.red }, { col: P.cream }];
    const st = styles[k]; const txt = st.f ? 'Vay' : 'VAY';
    const size = fitSize(txt, st.f || 'OswB', 1000, 0.02) * (1 + 0.15 * h + 0.03 * b);
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate([0, -0.06, 0.05, 0, -0.03][k]); ctx.translate(-W / 2, -H / 2);
    if (k === 4) for (let j = 0; j < 4; j++) bigWord(ctx, 'VAY', W / 2 + (j - 1.5) * 18, H / 2 + size * 0.36 + (j - 1.5) * 18, size, { stroke: 2, col: [P.red, P.amber, P.mint, P.red][j], alpha: 0.6 });
    bigWord(ctx, txt, W / 2, H / 2 + size * 0.36, size, st);
    ctx.restore();
    if (h > 0.4) { ctx.fillStyle = `rgba(255,240,230,${0.3 * (h - 0.4)})`; ctx.fillRect(0, 0, W, H); }
  }
};
// 21 — outro title: VELIZAR / Vay Vay Vay, second drop with ghost-vay echoes on beats
S.outro = (ctx, s) => {
  const drop = 50.63, dp = s.t >= drop;
  city(ctx, s.t, { hz: 1450, cam: s.t * (dp ? 260 : 60), roadSpeed: dp ? 2.2 : 0.6, cars: dp ? 3 : 1, red: dp ? 1.5 : 0.7, towerBeat: dp ? 1 : 0 });
  ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillRect(0, 0, W, H);
  const b = beatPulse(s.t, 6) * (dp ? 1 : 0.3);
  // ghost echoes behind the title on beats after the drop
  if (dp) {
    const bi = C.BEATS.filter((x) => x <= s.t && x >= drop);
    bi.slice(-6).forEach((bt, j, arr) => { const age = s.t - bt; const q = clamp(age / 1.6); const r = rng(Math.floor(bt * 100));
      bigWord(ctx, 'VAY', 140 + r() * 800, 300 + r() * 1300, 160 + 260 * eOut(q), { stroke: 3, col: arr.length - 1 === j ? P.red : P.amber, alpha: 0.8 * (1 - q) }); });
    // light swipes on every beat
    const lb = bi[bi.length - 1]; if (lb != null) { const q = clamp((s.t - lb) / 0.35), r = rng(Math.floor(lb * 10)), y = 200 + r() * 1500; streak(ctx, lerp(-300, W + 300, q) - 400, y, lerp(-300, W + 300, q), y, 5, r() < 0.5 ? P.red : P.amber, 0.7 * (1 - q)); }
  }
  const tin = eOut(clamp((s.t - s.t0) / 1.4)), tr = lerp(0.4, 0.02, tin);
  const size = fitSize('VELIZAR', 'OswB', 940, tr) * (1 + 0.07 * b);
  const odd = dp && (C.BEATS.filter((x) => x <= s.t && x >= drop).length % 4 === 2);
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.8)'; ctx.shadowBlur = 40;
  ctx.globalAlpha = tin; if (odd) { ctx.strokeStyle = P.cream; tracked(ctx, 'VELIZAR', W / 2, 980, 'OswB', size, size * tr, 'center', 1, { stroke: 4, rise: 0 }); } else { ctx.fillStyle = P.cream; tracked(ctx, 'VELIZAR', W / 2, 980, 'OswB', size, size * tr, 'center'); }
  ctx.restore();
  const vin = smooth(s.t0 + 0.8, s.t0 + 1.8, s.t);
  ctx.save(); ctx.globalAlpha = vin; ctx.fillStyle = P.red; ctx.font = font('BodBI', 150); ctx.textAlign = 'center';
  if (dp) glow(ctx, W / 2, 1110, 500, P.red, 0.2 + 0.3 * b);
  ctx.fillText('Vay Vay Vay', W / 2, 1160); ctx.restore();
  caption(ctx, 'LYRIC VIDEO', W / 2, 1250, vin * 0.8, { col: rgba(P.cream, 0.6) });
  ctx.fillStyle = rgba(P.amber, 0.7 * vin); ctx.fillRect(W / 2 - 60, 1290, 120, 3);
};
module.exports = { S, lyric, caption, bigWord, fitSize };
